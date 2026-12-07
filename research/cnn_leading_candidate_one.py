#!/usr/bin/env python3
import os, json, argparse
import duckdb, numpy as np, pandas as pd

URL = "https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet"
CNN_URL = "https://raw.githubusercontent.com/whit3rabbit/fear-greed-data/main/datasets/cnn_fear_greed.csv"
def metrics(name, dates, rets, vals, turnover, changes):
    r=pd.Series(rets,index=pd.DatetimeIndex(dates)); e=pd.Series(vals,index=r.index)
    years=(r.index[-1]-r.index[0]).days/365.25
    return {"strategy":name,"start":str(r.index[0].date()),"end":str(r.index[-1].date()),
      "observations":len(r),"ending_value_100k":float(e.iloc[-1]),
      "CAGR":float((e.iloc[-1]/e.iloc[0])**(1/years)-1),
      "max_drawdown":float((e/e.cummax()-1).min()),
      "annualized_volatility":float(r.std(ddof=1)*np.sqrt(252)),
      "Sharpe_rf0":float(r.mean()/r.std(ddof=1)*np.sqrt(252)),
      "total_one_way_turnover":float(turnover),"allocation_changes":int(changes)}
def main():
 p=argparse.ArgumentParser(); p.add_argument("--start",default="2021-02-01"); p.add_argument("--costs",default="5"); p.add_argument("--out",default="cnn_output"); a=p.parse_args()
 os.makedirs(a.out,exist_ok=True)
 con=duckdb.connect(); con.execute("INSTALL httpfs; LOAD httpfs;")
 raw=con.execute(f"""SELECT CAST(date AS DATE) date,ticker,open,close,adj_close FROM read_parquet('{URL}')
 WHERE ticker IN ('SPY','XLU','IEF','XLP') AND date>=DATE '{a.start}' ORDER BY date,ticker""").df()
 raw["date"]=pd.to_datetime(raw.date); raw=raw.dropna(subset=["open","close","adj_close"])
 raw["adj_open"]=raw.open*raw.adj_close/raw.close
 close=raw.pivot(index="date",columns="ticker",values="adj_close")
 opn=raw.pivot(index="date",columns="ticker",values="adj_open")
 keys=["SPY","XLU","IEF","XLP"]; close=close[keys].dropna(); opn=opn[keys].dropna()
 dates=list(close.index.intersection(opn.index))
 monthly=close[["SPY","XLU"]].resample("ME").last().dropna()
 ratio=monthly.SPY/monthly.XLU; mom=ratio/ratio.shift(10)-1
 base=dict(zip(monthly.index.to_period("M"),mom.gt(0).where(mom.notna())))
 cnn=pd.read_csv(CNN_URL); cnn["Date"]=pd.to_datetime(cnn["Date"]); cnn=cnn.drop_duplicates("Date",keep="last").set_index("Date").sort_index()
 # Map latest CNN observation available on or before each common market session.
 fear=cnn["Fear Greed"].astype(float).reindex(pd.DatetimeIndex(dates),method="ffill")
 configs=["BASELINE","A_extreme_fear_recovery","B_10pt_5session_rise","C_15pt_10session_rise"]
 costs=[float(x) for x in a.costs.split(",")]
 summaries=[]; daily=[]
 for name in configs:
  for bps in costs:
   prev={"SPY":1.,"XLU":0.,"IEF":0.,"XLP":0.}; wealth=100000.; vals=[wealth]; rets=[0.]; weights=[prev.copy()]; turnover=0.; changes=0
   for i in range(1,len(dates)):
    dt, prior=dates[i],dates[i-1]; target=prev.copy()
    if dt.to_period("M") != prior.to_period("M"):
     s=base.get(prior.to_period("M"),np.nan)
     if pd.notna(s):
      if not bool(s):
       target={"SPY":0.,"XLU":0.,"IEF":.75,"XLP":.25}
      elif name=="BASELINE" or prev["SPY"]>0.5:
       target={"SPY":1.,"XLU":0.,"IEF":0.,"XLP":0.}
      else:
       j=i-1; f=fear.iloc[j]
       if name=="A_extreme_fear_recovery":
        lo=max(0,j-20); recent_low=bool((fear.iloc[lo:j+1]<25).any())
        ok=(not recent_low) or (j>0 and fear.iloc[j-1]<=25 and f>25)
       elif name=="B_10pt_5session_rise":
        ok=(j>=5 and pd.notna(fear.iloc[j-5]) and f-fear.iloc[j-5]>=10)
       elif name=="C_15pt_10session_rise":
        ok=(j>=10 and pd.notna(fear.iloc[j-10]) and f-fear.iloc[j-10]>=15)
       else: ok=True
       if ok: target={"SPY":1.,"XLU":0.,"IEF":0.,"XLP":0.}
    traded=sum(abs(target[k]-prev[k]) for k in keys)
    if traded>1e-12: changes+=1
    turnover+=traded
    gap=sum(prev[k]*(opn.loc[dt,k]/close.loc[prior,k]-1) for k in keys if prev[k])
    intraday=sum(target[k]*(close.loc[dt,k]/opn.loc[dt,k]-1) for k in keys if target[k])
    ret=(1+gap)*(1-traded*bps/10000)*(1+intraday)-1
    wealth*=1+ret; vals.append(wealth); rets.append(ret); weights.append(target.copy()); prev=target
   summaries.append(metrics(name,dates,rets,vals,turnover,changes))
   for j,dt in enumerate(dates):
    daily.append({"date":dt,"strategy":name,"cost_bps":bps,"equity":vals[j],"daily_return":rets[j],
      "weight_SPY":weights[j]["SPY"],"weight_IEF":weights[j]["IEF"],"weight_XLP":weights[j]["XLP"]})
 pd.DataFrame(summaries).to_csv(os.path.join(a.out,"summary.csv"),index=False)
 pd.DataFrame(daily).to_csv(os.path.join(a.out,"daily_equity.csv"),index=False)
 meta={"candidate":"Leading Candidate One","signal":"completed month-end SPY/XLU adjusted-close ratio versus 10 completed months earlier; positive => SPY; negative => 75% IEF/25% XLP",
 "CNN_overlay":"Only gates a transition from defensive to SPY at the next monthly signal review; it never changes the underlying SPY/XLU signal or defensive weights.",
 "variants":{"A_extreme_fear_recovery":"If any CNN reading <25 in prior 20 sessions, require latest reading >25 after previous reading <=25; otherwise no gate.",
 "B_10pt_5session_rise":"Require CNN Fear & Greed to rise >=10 points over 5 sessions.",
 "C_15pt_10session_rise":"Require CNN Fear & Greed to rise >=15 points over 10 sessions."},
 "execution":"Next common session open; prior-close/current-open gap on previous weights; current-open/close intraday return on target weights.",
 "adjusted_open":"raw open * adj_close / raw close","defensive_allocation":{"IEF":0.75,"XLP":0.25},
 "costs_bps_per_side":costs,"initial_capital":100000,"sample_start":str(dates[0].date()),"sample_end":str(dates[-1].date()),
 "fair_comparison":"Baseline rerun on the identical CNN-overlap sample and price calendar."}
 with open(os.path.join(a.out,"methodology.json"),"w") as f: json.dump(meta,f,indent=2)
 print(pd.DataFrame(summaries).to_string(index=False))
if __name__=="__main__": main()
