#!/usr/bin/env python3
"""Frozen SPY/XLU 10-month ratio signal; compare defensive asset choices.

Candidates: XLU, XLP, XLV, equal-weight XLU/XLP/XLV, and IEF benchmark.
Monthly signal is unchanged and always calculated from SPY/XLU. Positive means
SPY; otherwise hold candidate defensive allocation. Next common session OPEN
execution; adjusted open = raw open*adj_close/close. Gap return uses prior
weights; intraday return uses target weights. Costs use sum(abs(weight changes)).
"""
import argparse,json,os
import duckdb,numpy as np,pandas as pd
URL="https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet"
def metrics(r,e,to,n,label,bps,weights):
    years=(r.index[-1]-r.index[0]).days/365.25; dd=e/e.cummax()-1
    return {"strategy":label,"cost_bps_per_side":bps,"start":str(r.index[0].date()),
      "end":str(r.index[-1].date()),"observations":len(r),"ending_value_100k":float(e.iloc[-1]),
      "CAGR":float((e.iloc[-1]/e.iloc[0])**(1/years)-1),"max_drawdown":float(dd.min()),
      "annualized_volatility":float(r.std(ddof=1)*np.sqrt(252)),
      "Sharpe_rf0":float(r.mean()/r.std(ddof=1)*np.sqrt(252)),
      "total_one_way_turnover":float(to),"allocation_changes":int(n),
      **{f"average_{k}_weight":float(np.mean([w.get(k,0) for w in weights])) for k in ["SPY","XLU","XLP","XLV","IEF"]}}
def main():
 p=argparse.ArgumentParser();p.add_argument("--url",default=URL);p.add_argument("--start",default="2007-01-01");p.add_argument("--costs",default="0,5,10,20");p.add_argument("--out",default="sector_output");a=p.parse_args()
 os.makedirs(a.out,exist_ok=True);c=duckdb.connect();c.execute("INSTALL httpfs;LOAD httpfs;")
 q=f"""SELECT CAST(date AS DATE) date,ticker,open,close,adj_close FROM read_parquet('{a.url}')
 WHERE ticker IN ('SPY','XLU','XLP','XLV','IEF') AND date>=DATE '{a.start}' ORDER BY date,ticker"""
 raw=c.execute(q).df()
 if raw.empty: raise RuntimeError("Canonical source returned no rows")
 raw.date=pd.to_datetime(raw.date);raw=raw.dropna(subset=["open","close","adj_close"]);raw["adj_open"]=raw.open*raw.adj_close/raw.close
 cl=raw.pivot(index="date",columns="ticker",values="adj_close");op=raw.pivot(index="date",columns="ticker",values="adj_open")
 required={"SPY","XLU","XLP","XLV","IEF"}
 if not required.issubset(cl.columns): raise RuntimeError(f"Missing required canonical tickers: {required-set(cl.columns)}")
 m=cl[["SPY","XLU"]].resample("ME").last().dropna();mom=(m.SPY/m.XLU)/(m.SPY/m.XLU).shift(10)-1
 sig=dict(zip(m.index.to_period("M"),mom.gt(0).where(mom.notna())))
 configs={"XLU_100":{"XLU":1.0},"XLP_100":{"XLP":1.0},"XLV_100":{"XLV":1.0},
          "SECTOR_EQUAL_3":{"XLU":1/3,"XLP":1/3,"XLV":1/3},"IEF_100":{"IEF":1.0}}
 dates=list(cl[["SPY","XLU","XLP","XLV","IEF"]].dropna().index.intersection(op[["SPY","XLU","XLP","XLV","IEF"]].dropna().index))
 if len(dates)<300: raise RuntimeError("Insufficient common sessions")
 rows=[];daily=[]
 for name,dw in configs.items():
  for bps in [float(x) for x in a.costs.split(",") if x.strip()]:
   prev={"SPY":1.,"XLU":0.,"XLP":0.,"XLV":0.,"IEF":0.};wealth=100000.;vals=[wealth];rets=[0.];ws=[prev.copy()];turn=0.;changes=0
   for i in range(1,len(dates)):
    dt,prior=dates[i],dates[i-1];target=prev.copy()
    if dt.to_period("M")!=prior.to_period("M"):
     s=sig.get(prior.to_period("M"),np.nan)
     if pd.notna(s): target={"SPY":1.,"XLU":0.,"XLP":0.,"XLV":0.,"IEF":0.} if bool(s) else {"SPY":0.,"XLU":0.,"XLP":0.,"XLV":0.,"IEF":0.,**dw}
    t=sum(abs(target[k]-prev[k]) for k in prev)
    if t>1e-12:changes+=1
    turn+=t
    gap=sum(prev[k]*(op.loc[dt,k]/cl.loc[prior,k]-1) for k in prev if prev[k])
    intra=sum(target[k]*(cl.loc[dt,k]/op.loc[dt,k]-1) for k in target if target[k])
    ret=(1+gap)*(1-t*bps/10000)*(1+intra)-1;wealth*=1+ret
    vals.append(wealth);rets.append(ret);ws.append(target.copy());prev=target
   ix=pd.DatetimeIndex(dates);r=pd.Series(rets,index=ix);e=pd.Series(vals,index=ix);label="SPY_XLU10m_"+name
   rows.append(metrics(r,e,turn,changes,label,bps,ws))
   for j,d in enumerate(dates):
    daily.append({"date":d,"strategy":label,"cost_bps":bps,"equity":vals[j],"daily_return":rets[j],**{f"weight_{k}":ws[j].get(k,0) for k in ["SPY","XLU","XLP","XLV","IEF"]}})
 pd.DataFrame(rows).to_csv(os.path.join(a.out,"summary.csv"),index=False);pd.DataFrame(daily).to_csv(os.path.join(a.out,"daily_equity.csv"),index=False)
 meta={"source_url":a.url,"first_common_session":str(dates[0].date()),"last_common_session":str(dates[-1].date()),"signal":"Frozen completed month-end SPY/XLU adjusted-close ratio vs 10 completed months earlier; positive => SPY, otherwise candidate defensive allocation","execution":"next common session open; prior-close/current-open gap on prior weights; current-open/close intraday on target weights","adjusted_open":"raw open*adj_close/close","defensive_configs":configs,"costs_bps_per_side":[float(x) for x in a.costs.split(",") if x.strip()],"turnover":"sum absolute weight changes across all instruments; costs charged on that turnover"}
 json.dump(meta,open(os.path.join(a.out,"methodology.json"),"w"),indent=2);print(pd.DataFrame(rows).to_string(index=False));print(json.dumps(meta,indent=2))
if __name__=="__main__":main()
