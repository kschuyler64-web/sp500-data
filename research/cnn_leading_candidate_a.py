#!/usr/bin/env python3
"""CNN Fear & Greed overlay test for frozen Leading Candidate A.

Baseline: completed month-end SPY/XLU adjusted-close ratio vs 10 completed
months earlier. Positive => SPY; otherwise 75% IEF / 25% XLP.
CNN overlays may delay ONLY defensive-to-SPY re-entry; they never alter exits.
Execution is next common-session open, 5 bps per one-way traded weight.
"""
import argparse, json, os
import duckdb
import numpy as np
import pandas as pd

URL = "https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet"
CNN_URL = "https://raw.githubusercontent.com/whit3rabbit/fear-greed-data/main/datasets/cnn_fear_greed.csv"

def metrics(name, dates, nav, daily_ret, turnover, changes):
    e = pd.Series(nav, index=dates)
    r = pd.Series(daily_ret, index=dates)
    years = (dates[-1] - dates[0]).days / 365.25
    dd = e / e.cummax() - 1
    return {
        "strategy": name, "start": str(dates[0].date()), "end": str(dates[-1].date()),
        "sessions": len(dates), "ending_value_100k": float(e.iloc[-1]),
        "CAGR": float((e.iloc[-1]/e.iloc[0])**(1/years)-1),
        "max_drawdown": float(dd.min()),
        "annualized_volatility": float(r.std(ddof=1)*np.sqrt(252)),
        "Sharpe_rf0": float(r.mean()/r.std(ddof=1)*np.sqrt(252)),
        "one_way_turnover": float(turnover), "allocation_changes": int(changes)
    }

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--start",default="2021-02-01")
    p.add_argument("--cost-bps",type=float,default=5.0)
    p.add_argument("--out",default="cnn_overlay_output")
    a=p.parse_args()
    os.makedirs(a.out,exist_ok=True)
    con=duckdb.connect()
    con.execute("INSTALL httpfs; LOAD httpfs;")
    raw=con.execute(f"""
      SELECT CAST(date AS DATE) date,ticker,open,close,adj_close
      FROM read_parquet('{URL}')
      WHERE ticker IN ('SPY','XLU','IEF','XLP')
        AND date >= DATE '2007-01-01'
      ORDER BY date,ticker
    """).df()
    raw["date"]=pd.to_datetime(raw["date"])
    raw=raw.dropna(subset=["open","close","adj_close"])
    raw["adj_open"]=raw["open"]*raw["adj_close"]/raw["close"]
    close=raw.pivot(index="date",columns="ticker",values="adj_close")
    opn=raw.pivot(index="date",columns="ticker",values="adj_open")
    tickers=["SPY","XLU","IEF","XLP"]
    dates=close[tickers].dropna().index.intersection(opn[tickers].dropna().index)
    monthly=close[["SPY","XLU"]].resample("ME").last().dropna()
    ratio=monthly.SPY/monthly.XLU
    mom=ratio/ratio.shift(10)-1
    signals=dict(zip(monthly.index.to_period("M"),mom.gt(0).where(mom.notna())))

    cnn=pd.read_csv(CNN_URL)
    cnn["Date"]=pd.to_datetime(cnn["Date"])
    cnn=cnn.rename(columns={"Fear Greed":"fg"}).set_index("Date")["fg"].sort_index()
    cnn=cnn[~cnn.index.duplicated(keep="last")]
    # Align last published CNN close to each exchange session; no backward-looking leakage.
    cal=pd.DataFrame(index=dates)
    cal["fg"]=cnn.reindex(dates).ffill()
    cal=cal.loc[pd.Timestamp(a.start):].dropna(subset=["fg"])
    dates=cal.index
    if len(dates)<100: raise RuntimeError("Insufficient CNN overlap")
    cal["chg5"]=cal.fg-cal.fg.shift(5)
    cal["chg10"]=cal.fg-cal.fg.shift(10)
    # Baseline signal on the last completed month-end; execute next common session.
    configs={
      "BASELINE_no_CNN": lambda i, s: True,
      "CNN_A_extreme_fear_recovery": lambda i,s: (True if cal.fg.iloc[max(0,i-41):i].min() >= 25 else cal.fg.iloc[i-1] >= 25) if i>0 else False,
      "CNN_B_rise_10pts_5sessions": lambda i,s: (cal.chg5.iloc[i-1] >= 10) if i>0 else False,
      "CNN_C_rise_15pts_10sessions": lambda i,s: (cal.chg10.iloc[i-1] >= 15) if i>0 else False,
    }
    out=[]; daily=[]
    for name,gate in configs.items():
      # Each strategy begins fully invested in SPY on the first overlap session.
      weights={"SPY":1.0,"XLU":0.0,"IEF":0.0,"XLP":0.0}
      nav=100000.0; navs=[nav]; rets=[0.0]; wlog=[weights.copy()]
      turnover=0.0; changes=0
      for i in range(1,len(dates)):
        prev,dt=dates[i-1],dates[i]
        target=weights.copy()
        # Month-end decision becomes effective at the next common-session open.
        if dt.to_period("M") != prev.to_period("M"):
          sig=signals.get(prev.to_period("M"),np.nan)
          if pd.notna(sig):
            if bool(sig):
              # Base wants SPY. CNN variants defer re-entry only if currently defensive.
              if weights["SPY"] < 0.999 and gate(i, sig):
                target={"SPY":1.0,"XLU":0.0,"IEF":0.0,"XLP":0.0}
            else:
              target={"SPY":0.0,"XLU":0.0,"IEF":0.75,"XLP":0.25}
        # On non-month-end sessions, a pending re-entry can trigger when the
        # daily CNN confirmation becomes true, but only if the latest base
        # month-end ratio signal is positive.
        latest_period=prev.to_period("M")
        eligible=signals.get(latest_period,np.nan)
        if weights["SPY"] < 0.999 and pd.notna(eligible) and bool(eligible) and gate(i,eligible):
          target={"SPY":1.0,"XLU":0.0,"IEF":0.0,"XLP":0.0}
        traded=sum(abs(target[k]-weights[k]) for k in tickers)
        if traded>1e-12: changes+=1
        turnover+=traded
        gap=sum(weights[k]*(opn.loc[dt,k]/close.loc[prev,k]-1) for k in tickers if weights[k])
        intraday=sum(target[k]*(close.loc[dt,k]/opn.loc[dt,k]-1) for k in tickers if target[k])
        ret=(1+gap)*(1-traded*a.cost_bps/10000)*(1+intraday)-1
        nav*=1+ret
        navs.append(nav); rets.append(ret); wlog.append(target.copy())
        weights=target
      out.append(metrics(name,dates,navs,rets,turnover,changes))
      for j,dt in enumerate(dates):
        daily.append({"date":dt,"strategy":name,"equity":navs[j],"daily_return":rets[j],
                      **{f"weight_{k}":wlog[j][k] for k in tickers},
                      "cnn_fear_greed":cal.fg.iloc[j]})
    # SPY buy-and-hold on identical overlap dates and next-open convention.
    spy_nav=100000.0; spy_n=[spy_nav]; spy_r=[0.0]
    for i in range(1,len(dates)):
      prev,dt=dates[i-1],dates[i]
      ret=(opn.loc[dt,"SPY"]/close.loc[prev,"SPY"]-1)*(close.loc[dt,"SPY"]/opn.loc[dt,"SPY"]-1)
      spy_nav*=1+ret; spy_n.append(spy_nav); spy_r.append(ret)
    out.append(metrics("SPY_buy_and_hold",dates,spy_n,spy_r,0,0))
    pd.DataFrame(out).to_csv(os.path.join(a.out,"summary.csv"),index=False)
    pd.DataFrame(daily).to_csv(os.path.join(a.out,"daily_equity.csv"),index=False)
    with open(os.path.join(a.out,"methodology.json"),"w") as f:
      json.dump({"baseline":"Monthly SPY/XLU adjusted-close ratio vs 10 completed months earlier; positive=100% SPY; negative=75% IEF/25% XLP.",
        "cnn_overlays":"Only delay defensive-to-SPY re-entry after base monthly signal turns positive. Exit to defensive remains unchanged.",
        "A":"If CNN Fear & Greed is below 25 at qualifying close, wait until it is >=25.",
        "B":"Wait until CNN index has risen >=10 points over 5 sessions.",
        "C":"Wait until CNN index has risen >=15 points over 10 sessions.",
        "signal_timing":"CNN close on day t can trigger execution at next common-session open; no same-close fills.",
        "prices":"Canonical adj_close and adjusted-open approximation raw_open*adj_close/raw_close; identical to source Leading Candidate A test.",
        "cost_bps_per_side":a.cost_bps,"initial_capital":100000,
        "sample_start":str(dates[0].date()),"sample_end":str(dates[-1].date()),
        "cnn_source":CNN_URL,"limitations":["CNN history begins 2021-02-01; comparison is limited to overlap.",
        "CNN variants are predeclared exploratory overlays, not approved live rules.",
        "CNN index overlaps conceptually with market breadth, momentum, volatility and risk appetite already represented in price ratio; incremental value must be assessed."]},f,indent=2)
    print(pd.DataFrame(out).to_string(index=False))
    print("CNN rows:",len(cnn),"CNN overlap sessions:",len(dates))

if __name__=="__main__": main()
