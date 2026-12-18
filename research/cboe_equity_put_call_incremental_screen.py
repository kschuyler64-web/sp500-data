#!/usr/bin/env python3
"""Exploratory CBOE Equity put/call incremental downside-warning screen."""
from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path
import numpy as np,pandas as pd,exchange_calendars as xcals
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score,brier_score_loss
EXPECTED_EQUITY_SHA="95dd869cf3fcddcecc3746a35cf63d5f298a5ac82a84e719d8b37c051ace3b70"
EXPECTED_SPY_SHA="7d3e87cdf7b94478e58737252c63c81740bed7a8792df8cd5a1f4a174c0537f6"
PRICE=["spy_mom20","spy_vol20","spy_dist252_high","spy_sma50_gap"]
EQ=["equity_pc_mean5","equity_pc_change5"]
TRAIN_END=pd.Timestamp("2018-10-01");TEST_START=pd.Timestamp("2019-01-02");TEST_END=pd.Timestamp("2026-09-18")
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load_spy(path):
 if sha(path)!=EXPECTED_SPY_SHA:raise ValueError("SPY panel hash mismatch")
 d=pd.read_csv(path,parse_dates=["date"]).set_index("date").sort_index()
 if len(d)!=5019 or str(d.index.min().date())!="2007-01-03" or str(d.index.max().date())!="2026-12-14":raise ValueError("SPY panel coverage changed")
 if d.index.has_duplicates or d[["adj_close","volume"]].isna().any().any() or (d.adj_close<=0).any():raise ValueError("SPY panel integrity error")
 return d
def load_equity(path):
 if sha(path)!=EXPECTED_EQUITY_SHA:raise ValueError("CBOE equity ratio panel hash mismatch")
 c=pd.read_csv(path,parse_dates=["date"]).sort_values("date")
 if len(c)!=5061 or str(c.date.min().date())!="2006-11-01" or str(c.date.max().date())!="2026-12-15":raise ValueError("CBOE equity panel coverage changed")
 if c.date.duplicated().any() or c.equity_pc.isna().any() or (c.equity_pc<=0).any():raise ValueError("CBOE equity ratio integrity error")
 # Documented 2012-06-11 equity-volume definition change; exclude all earlier values.
 c=c.loc[c.date>=pd.Timestamp("2012-06-11"),["date","equity_pc"]].copy()
 c["equity_pc_mean5"]=c.equity_pc.rolling(5,min_periods=5).mean()
 c["equity_pc_change5"]=c.equity_pc-c.equity_pc.shift(5)
 cal=xcals.get_calendar("XNYS",start="2012-01-03",end="2026-12-31")
 sessions=pd.DatetimeIndex(cal.sessions_in_range(pd.Timestamp("2012-01-03"),pd.Timestamp("2026-12-31"))).tz_localize(None).normalize()
 # Daily close is usable only at the next XNYS session open.
 idx=sessions.searchsorted(pd.DatetimeIndex(c.date),side="right")
 if (idx>=len(sessions)).any():raise ValueError("CBOE equity availability date outside calendar")
 c["available_date"]=sessions[idx]
 if c.available_date.duplicated().any():raise ValueError("Duplicate CBOE equity availability sessions")
 return c
def add_price_features(d):
 p=d.adj_close;r=p.pct_change()
 d["spy_mom20"]=p/p.shift(20)-1;d["spy_vol20"]=r.rolling(20).std(ddof=1)*np.sqrt(252)
 d["spy_dist252_high"]=p/p.rolling(252).max()-1;d["spy_sma50_gap"]=p/p.rolling(50).mean()-1
 a=p.to_numpy(float);n=len(d);dd20=np.full(n,np.nan);dd60=np.full(n,np.nan);ret20=np.full(n,np.nan);ret60=np.full(n,np.nan)
 for i in range(n-60):
  dd20[i]=np.min(a[i+1:i+21])/a[i]-1;dd60[i]=np.min(a[i+1:i+61])/a[i]-1
  ret20[i]=a[i+20]/a[i]-1;ret60[i]=a[i+60]/a[i]-1
 d["fwd_min_dd20"]=dd20;d["fwd_min_dd60"]=dd60;d["fwd_ret20"]=ret20;d["fwd_ret60"]=ret60
 d["event_dd5_20"]=(dd20<=-.05).astype(float);d["event_dd8_60"]=(dd60<=-.08).astype(float)
 d.loc[np.isnan(dd20),"event_dd5_20"]=np.nan;d.loc[np.isnan(dd60),"event_dd8_60"]=np.nan
 return d.replace([np.inf,-np.inf],np.nan)
def score(train,test,features,target,name):
 m=make_pipeline(StandardScaler(),LogisticRegression(C=1.,max_iter=2000,solver="lbfgs"))
 m.fit(train[features],train[target].astype(int));p=m.predict_proba(test[features])[:,1];y=test[target].astype(int).to_numpy()
 cutoff=float(np.quantile(p,.90));alert=p>=cutoff;tp=int((alert&(y==1)).sum());fp=int((alert&(y==0)).sum());tn=int((~alert&(y==0)).sum());events=int(y.sum())
 met={"model":name,"target":target,"n":len(y),"events":events,"event_rate":float(y.mean()),"brier":float(brier_score_loss(y,p)),
  "constant_rate_brier":float(brier_score_loss(y,np.full(len(y),y.mean()))),"auc":float(roc_auc_score(y,p)),
  "top_decile_alerts":int(alert.sum()),"top_decile_event_rate_precision":float(tp/alert.sum()),"top_decile_recall":float(tp/events),
  "top_decile_false_positive_rate":float(fp/(fp+tn)),"top_decile_threshold":cutoff}
 pred=pd.DataFrame({"date":test.index.strftime("%Y-%m-%d"),"target":target,"model":name,"probability":p,"observed_event":y,
  "fwd_min_dd20":test.fwd_min_dd20.to_numpy(),"fwd_min_dd60":test.fwd_min_dd60.to_numpy(),"fwd_ret20":test.fwd_ret20.to_numpy(),"fwd_ret60":test.fwd_ret60.to_numpy()})
 return met,pred
def main():
 ap=argparse.ArgumentParser();ap.add_argument("--spy",required=True);ap.add_argument("--equity",required=True);ap.add_argument("--out",required=True);a=ap.parse_args()
 out=Path(a.out);out.mkdir(parents=True,exist_ok=True);spy=load_spy(a.spy);eq=load_equity(a.equity)
 daily=spy.join(eq.set_index("available_date")[EQ+["date"]],how="left");daily[EQ]=daily[EQ].ffill();daily["equity_report_date"]=daily.date.ffill();daily=daily.drop(columns=["date"])
 daily["equity_pc_age_calendar_days"]=(pd.Series(daily.index,index=daily.index)-daily.equity_report_date).dt.days
 if daily.equity_pc_age_calendar_days.dropna().max()>5:raise ValueError("CBOE equity ratio as-of age exceeds five days")
 d=add_price_features(daily);needed=PRICE+EQ+["event_dd5_20","event_dd8_60","fwd_min_dd20","fwd_min_dd60","fwd_ret20","fwd_ret60"]
 d=d.dropna(subset=needed)
 train=d.loc[(d.index>=pd.Timestamp("2012-06-11"))&(d.index<TRAIN_END)].copy()
 test=d.loc[(d.index>=TEST_START)&(d.index<=TEST_END)].copy()
 if len(train)<1200 or len(test)<1000:raise ValueError(f"Insufficient matched sample train={len(train)} test={len(test)}")
 metrics=[];preds=[];diagnostics=[]
 for target in ["event_dd5_20","event_dd8_60"]:
  for name,features in [("PRICE_ONLY_MATCHED",PRICE),("PRICE_PLUS_CBOE_EQUITY_PC",PRICE+EQ)]:
   m,p=score(train,test,features,target,name);metrics.append(m);preds.append(p)
  for sample,lo,hi in [("ALL_HOLDOUT","2019-01-02","2026-09-18"),("MONTH_END","2019-01-02","2026-09-18"),("2019-2022","2019-01-02","2022-12-31"),("2023+","2023-01-01","2026-09-18")]:
   month_last=~test.index.to_period("M").duplicated(keep="last")
   month_dates=set(test.index[month_last].strftime("%Y-%m-%d"))
   for pframe in preds[-2:]:
    g=pframe.copy()
    if sample=="MONTH_END":g=g[g.date.isin(month_dates)]
    else:g=g[(g.date>=lo)&(g.date<=hi)]
    y=g.observed_event.to_numpy(int);prob=g.probability.to_numpy(float)
    diagnostics.append({"sample":sample,"model":g.model.iloc[0],"target":target,"n":len(g),"events":int(y.sum()),
     "event_rate":float(y.mean()),"brier":float(brier_score_loss(y,prob)),"auc":float(roc_auc_score(y,prob)) if len(np.unique(y))==2 else None})
 pred=pd.concat(preds,ignore_index=True);cal=[]
 for (target,name),g0 in pred.groupby(["target","model"]):
  g=g0.sort_values("probability").reset_index(drop=True).copy();g["decile"]=pd.qcut(g.index+1,10,labels=False,duplicates="drop")+1
  for dec,b in g.groupby("decile"):cal.append({"target":target,"model":name,"decile":int(dec),"n":len(b),
   "mean_predicted_probability":float(b.probability.mean()),"observed_event_rate":float(b.observed_event.mean())})
 pd.DataFrame(metrics).to_csv(out/"holdout_metrics.csv",index=False);pred.to_csv(out/"holdout_predictions.csv",index=False)
 pd.DataFrame(diagnostics).to_csv(out/"diagnostic_metrics.csv",index=False);pd.DataFrame(cal).to_csv(out/"calibration_deciles.csv",index=False)
 eq.to_csv(out/"cboe_equity_put_call_features_by_trade_date.csv",index=False)
 d.reset_index(names="date").to_csv(out/"daily_aligned_features_and_labels.csv",index=False)
 manifest={"screen":"Exploratory CBOE Equity put/call ratio incremental downside screen","status":"EXPLORATORY_NOT_PREREGISTERED",
  "inputs":{"equity_csv_sha256":sha(a.equity),"spy_csv_sha256":sha(a.spy)},
  "source":{"first_date":"2006-11-01","last_date":"2026-12-15","combined_rows":5061,"model_start":"2012-06-11",
   "methodology_change":"Equity volume definition changed 2012-06-11; pre-break data excluded.",
   "availability":"Next XNYS session open after trade date"},
  "features":EQ,"definitions":"Five-session trailing mean and five-session absolute change of the CBOE Equity put/call ratio.",
  "sample":{"train_start":str(train.index.min().date()),"train_end":str(train.index.max().date()),"train_n":len(train),
   "holdout_start":str(test.index.min().date()),"holdout_end":str(test.index.max().date()),"holdout_n":len(test)},
  "method":"Matched price-only and price-plus-equity-PCR; StandardScaler fit on training only; L2 logistic regression C=1.0; top-decile alert budget; no holdout tuning.",
  "targets":{"event_dd5_20":"next-20-session minimum SPY adjusted close <= -5%","event_dd8_60":"next-60-session minimum SPY adjusted close <= -8%"},
  "limitations":["Exploratory pilot, not preregistered before initial calculation.","CBOE source transition has no overlap date.","CBOE disclaims guaranteed accuracy.","Predictive screen only, not a portfolio backtest.","Daily forward labels overlap."],"outputs":{}}
 for p in out.iterdir():
  if p.is_file() and p.name!="run_manifest.json":manifest["outputs"][p.name]={"bytes":p.stat().st_size,"sha256":sha(p)}
 (out/"run_manifest.json").write_text(json.dumps(manifest,indent=2))
 print(pd.DataFrame(metrics).to_string(index=False));print(pd.DataFrame(diagnostics).to_string(index=False));print(json.dumps(manifest,indent=2))
if __name__=="__main__":main()
