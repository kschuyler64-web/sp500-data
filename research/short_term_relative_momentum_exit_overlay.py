#!/usr/bin/env python3
"""One-month SPY/XLU relative-momentum exit-only overlay on frozen Candidate A."""
import argparse, hashlib, json, os
from datetime import datetime, timezone
import duckdb, numpy as np, pandas as pd, exchange_calendars as xc

URL="https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet"
T=["SPY","XLU","QQQ","IEF","XLP"]
DEF={"SPY":0.0,"IEF":0.75,"XLP":0.25}
EVENTS=[
("Great Recession","2007-10-09","2009-03-09"),("2015 correction","2015-05-21","2015-08-25"),
("2015-16 correction","2015-11-03","2016-02-11"),("2018 volatility shock","2018-01-26","2018-02-08"),
("2018 Q4 decline","2018-09-20","2018-12-24"),("COVID decline","2020-02-19","2020-03-23"),
("2022 bear market","2022-01-03","2022-10-12"),("2023 correction","2023-07-31","2023-10-27"),
("2025 correction","2025-02-19","2025-04-08"),("2026 correction 1","2026-01-27","2026-03-30"),
("2026 correction 2","2026-10-06","2026-11-20")]

def run(close, opn, base, short, start, bps, overlay):
    dates=close[T].dropna().index.intersection(opn[T].dropna().index)
    dates=dates[dates>=pd.Timestamp(start)]
    w={"SPY":1.0,"IEF":0.0,"XLP":0.0}; latched=False; wealth=100000.0
    rets=[0.0]; eq=[wealth]; weights=[w.copy()]; decisions=[]; turnover=changes=cost_dollars=0.0
    for i in range(1,len(dates)):
        dt,prev=dates[i],dates[i-1]; target=w.copy()
        if dt.to_period("M")!=prev.to_period("M"):
            p=prev.to_period("M"); b=base.get(p,np.nan); trig=bool(short.get(p,False)); why="hold"
            if pd.notna(b):
                if not bool(b):
                    target=DEF.copy(); latched=False; why="Candidate A defensive"
                elif overlay and latched:
                    target=DEF.copy(); why="overlay latched; Candidate A remains risk-on"
                elif overlay and trig:
                    target=DEF.copy(); latched=True; why="short-term exit trigger"
                else:
                    target={"SPY":1.0,"IEF":0.0,"XLP":0.0}; why="Candidate A risk-on"
            decisions.append({"signal_month":str(p),"execution_date":str(dt.date()),
                "candidate_a_risk_on":None if pd.isna(b) else bool(b),
                "prior_month_ratio_return_negative":trig,"latched":latched,"decision":why,
                "SPY_weight":target["SPY"],"IEF_weight":target["IEF"],"XLP_weight":target["XLP"]})
        tr=sum(abs(target[k]-w[k]) for k in w)
        if tr>1e-12: changes+=1
        turnover+=tr; c=tr*bps/10000; cost_dollars+=wealth*c
        gap=sum(w[k]*(opn.loc[dt,k]/close.loc[prev,k]-1) for k in w)
        intra=sum(target[k]*(close.loc[dt,k]/opn.loc[dt,k]-1) for k in w)
        r=(1+gap)*(1-c)*(1+intra)-1; wealth*=1+r
        rets.append(r); eq.append(wealth); weights.append(target.copy()); w=target
    idx=pd.DatetimeIndex(dates); r=pd.Series(rets,index=idx); e=pd.Series(eq,index=idx)
    sd=r.iloc[1:].std(ddof=1); years=(idx[-1]-idx[0]).days/365.25
    summary={"strategy":"Candidate A + short-term exit overlay" if overlay else "Frozen Leading Candidate A control",
      "overlay_enabled":overlay,"cost_bps_per_traded_side":bps,"start":str(idx[0].date()),"end":str(idx[-1].date()),
      "observations":len(idx),"ending_value_100k":float(e.iloc[-1]),
      "CAGR":float((e.iloc[-1]/100000)**(1/years)-1),"max_drawdown":float((e/e.cummax()-1).min()),
      "annualized_volatility":float(sd*np.sqrt(252)),"Sharpe_rf0":float(r.iloc[1:].mean()/sd*np.sqrt(252)),
      "one_way_turnover":float(turnover),"allocation_changes":int(changes),"estimated_transaction_cost_dollars":float(cost_dollars),
      "average_SPY_weight":float(np.mean([x["SPY"] for x in weights])),
      "average_IEF_weight":float(np.mean([x["IEF"] for x in weights])),
      "average_XLP_weight":float(np.mean([x["XLP"] for x in weights])),
      "defensive_days":int(sum(x["SPY"]==0 for x in weights)),
      "overlay_trigger_exits":sum(x["decision"]=="short-term exit trigger" for x in decisions) if overlay else 0,
      "overlay_latched_months":sum(x["decision"]=="overlay latched; Candidate A remains risk-on" for x in decisions) if overlay else 0}
    daily=pd.DataFrame({"date":idx,"strategy":summary["strategy"],"daily_return":r.values,"equity":e.values})
    for k in w: daily[k+"_weight"]=[x[k] for x in weights]
    return summary,daily,e,pd.DataFrame(decisions)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--start",default="2007-01-01"); ap.add_argument("--end",default="2026-12-03")
    ap.add_argument("--cost-bps",type=float,default=5.0); ap.add_argument("--out",default="exit_overlay_output")
    a=ap.parse_args()
    if a.cost_bps!=5.0: raise ValueError("Frozen test requires 5 bps per traded side")
    os.makedirs(a.out,exist_ok=True); start=pd.Timestamp(a.start); end=pd.Timestamp(a.end)
    warm=(start-pd.DateOffset(years=2)).date(); con=duckdb.connect()
    con.execute("INSTALL httpfs; LOAD httpfs;")
    raw=con.execute(f"""SELECT CAST(date AS DATE) date,ticker,open,close,adj_close,source
      FROM read_parquet('{URL}') WHERE ticker IN ('SPY','XLU','QQQ','IEF','XLP')
      AND date>=DATE '{warm}' AND date<=DATE '{end.date()}' ORDER BY date,ticker""").df()
    if raw.empty: raise RuntimeError("No data returned")
    raw["date"]=pd.to_datetime(raw.date)
    if raw.duplicated(["date","ticker"]).any(): raise RuntimeError("Duplicate date/ticker")
    if raw[["open","close","adj_close"]].isna().any().any() or (raw[["open","close","adj_close"]]<=0).any().any():
        raise RuntimeError("Null or nonpositive price")
    if set(raw.ticker.unique())!=set(T): raise RuntimeError("Ticker coverage mismatch")
    expected=pd.DatetimeIndex(xc.get_calendar("XNYS").sessions_in_range(start,end)).tz_localize(None)
    for t in T:
        obs=pd.DatetimeIndex(raw.loc[(raw.ticker==t)&(raw.date>=start)&(raw.date<=end),"date"].sort_values())
        if len(expected.difference(obs)) or len(obs.difference(expected)): raise RuntimeError(f"{t} XNYS calendar mismatch")
    raw["adj_open"]=raw.open*raw.adj_close/raw.close
    close=raw.pivot(index="date",columns="ticker",values="adj_close")
    opn=raw.pivot(index="date",columns="ticker",values="adj_open")
    m=close[["SPY","XLU"]].resample("ME").last().dropna(); ratio=m.SPY/m.XLU
    ins=ratio[ratio.index>=start]; base_m=ins/ins.shift(10)-1; short_m=ins/ins.shift(1)-1
    base=base_m.gt(0).where(base_m.notna()); short=short_m.lt(0).fillna(False)
    bm=dict(zip(base.index.to_period("M"),base)); sm=dict(zip(short.index.to_period("M"),short))
    summaries=[]; dailies=[]; equities={}; dec=None
    for ov in (False,True):
        s,d,e,dd=run(close,opn,bm,sm,a.start,a.cost_bps,ov)
        summaries.append(s); dailies.append(d); equities[s["strategy"]]=e
        if ov: dec=dd
    pd.DataFrame(summaries).to_csv(os.path.join(a.out,"summary.csv"),index=False)
    pd.concat(dailies,ignore_index=True).to_csv(os.path.join(a.out,"daily_equity.csv"),index=False)
    dec.to_csv(os.path.join(a.out,"monthly_decisions.csv"),index=False)
    ev=[]
    for name,p,t in EVENTS:
        p,t=pd.Timestamp(p),pd.Timestamp(t)
        for label,e in equities.items():
            if p in e.index and t in e.index:
                z=e.loc[p:t]; ev.append({"event":name,"peak_date":str(p.date()),"trough_date":str(t.date()),
                  "strategy":label,"peak_to_trough_return":float(e.loc[t]/e.loc[p]-1),
                  "worst_drawdown_within_window":float((z/z.cummax()-1).min())})
    pd.DataFrame(ev).to_csv(os.path.join(a.out,"event_windows.csv"),index=False)
    meta={"source":URL,"documented_dataset_sha256":"d078a56d7b1c36ebe5119023adc65dbce778eabf29304529607d8be417e6b395",
      "retrieval_utc":datetime.now(timezone.utc).isoformat(),"tickers":T,"start":a.start,"end":a.end,
      "validated_xnys_sessions":len(expected),"control":"Month-end SPY/XLU adjusted-close ratio versus 10 completed months earlier; >0 is 100% SPY, otherwise 75% IEF/25% XLP.",
      "overlay":"Prior completed month 1-month SPY/XLU ratio return <0 exits to 75% IEF/25% XLP at next common session open, only while Candidate A is risk-on.",
      "latch":"Remain defensive while Candidate A remains risk-on. Candidate A's own defensive month clears latch; later Candidate A risk-on month reenters. Overlay has no reentry authority.",
      "execution":"Next common XNYS open; adjusted_open=raw_open*adj_close/raw_close, matching previous Candidate A adjusted-open proxy.",
      "cost":"5 bps per traded side; $100,000 initial capital.",
      "caveat":"Adjusted-open proxy, not explicit issuer-distribution cashflow accounting. Matched control and overlay are generated in same run."}
    open(os.path.join(a.out,"methodology.json"),"w").write(json.dumps(meta,indent=2))
    manifest={}
    for f in ["summary.csv","daily_equity.csv","monthly_decisions.csv","event_windows.csv","methodology.json"]:
        b=open(os.path.join(a.out,f),"rb").read(); manifest[f]={"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()}
    open(os.path.join(a.out,"output_hashes.json"),"w").write(json.dumps(manifest,indent=2))
    print(pd.DataFrame(summaries).to_string(index=False)); print("XNYS sessions:",len(expected))
    if abs(summaries[0]["ending_value_100k"]-886913.76)>2:
        raise RuntimeError(f"Control mismatch: {summaries[0]['ending_value_100k']:.2f} vs 886913.76")

if __name__=="__main__": main()
