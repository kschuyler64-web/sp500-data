#!/usr/bin/env python3
"""Preregistered VIX-implied minus SPY trailing realized-variance screen."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, brier_score_loss

EXPECTED_VIX_SHA="60a26903e3a6a8a523d1323c05df862f041c0dba1d413ca35c1d7084edb3ac65"
EXPECTED_SPY_SHA="7d3e87cdf7b94478e58737252c63c81740bed7a8792df8cd5a1f4a174c0537f6"
PRICE=["spy_mom20","spy_vol20","spy_dist252_high","spy_sma50_gap"]
VRP=["vix_vrp_mean5","vix_vrp_change5"]
TRAIN_END=pd.Timestamp("2018-10-01")
TEST_START=pd.Timestamp("2019-01-02")
TEST_END=pd.Timestamp("2026-09-18")

def sha(path):
 h=hashlib.sha256()
 with Path(path).open("rb") as f:
  for b in iter(lambda:f.read(8*1024*1024),b""): h.update(b)
 return h.hexdigest()

def load_spy(path):
 actual=sha(path)
 if actual!=EXPECTED_SPY_SHA: raise ValueError(f"SPY source hash mismatch: {actual}")
 d=pd.read_csv(path,parse_dates=["date"]).set_index("date").sort_index()
 if d.index.has_duplicates or d[["adj_close","volume"]].isna().any().any(): raise ValueError("SPY source integrity failure")
 if (d.adj_close<=0).any() or (d.volume<0).any(): raise ValueError("Invalid SPY prices or volume")
 if str(d.index.min().date())!="2007-01-03" or str(d.index.max().date())!="2026-12-14" or len(d)!=5019:
  raise ValueError("SPY panel dates/row count differ from pinned source")
 return d

def load_vix(path):
 actual=sha(path)
 if actual!=EXPECTED_VIX_SHA: raise ValueError(f"VIX source hash mismatch: {actual}")
 v=pd.read_csv(path,parse_dates=["date"]).sort_values("date")
 v["date"]=v["date"].dt.normalize()
 v["vix"]=pd.to_numeric(v["vix"],errors="coerce")
 if v["date"].duplicated().any() or v["vix"].isna().any() or (v["vix"]<=0).any():
  raise ValueError("VIX XNYS source integrity failure")
 if len(v)!=5021 or str(v["date"].min().date())!="2007-01-03" or str(v["date"].max().date())!="2026-12-16":
  raise ValueError("VIX XNYS source coverage changed")
 return v.set_index("date")["vix"]

def build_vrp(spy,vix):
 if not spy.index.isin(vix.index).all(): raise ValueError("VIX does not cover all SPY sessions")
 r=np.log(spy.adj_close).diff()
 realized_variance=r.rolling(21,min_periods=21).var(ddof=1)*252
 implied_variance=(vix.reindex(spy.index)/100.0)**2
 vrp=implied_variance-realized_variance
 f=pd.DataFrame(index=spy.index)
 f["vix_implied_variance"]=implied_variance
 f["spy_realized_variance21"]=realized_variance
 f["vix_minus_realized_variance"]=vrp
 f["vix_vrp_mean5"]=vrp.rolling(5,min_periods=5).mean().shift(1)
 f["vix_vrp_change5"]=(vrp-vrp.shift(5)).shift(1)
 f["vix_trade_date_available"]=pd.Series(spy.index,index=spy.index).shift(1)
 return f

def add_price_features(d):
 p=d.adj_close; r=p.pct_change()
 d["spy_mom20"]=p/p.shift(20)-1
 d["spy_vol20"]=r.rolling(20).std(ddof=1)*np.sqrt(252)
 d["spy_dist252_high"]=p/p.rolling(252).max()-1
 d["spy_sma50_gap"]=p/p.rolling(50).mean()-1
 a=p.to_numpy(float); n=len(d)
 dd20=np.full(n,np.nan); dd60=np.full(n,np.nan); ret20=np.full(n,np.nan); ret60=np.full(n,np.nan)
 for i in range(n-60):
  dd20[i]=np.min(a[i+1:i+21])/a[i]-1
  dd60[i]=np.min(a[i+1:i+61])/a[i]-1
  ret20[i]=a[i+20]/a[i]-1; ret60[i]=a[i+60]/a[i]-1
 d["fwd_min_dd20"]=dd20; d["fwd_min_dd60"]=dd60
 d["fwd_ret20"]=ret20; d["fwd_ret60"]=ret60
 d["event_dd5_20"]=(dd20<=-.05).astype(float); d["event_dd8_60"]=(dd60<=-.08).astype(float)
 d.loc[np.isnan(dd20),"event_dd5_20"]=np.nan; d.loc[np.isnan(dd60),"event_dd8_60"]=np.nan
 return d.replace([np.inf,-np.inf],np.nan)

def score(train,test,features,target,name):
 model=make_pipeline(StandardScaler(),LogisticRegression(C=1.0,max_iter=2000,solver="lbfgs"))
 model.fit(train[features],train[target].astype(int))
 prob=model.predict_proba(test[features])[:,1]; y=test[target].astype(int).to_numpy()
 cutoff=float(np.quantile(prob,.90)); alert=prob>=cutoff
 tp=int((alert&(y==1)).sum()); fp=int((alert&(y==0)).sum()); tn=int((~alert&(y==0)).sum()); events=int(y.sum())
 base=float(y.mean())
 metrics={"model":name,"target":target,"n":len(y),"events":events,"event_rate":base,
  "brier":float(brier_score_loss(y,prob)),"constant_rate_brier":float(brier_score_loss(y,np.full(len(y),base))),
  "auc":float(roc_auc_score(y,prob)) if len(np.unique(y))==2 else None,
  "top_decile_alerts":int(alert.sum()),
  "top_decile_event_rate_precision":float(tp/alert.sum()) if alert.any() else None,
  "top_decile_recall":float(tp/events) if events else None,
  "top_decile_false_positive_rate":float(fp/(fp+tn)) if fp+tn else None,
  "top_decile_threshold":cutoff}
 pred=pd.DataFrame({"date":test.index.strftime("%Y-%m-%d"),"target":target,"model":name,
  "probability":prob,"observed_event":y,"fwd_min_dd20":test.fwd_min_dd20.to_numpy(),
  "fwd_min_dd60":test.fwd_min_dd60.to_numpy(),"fwd_ret20":test.fwd_ret20.to_numpy(),"fwd_ret60":test.fwd_ret60.to_numpy()})
 return metrics,pred

def diagnostics(pred,test,target):
 rows=[]; month_last=~test.index.to_period("M").duplicated(keep="last")
 month_dates=set(test.index[month_last].strftime("%Y-%m-%d"))
 for sample,lo,hi in [("ALL_HOLDOUT","2019-01-02","2026-09-18"),("MONTH_END","2019-01-02","2026-09-18"),
  ("2019-2022","2019-01-02","2022-12-31"),("2023+","2023-01-01","2026-09-18")]:
  for name,g0 in pred[pred.target.eq(target)].groupby("model"):
   g=g0.copy()
   if sample=="MONTH_END": g=g[g.date.isin(month_dates)]
   else: g=g[(g.date>=lo)&(g.date<=hi)]
   if len(g)<20: continue
   y=g.observed_event.to_numpy(int); p=g.probability.to_numpy(float)
   rows.append({"sample":sample,"model":name,"target":target,"n":len(g),"events":int(y.sum()),
    "event_rate":float(y.mean()),"brier":float(brier_score_loss(y,p)),
    "auc":float(roc_auc_score(y,p)) if len(np.unique(y))==2 else None})
 return rows

def main():
 ap=argparse.ArgumentParser(); ap.add_argument("--spy",required=True); ap.add_argument("--vix",required=True); ap.add_argument("--out",required=True)
 a=ap.parse_args(); out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
 spy=load_spy(a.spy); vix=load_vix(a.vix); vrp=build_vrp(spy,vix)
 d=spy.join(vrp,how="left")
 d=add_price_features(d)
 needed=PRICE+VRP+["event_dd5_20","event_dd8_60","fwd_min_dd20","fwd_min_dd60","fwd_ret20","fwd_ret60"]
 d=d.dropna(subset=needed)
 train=d.loc[(d.index>=pd.Timestamp("2007-01-01"))&(d.index<TRAIN_END)].copy()
 test=d.loc[(d.index>=TEST_START)&(d.index<=TEST_END)].copy()
 if len(train)<2000 or len(test)<1000: raise ValueError(f"Insufficient matched sample train={len(train)} holdout={len(test)}")
 metrics=[]; preds=[]; diag=[]
 for target in ["event_dd5_20","event_dd8_60"]:
  for name,features in [("PRICE_ONLY_MATCHED",PRICE),("PRICE_PLUS_VIX_VRP",PRICE+VRP)]:
   m,p=score(train,test,features,target,name); metrics.append(m); preds.append(p)
  diag.extend(diagnostics(pd.concat(preds[-2:],ignore_index=True),test,target))
 pred=pd.concat(preds,ignore_index=True)
 calibration=[]
 for (target,name),g0 in pred.groupby(["target","model"]):
  g=g0.sort_values("probability").reset_index(drop=True).copy()
  g["decile"]=pd.qcut(g.index+1,10,labels=False,duplicates="drop")+1
  for dec,b in g.groupby("decile"):
   calibration.append({"target":target,"model":name,"probability_decile":int(dec),"n":len(b),
    "mean_predicted_probability":float(b.probability.mean()),"observed_event_rate":float(b.observed_event.mean())})
 pd.DataFrame(metrics).to_csv(out/"holdout_metrics.csv",index=False)
 pred.to_csv(out/"holdout_predictions.csv",index=False)
 pd.DataFrame(diag).to_csv(out/"diagnostic_metrics.csv",index=False)
 pd.DataFrame(calibration).to_csv(out/"calibration_deciles.csv",index=False)
 vix.rename("vix_close").to_frame().to_csv(out/"cboe_vix_xnys_source_snapshot.csv")
 vrp.to_csv(out/"vix_implied_minus_realized_variance_features.csv")
 d.reset_index(names="date").to_csv(out/"daily_aligned_features_and_labels.csv",index=False)
 manifest={"screen":"CBOE VIX-implied minus SPY trailing realized-variance incremental screen",
  "inputs":{"cboe_vix_xnys_csv_sha256":sha(a.vix),"spy_csv_sha256":sha(a.spy)},
  "feature_definition":"21-session annualized SPY realized variance = rolling sample variance of adjusted-close log returns * 252; VIX-implied annualized variance = (VIX close/100)^2; VRP proxy = implied variance - trailing realized variance; features are 5-session mean and 5-session absolute change, shifted one XNYS session.",
  "availability":"VIX close and matching realized variance are made available next XNYS session open.",
  "sample":{"matched_train_start":str(train.index.min().date()),"matched_train_end":str(train.index.max().date()),
   "matched_train_n":len(train),"holdout_start":str(test.index.min().date()),"holdout_end":str(test.index.max().date()),"holdout_n":len(test)},
  "method":"Identical matched sample for price-only and price-plus-VRP; StandardScaler fit on training only; L2 logistic regression C=1.0; fixed top-decile alert budget; no holdout tuning.",
  "targets":{"event_dd5_20":"minimum SPY adjusted close over next 20 sessions <= -5%",
   "event_dd8_60":"minimum SPY adjusted close over next 60 sessions <= -8%"},
  "limitations":["Predictive screen only; not a portfolio backtest.",
   "VIX is the CBOE 30-day implied volatility index; trailing realized variance is a historical proxy, not future realized variance.",
   "CBOE history includes 34 non-XNYS dates; only XNYS observations are used.",
   "CBOE history is a current snapshot; no separate historical revision archive is supplied.",
   "The attempted FRED VIXCLS cross-check timed out and is not used.",
   "Daily observations and forward labels overlap, so adjacent observations are dependent."],
  "outputs":{}}
 for p in out.iterdir():
  if p.is_file() and p.name!="run_manifest.json":
   manifest["outputs"][p.name]={"bytes":p.stat().st_size,"sha256":sha(p)}
 (out/"run_manifest.json").write_text(json.dumps(manifest,indent=2))
 print(pd.DataFrame(metrics).to_string(index=False))
 print(pd.DataFrame(diag).to_string(index=False))
 print(json.dumps(manifest,indent=2))
if __name__=="__main__": main()
