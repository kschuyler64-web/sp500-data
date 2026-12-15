#!/usr/bin/env python3
"""Chronological incremental-value screen for Baa-10Y credit spread.

Raw Moody's-derived BAA10Y is fetched at run time and is not included in the
artifact. Values stamped at a market close are usable only from next XNYS session.
"""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
import duckdb
import numpy as np
import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, brier_score_loss

START="2007-01-01"
TRAIN_END="2018-10-01"   # purge 60 sessions before 2019 holdout
TEST_START="2019-01-01"
FEATURES_PRICE=["spy_mom20","spy_vol20","spy_dist252_high","spy_sma50_gap"]
FEATURES_CREDIT=["baa_pct_5y","baa_change20","baa_change63"]

def sha256(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda:f.read(8*1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def load_spy(parquet):
    con=duckdb.connect()
    p=Path(parquet).resolve().as_posix().replace("'","''")
    source=con.execute(f"""
      SELECT source FROM read_parquet('{p}') WHERE UPPER(ticker)='SPY'
      GROUP BY source ORDER BY COUNT(*) DESC, source ASC LIMIT 1
    """).fetchone()[0]
    d=con.execute(f"""
      SELECT CAST(date AS DATE) AS date, CAST(adj_close AS DOUBLE) AS adj_close
      FROM read_parquet('{p}') WHERE UPPER(ticker)='SPY' AND source={source!r}
      ORDER BY date
    """).df()
    con.close()
    d["date"]=pd.to_datetime(d.date)
    if d.date.duplicated().any() or d.adj_close.isna().any() or (d.adj_close<=0).any():
        raise ValueError("SPY source has duplicate dates or invalid adjusted closes")
    if len(d)<4000: raise ValueError(f"Unexpectedly short SPY history: {len(d)}")
    return d.set_index("date"),str(source)

def align_credit_next_session(spy_dates,baa_csv):
    b=pd.read_csv(baa_csv)
    date_col="observation_date" if "observation_date" in b.columns else b.columns[0]
    value_col="BAA10Y" if "BAA10Y" in b.columns else b.columns[1]
    b=b[[date_col,value_col]].copy(); b.columns=["observation_date","value"]
    b["observation_date"]=pd.to_datetime(b.observation_date,errors="coerce")
    b["value"]=pd.to_numeric(b.value,errors="coerce")
    b=b.dropna().sort_values("observation_date").drop_duplicates("observation_date",keep="last")
    if b.observation_date.min()>pd.Timestamp("1986-01-02") or b.observation_date.max()<spy_dates.max()-pd.Timedelta(days=5):
        raise ValueError("BAA10Y input has an unexpected date range")
    # FRED's page reports a next-business-day update around 4:02 p.m. CT
    # (e.g., Friday observations were updated Monday at 4:02 p.m.).
    # Therefore an observation dated T is first usable only at the XNYS
    # session AFTER the first XNYS session following T. This deliberately
    # adds a full extra session and prevents same-day/after-close leakage.
    first_session_after_obs=spy_dates.searchsorted(b.observation_date.values,side="right")
    available_idx=first_session_after_obs+1
    valid=available_idx<len(spy_dates)
    available=pd.DataFrame({"available_date":spy_dates.take(available_idx[valid]),
                            "value":b.value.to_numpy()[valid]})
    if available.available_date.duplicated().any():
        available=available.drop_duplicates("available_date",keep="last")
    return available.set_index("available_date").value.reindex(spy_dates).ffill().astype(float)

def add_features(spy,baa_asof):
    d=spy.copy(); p=d.adj_close
    d["spy_mom20"]=p/p.shift(20)-1
    d["spy_vol20"]=p.pct_change().rolling(20).std()*np.sqrt(252)
    d["spy_dist252_high"]=p/p.rolling(252).max()-1
    d["spy_sma50_gap"]=p/p.rolling(50).mean()-1
    d["baa_asof"]=baa_asof
    d["baa_change20"]=baa_asof-baa_asof.shift(20)
    d["baa_change63"]=baa_asof-baa_asof.shift(63)
    d["baa_pct_5y"]=baa_asof.rolling(1260,min_periods=252).apply(
      lambda x:float(np.mean(x<=x[-1])),raw=True)
    arr=p.to_numpy(); n=len(d)
    dd20=np.full(n,np.nan); dd60=np.full(n,np.nan)
    ret20=np.full(n,np.nan); ret60=np.full(n,np.nan)
    for i in range(n-60):
      dd20[i]=np.min(arr[i+1:i+21])/arr[i]-1
      dd60[i]=np.min(arr[i+1:i+61])/arr[i]-1
      ret20[i]=arr[i+20]/arr[i]-1
      ret60[i]=arr[i+60]/arr[i]-1
    d["fwd_min_dd20"]=dd20; d["fwd_min_dd60"]=dd60
    d["fwd_ret20"]=ret20; d["fwd_ret60"]=ret60
    d["event_dd5_20"]=(d.fwd_min_dd20<=-.05).astype(float)
    d["event_dd8_60"]=(d.fwd_min_dd60<=-.08).astype(float)
    d.loc[d.fwd_min_dd20.isna(),"event_dd5_20"]=np.nan
    d.loc[d.fwd_min_dd60.isna(),"event_dd8_60"]=np.nan
    return d

def evaluate(train,test,features,target,name):
    model=make_pipeline(StandardScaler(),LogisticRegression(C=1.0,max_iter=1000,solver="lbfgs"))
    model.fit(train[features],train[target].astype(int))
    prob=model.predict_proba(test[features])[:,1]; y=test[target].astype(int).to_numpy()
    rate=float(y.mean()); brier=float(brier_score_loss(y,prob))
    cb=float(brier_score_loss(y,np.full(len(y),rate)))
    auc=float(roc_auc_score(y,prob)) if len(np.unique(y))==2 else float("nan")
    cutoff=float(np.quantile(prob,.90)); alert=prob>=cutoff; top=test.loc[alert]
    summary={"model":name,"target":target,"n":int(len(test)),"events":int(y.sum()),
      "event_rate":rate,"brier":brier,"constant_rate_brier":cb,
      "brier_skill_vs_constant":1-brier/cb if cb else None,"auc":auc,
      "top_decile_alerts":int(alert.sum()),
      "top_decile_event_rate":float(y[alert].mean()) if alert.any() else None,
      "top_decile_recall":float(y[alert].sum()/y.sum()) if y.sum() else None,
      "top_decile_mean_fwd_ret20":float(top.fwd_ret20.mean()),
      "top_decile_mean_fwd_ret60":float(top.fwd_ret60.mean()),
      "top_decile_mean_min_dd20":float(top.fwd_min_dd20.mean()),
      "top_decile_mean_min_dd60":float(top.fwd_min_dd60.mean())}
    clf=model.named_steps["logisticregression"]
    coef={"model":name,"target":target,"intercept":float(clf.intercept_[0])}
    coef.update({f:float(v) for f,v in zip(features,clf.coef_[0])})
    predictions=pd.DataFrame({"date":test.index.strftime("%Y-%m-%d"),"target":target,
      "model":name,"probability":prob,"observed_event":y,
      "fwd_ret20":test.fwd_ret20.to_numpy(),"fwd_ret60":test.fwd_ret60.to_numpy(),
      "fwd_min_dd20":test.fwd_min_dd20.to_numpy(),"fwd_min_dd60":test.fwd_min_dd60.to_numpy()})
    return summary,coef,predictions

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--parquet",required=True); ap.add_argument("--baa-csv",required=True)
    ap.add_argument("--out",required=True); a=ap.parse_args()
    out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
    spy,source=load_spy(a.parquet); spy=spy.loc[spy.index>=pd.Timestamp(START)]
    baa=align_credit_next_session(spy.index,a.baa_csv)
    d=add_features(spy,baa)
    needed=FEATURES_PRICE+FEATURES_CREDIT+["event_dd5_20","event_dd8_60","fwd_ret20","fwd_ret60","fwd_min_dd20","fwd_min_dd60"]
    d=d.replace([np.inf,-np.inf],np.nan).dropna(subset=needed)
    train=d.loc[(d.index>=pd.Timestamp("2007-01-01"))&(d.index<pd.Timestamp(TRAIN_END))].copy()
    test=d.loc[d.index>=pd.Timestamp(TEST_START)].copy()
    if len(train)<1500 or len(test)<1000: raise ValueError(f"Insufficient sample train={len(train)} test={len(test)}")
    summaries=[]; coefficients=[]; predictions=[]
    for target in ["event_dd5_20","event_dd8_60"]:
      for name,features in [("PRICE_ONLY",FEATURES_PRICE),("CREDIT_ONLY",FEATURES_CREDIT),
                            ("PRICE_PLUS_CREDIT",FEATURES_PRICE+FEATURES_CREDIT)]:
        s,c,p=evaluate(train,test,features,target,name)
        summaries.append(s); coefficients.append(c); predictions.append(p)
    summary=pd.DataFrame(summaries); summary.to_csv(out/"holdout_metrics.csv",index=False)
    pd.DataFrame(coefficients).to_csv(out/"model_coefficients_standardized.csv",index=False)
    pd.concat(predictions,ignore_index=True).to_csv(out/"holdout_predictions.csv",index=False)
    latest=d.iloc[-1]
    manifest={"screen":"Baa-10Y credit spread incremental-value screen",
      "period":{"spy_start":str(spy.index.min().date()),"spy_end":str(spy.index.max().date()),
        "feature_start":str(d.index.min().date()),"feature_end":str(d.index.max().date()),
        "train_start":str(train.index.min().date()),"train_end":str(train.index.max().date()),
        "test_start":str(test.index.min().date()),"test_end":str(test.index.max().date()),
        "train_observations":len(train),"test_observations":len(test)},
      "price_source":source,
      "credit_source":"FRED BAA10Y: Moody's seasoned Baa corporate yield less 10-year Treasury constant maturity",
      "credit_availability":"FRED observations are published next business day around 4:02 p.m. CT; first usable on the following XNYS session (conservative two-session lag from observation date)",
      "features":{"price":FEATURES_PRICE,"credit":FEATURES_CREDIT,
        "credit_percentile":"Trailing 1260 observations; minimum 252 observations",
        "credit_changes":"20- and 63-observation changes in percentage points"},
      "targets":{"event_dd5_20":"Minimum adjusted SPY close over next 20 sessions <= -5% from signal close",
        "event_dd8_60":"Minimum adjusted SPY close over next 60 sessions <= -8% from signal close"},
      "method":"Train 2007 through 2018-09-30; purge to 2019-01-01 holdout. StandardScaler fitted on training only; L2 logistic regression C=1.0. Top decile of holdout predictions is a fixed alert budget, not a tuned threshold.",
      "latest_aligned_features":{"date":str(d.index[-1].date()),"baa_percentile_5y":float(latest.baa_pct_5y),
        "baa_change20_pp":float(latest.baa_change20),"baa_change63_pp":float(latest.baa_change63)},
      "inputs":{"prices_sha256":sha256(a.parquet),"baa10y_sha256":sha256(a.baa_csv)},
      "limitations":["BAA10Y is a Moody's Baa-minus-10Y Treasury yield spread, not ICE BofA high-yield OAS; it is a broad credit-stress proxy and includes Treasury-yield movement.",
        "Current FRED history is not a full point-in-time ALFRED vintage reconstruction; later revisions may affect historical observations.",
        "Raw BAA10Y data is not included in the artifact because the underlying Moody's information is subject to source licensing restrictions.",
        "This is a predictive screen, not a portfolio simulation; Candidate A and B are unchanged."]}
    manifest["outputs"]={p.name:{"bytes":p.stat().st_size,"sha256":sha256(p)} for p in out.iterdir() if p.is_file() and p.name!="run_manifest.json"}
    (out/"run_manifest.json").write_text(json.dumps(manifest,indent=2))
    print(summary.to_string(index=False)); print(json.dumps(manifest,indent=2))

if __name__=="__main__": main()
