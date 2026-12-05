#!/usr/bin/env python3
"""Exact open-execution SPY/XLU rotation with fixed IEF/SHY defensive blends.

The SPY/XLU monthly signal is frozen: completed month-end adjusted-close ratio
versus 10 completed months earlier; positive => SPY, otherwise defensive.
Execution is next common session open. Adjusted open = raw open*adj_close/close.
Returns include prior-close-to-current-open gap on prior weights, then current
open-to-close intraday return on target weights. Costs apply to sum(abs(weight
changes)) at the rebalance open. No yield-state selector is used here.
"""
import argparse, json, os
import duckdb
import numpy as np
import pandas as pd

URL = "https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet"

def summarize(r, equity, turnover, changes, label, bps, weights):
    years = (r.index[-1] - r.index[0]).days / 365.25
    peak = equity.cummax()
    dd = equity / peak - 1
    return {
        "strategy": label, "cost_bps_per_side": bps,
        "start": str(r.index[0].date()), "end": str(r.index[-1].date()),
        "observations": len(r), "ending_value_100k": float(equity.iloc[-1]),
        "CAGR": float((equity.iloc[-1]/equity.iloc[0])**(1/years)-1),
        "max_drawdown": float(dd.min()),
        "annualized_volatility": float(r.std(ddof=1)*np.sqrt(252)),
        "Sharpe_rf0": float(r.mean()/r.std(ddof=1)*np.sqrt(252)),
        "total_one_way_turnover": float(turnover),
        "allocation_changes": int(changes),
        "average_SPY_weight": float(np.mean([w.get("SPY",0) for w in weights])),
        "average_IEF_weight": float(np.mean([w.get("IEF",0) for w in weights])),
        "average_SHY_weight": float(np.mean([w.get("SHY",0) for w in weights])),
    }

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--url",default=URL)
    ap.add_argument("--start",default="2007-01-01")
    ap.add_argument("--costs",default="0,5,10,20")
    ap.add_argument("--out",default="blend_output")
    a=ap.parse_args()
    os.makedirs(a.out,exist_ok=True)
    con=duckdb.connect()
    con.execute("INSTALL httpfs; LOAD httpfs;")
    q=f"""SELECT CAST(date AS DATE) date,ticker,open,close,adj_close
          FROM read_parquet('{a.url}')
          WHERE ticker IN ('SPY','XLU','IEF','SHY')
          AND date >= DATE '{a.start}' ORDER BY date,ticker"""
    raw=con.execute(q).df()
    if raw.empty: raise RuntimeError("Canonical parquet returned no rows")
    raw["date"]=pd.to_datetime(raw["date"])
    raw=raw.dropna(subset=["open","close","adj_close"])
    raw["adj_open"]=raw["open"]*raw["adj_close"]/raw["close"]
    close=raw.pivot(index="date",columns="ticker",values="adj_close")
    opn=raw.pivot(index="date",columns="ticker",values="adj_open")
    required={"SPY","XLU","IEF","SHY"}
    if not required.issubset(close.columns): raise RuntimeError(f"Missing {required-set(close.columns)}")
    monthly=close[["SPY","XLU"]].resample("ME").last().dropna()
    ratio=monthly.SPY/monthly.XLU
    sig=(ratio/ratio.shift(10)-1).gt(0).where((ratio/ratio.shift(10)-1).notna())
    signal=dict(zip(monthly.index.to_period("M"),sig))
    dates=list(close[["SPY","IEF","SHY"]].dropna().index.intersection(opn[["SPY","IEF","SHY"]].dropna().index))
    dates=[d for d in dates if d in close.index and d in opn.index]
    if len(dates)<300: raise RuntimeError("Insufficient common sessions")
    configs={
      "IEF_100": {"IEF":1.0},
      "SHY_100": {"SHY":1.0},
      "IEF75_SHY25": {"IEF":0.75,"SHY":0.25},
      "IEF50_SHY50": {"IEF":0.50,"SHY":0.50},
    }
    costs=[float(x) for x in a.costs.split(",") if x.strip()]
    summary=[]; daily=[]
    for name,defw in configs.items():
      for bps in costs:
        prev={"SPY":1.0,"IEF":0.0,"SHY":0.0}
        wealth=100000.; vals=[wealth]; rets=[0.0]; weights=[prev.copy()]
        turnover=0.; changes=0
        for i in range(1,len(dates)):
          dt, pdte=dates[i],dates[i-1]
          target=prev.copy()
          if dt.to_period("M") != pdte.to_period("M"):
            s=signal.get(pdte.to_period("M"),np.nan)
            if pd.notna(s):
              target={"SPY":1.0,"IEF":0.0,"SHY":0.0} if bool(s) else {"SPY":0.0,**defw}
          to=sum(abs(target.get(k,0)-prev.get(k,0)) for k in {"SPY","IEF","SHY"})
          if to>1e-12: changes+=1
          turnover+=to
          gap=sum(prev.get(t,0)*(opn.loc[dt,t]/close.loc[pdte,t]-1) for t in prev if prev.get(t,0))
          intra=sum(target.get(t,0)*(close.loc[dt,t]/opn.loc[dt,t]-1) for t in target if target.get(t,0))
          ret=(1+gap)*(1-to*bps/10000)*(1+intra)-1
          wealth*=1+ret
          vals.append(wealth); rets.append(ret); weights.append(target.copy()); prev=target
        idx=pd.DatetimeIndex(dates)
        r=pd.Series(rets,index=idx); e=pd.Series(vals,index=idx)
        label=f"SPY_XLU10m_{name}"
        summary.append(summarize(r,e,turnover,changes,label,bps,weights))
        for j,d in enumerate(dates):
          daily.append({"date":d,"strategy":label,"cost_bps":bps,"equity":vals[j],
                        "daily_return":rets[j],**{f"weight_{k}":weights[j].get(k,0) for k in ["SPY","IEF","SHY"]}})
    pd.DataFrame(summary).to_csv(os.path.join(a.out,"summary.csv"),index=False)
    pd.DataFrame(daily).to_csv(os.path.join(a.out,"daily_equity.csv"),index=False)
    meta={"source_url":a.url,"start_filter":a.start,"first_common_session":str(dates[0].date()),
      "last_common_session":str(dates[-1].date()),
      "signal":"completed month-end SPY/XLU adjusted-close ratio vs 10 completed months earlier; positive => SPY, otherwise defensive",
      "execution":"next common session open; prior-close to current-open gap on prior weights; current-open to close intraday on target weights",
      "adjusted_open":"raw open * adj_close / close",
      "defensive_allocations":configs,"costs_bps_per_side":costs,
      "turnover":"sum of absolute changes in SPY/IEF/SHY weights; costs applied to that one-way turnover measure",
      "notes":["Fixed defensive blends only; no dynamic yield selector.",
       "This test preserves the frozen SPY/XLU signal and next-session-open execution convention."]}
    with open(os.path.join(a.out,"methodology.json"),"w") as f: json.dump(meta,f,indent=2)
    print(pd.DataFrame(summary).to_string(index=False))
    print(json.dumps(meta,indent=2))

if __name__=="__main__": main()
