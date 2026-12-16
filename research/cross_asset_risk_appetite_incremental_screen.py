#!/usr/bin/env python3
"""Chronological cross-asset risk-appetite leadership incremental-value screen."""
from __future__ import annotations
import argparse, hashlib, json, platform
from pathlib import Path
import numpy as np
import pandas as pd
import yfinance as yf
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, brier_score_loss

TICKERS=["SPY","IWM","RSP","XLI","XLP"]
START="2006-01-01"
END="2026-12-17"  # exclusive; retrieval timestamp and actual last bar are recorded
TRAIN_END="2018-10-01"
TEST_START="2019-01-01"
PRICE_FEATURES=["spy_mom20","spy_vol20","spy_dist252_high","spy_sma50_gap"]
CROSS_FEATURES=["risk_appetite_63d"]

def sha256(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda:f.read(8*1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def download_panel():
    series={}; coverage={}
    for ticker in TICKERS:
        d=yf.download(ticker,start=START,end=END,auto_adjust=True,actions=False,
                      progress=False,threads=False)
        if d is None or d.empty:
            raise RuntimeError(f"No Yahoo Finance data returned for {ticker}")
        close=d["Close"]
        if isinstance(close,pd.DataFrame):
            if ticker in close.columns: close=close[ticker]
            else: close=close.iloc[:,0]
        s=pd.to_numeric(close,errors="coerce").dropna()
        s.index=pd.to_datetime(s.index).tz_localize(None).normalize()
        s=s[~s.index.duplicated(keep="last")].sort_index()
        if len(s)<4000: raise RuntimeError(f"Insufficient history for {ticker}: {len(s)}")
        if not np.isfinite(s.to_numpy()).all() or (s<=0).any():
            raise RuntimeError(f"Invalid adjusted closes for {ticker}")
        series[ticker]=s.rename(ticker)
        coverage[ticker]={"rows":int(len(s)),"first":str(s.index.min().date()),
                          "last":str(s.index.max().date())}
    panel=pd.concat(series.values(),axis=1,join="inner").sort_index()
    # Retain later prices to complete forward labels for holdout signal dates through 2026-09-18.
    panel=panel.loc[panel.index>=pd.Timestamp("2007-01-01")]
    if panel.isna().any().any() or panel.index.duplicated().any():
        raise RuntimeError("Common panel contains missing or duplicate observations")
    if len(panel)<4500: raise RuntimeError(f"Unexpectedly short common panel: {len(panel)}")
    return panel,coverage

def make_panel(panel):
    d=pd.DataFrame(index=panel.index)
    p=panel["SPY"]
    d["spy_mom20"]=p/p.shift(20)-1
    d["spy_vol20"]=p.pct_change().rolling(20).std()*np.sqrt(252)
    d["spy_dist252_high"]=p/p.rolling(252).max()-1
    d["spy_sma50_gap"]=p/p.rolling(50).mean()-1
    ratios={
      "iwm_spy":panel["IWM"]/panel["SPY"],
      "rsp_spy":panel["RSP"]/panel["SPY"],
      "xli_xlp":panel["XLI"]/panel["XLP"]}
    rel=[]
    for name,r in ratios.items():
        d[name+"_rel63"]=r/r.shift(63)-1
        rel.append(d[name+"_rel63"])
    d["risk_appetite_63d"]=pd.concat(rel,axis=1).mean(axis=1)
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
    prob=model.predict_proba(test[features])[:,1]
    y=test[target].astype(int).to_numpy()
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
    pred=pd.DataFrame({"date":test.index.strftime("%Y-%m-%d"),"target":target,
      "model":name,"probability":prob,"observed_event":y,
      "fwd_ret20":test.fwd_ret20.to_numpy(),"fwd_ret60":test.fwd_ret60.to_numpy(),
      "fwd_min_dd20":test.fwd_min_dd20.to_numpy(),"fwd_min_dd60":test.fwd_min_dd60.to_numpy()})
    return summary,coef,pred,model

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",required=True)
    a=ap.parse_args(); out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
    panel,coverage=download_panel()
    raw=out/"yahoo_adjusted_close_panel.csv"
    panel.to_csv(raw,index_label="date",float_format="%.10f")
    d=make_panel(panel).replace([np.inf,-np.inf],np.nan)
    required=PRICE_FEATURES+CROSS_FEATURES+["event_dd5_20","event_dd8_60",
      "fwd_ret20","fwd_ret60","fwd_min_dd20","fwd_min_dd60"]
    d=d.dropna(subset=required)
    train=d.loc[(d.index>=pd.Timestamp("2007-01-01")) &
                (d.index<pd.Timestamp(TRAIN_END))].copy()
    test=d.loc[(d.index>=pd.Timestamp(TEST_START)) &
               (d.index<=pd.Timestamp("2026-09-18"))].copy()
    if len(train)<1500 or len(test)<1000:
        raise RuntimeError(f"Insufficient train/holdout sample: {len(train)}/{len(test)}")
    summaries=[]; coefs=[]; preds=[]; fitted={}
    for target in ["event_dd5_20","event_dd8_60"]:
        for name,features in [("PRICE_ONLY",PRICE_FEATURES),
          ("CROSS_ASSET_ONLY",CROSS_FEATURES),
          ("PRICE_PLUS_CROSS_ASSET",PRICE_FEATURES+CROSS_FEATURES)]:
            s,c,p,m=evaluate(train,test,features,target,name)
            summaries.append(s); coefs.append(c); preds.append(p); fitted[(target,name)]=m
    metrics=pd.DataFrame(summaries); metrics.to_csv(out/"holdout_metrics.csv",index=False)
    pd.DataFrame(coefs).to_csv(out/"standardized_coefficients.csv",index=False)
    pd.concat(preds,ignore_index=True).to_csv(out/"holdout_predictions.csv",index=False)
    # Month-end-only diagnostic uses probabilities from the already-fitted daily models.
    month_mask=~test.index.to_period("M").duplicated(keep="last")
    month_rows=[]
    for target in ["event_dd5_20","event_dd8_60"]:
      t=test.loc[month_mask]
      for name,features in [("PRICE_ONLY",PRICE_FEATURES),
        ("CROSS_ASSET_ONLY",CROSS_FEATURES),
        ("PRICE_PLUS_CROSS_ASSET",PRICE_FEATURES+CROSS_FEATURES)]:
        m=fitted[(target,name)]
        prob=m.predict_proba(t[features])[:,1]
        y=t[target].astype(int).to_numpy()
        if len(y)<30 or len(np.unique(y))<2: continue
        rate=float(y.mean()); b=float(brier_score_loss(y,prob))
        auc=float(roc_auc_score(y,prob))
        cut=float(np.quantile(prob,.90)); alert=prob>=cut
        month_rows.append({"model":name,"target":target,"n":len(y),"events":int(y.sum()),
          "event_rate":rate,"brier":b,"constant_rate_brier":float(brier_score_loss(y,np.full(len(y),rate))),
          "auc":auc,"top_decile_event_rate":float(y[alert].mean()) if alert.any() else None,
          "top_decile_recall":float(y[alert].sum()/y.sum()) if y.sum() else None})
    pd.DataFrame(month_rows).to_csv(out/"month_end_diagnostic.csv",index=False)
    manifest={"screen":"Cross-asset risk-appetite leadership incremental-value screen",
      "retrieved_utc":pd.Timestamp.now(tz="UTC").isoformat(),"tickers":TICKERS,
      "ticker_coverage":coverage,"common_panel":{"rows":len(panel),
        "first":str(panel.index.min().date()),"last":str(panel.index.max().date()),
        "raw_panel_sha256":sha256(raw)},
      "yfinance_version":yf.__version__,"python_version":platform.python_version(),
      "features":{"price":PRICE_FEATURES,"cross_asset":CROSS_FEATURES,
        "composite":"equal-weight mean of IWM/SPY, RSP/SPY and XLI/XLP 63-session relative momentum"},
      "targets":{"event_dd5_20":"Minimum adjusted SPY close over next 20 sessions <= -5% from signal close",
        "event_dd8_60":"Minimum adjusted SPY close over next 60 sessions <= -8% from signal close"},
      "period":{"train_start":str(train.index.min().date()),"train_end":str(train.index.max().date()),
        "train_n":len(train),"holdout_start":str(test.index.min().date()),
        "holdout_end":str(test.index.max().date()),"holdout_n":len(test)},
      "method":"Train 2007 through 2018-09-30; complete-label purge; 2019+ holdout. StandardScaler fit on training only; L2 logistic regression C=1.0. Fixed top-decile alert budget. Month-end diagnostic uses same daily-fitted models.",
      "limitations":["Yahoo adjusted-close data can be revised and is not an issuer-ledger cashflow simulation.",
        "This is a predictive screen, not an allocation backtest.",
        "The cross-asset feature is a new, predeclared composite; no window/weight/threshold search is performed.",
        "Candidates A and B remain frozen."]}
    manifest["outputs"]={p.name:{"bytes":p.stat().st_size,"sha256":sha256(p)}
      for p in out.iterdir() if p.is_file() and p.name!="run_manifest.json"}
    (out/"run_manifest.json").write_text(json.dumps(manifest,indent=2))
    print(metrics.to_string(index=False))
    print(pd.DataFrame(month_rows).to_string(index=False))
    print(json.dumps(manifest,indent=2))

if __name__=="__main__": main()
