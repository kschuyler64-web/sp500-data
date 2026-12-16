#!/usr/bin/env python3
"""Chronological incremental screen for Treasury yield-curve inversion/re-steepening.

Uses current FRED DGS10, DGS3MO and DGS2 observations. To avoid close-time
look-ahead, each observation is conservatively usable on the second XNYS
session after its observation date. Current FRED history is not a full
point-in-time vintage reconstruction; this limitation is explicit in output.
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

START="1993-01-29"
TRAIN_END="2018-10-01"
TEST_START="2019-01-01"
PRICE=["spy_mom20","spy_vol20","spy_dist252_high","spy_sma50_gap"]
CURVE_SUFFIXES=["level","change20","change63","inverted","recent_inversion126","steepening_after_inversion20"]

def sha256(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda:f.read(8*1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def load_spy_csv(path):
    x=pd.read_csv(path)
    date_col="date" if "date" in x.columns else x.columns[0]
    value_col="adj_close" if "adj_close" in x.columns else "Adj Close"
    x=x[[date_col,value_col]].copy()
    x.columns=["date","adj_close"]
    x["date"]=pd.to_datetime(x.date,errors="coerce")
    x["adj_close"]=pd.to_numeric(x.adj_close,errors="coerce")
    x=x.dropna().sort_values("date").drop_duplicates("date",keep="last")
    if x.date.min()>pd.Timestamp("1993-02-01") or x.date.max()<pd.Timestamp("2026-09-18") or len(x)<8000:
        raise ValueError(f"Unexpected extended SPY history: rows={len(x)}, first={x.date.min()}, last={x.date.max()}")
    if (x.adj_close<=0).any():
        raise ValueError("SPY adjusted close contains nonpositive values")
    return x.set_index("date")


def read_fred(path,series):
    x=pd.read_csv(path)
    date_col="observation_date" if "observation_date" in x.columns else x.columns[0]
    value_col=series if series in x.columns else x.columns[1]
    x=x[[date_col,value_col]].copy()
    x.columns=["date",series]
    x["date"]=pd.to_datetime(x.date,errors="coerce")
    x[series]=pd.to_numeric(x[series],errors="coerce")
    x=x.dropna().sort_values("date").drop_duplicates("date",keep="last")
    if len(x)<7000 or x.date.min()>pd.Timestamp("1986-01-02"):
        raise ValueError(f"{series} unexpectedly short: rows={len(x)}, first={x.date.min()}")
    return x.set_index("date")[series]

def build_spreads(dgs10_path,dgs3mo_path,dgs2_path):
    a=read_fred(dgs10_path,"DGS10")
    b=read_fred(dgs3mo_path,"DGS3MO")
    c=read_fred(dgs2_path,"DGS2")
    z=pd.concat([a.rename("dgs10"),b.rename("dgs3mo"),c.rename("dgs2")],axis=1).dropna()
    z["spread_10y3m"]=z.dgs10-z.dgs3mo
    z["spread_10y2y"]=z.dgs10-z.dgs2
    if z.index.min()>pd.Timestamp("2006-01-01"):
        raise ValueError(f"Unexpectedly late common yield history: {z.index.min()}")
    return z

def align_next_session(spy_dates,series):
    # FRED/H.15 observations may update after the equity close. Use the
    # second XNYS session strictly after the observation date, matching the
    # conservative availability convention used in the prior credit screen.
    idx=spy_dates.searchsorted(series.index.values,side="right")
    avail=idx+1
    valid=avail<len(spy_dates)
    out=pd.DataFrame({"available_date":spy_dates.take(avail[valid]),
                      "value":series.to_numpy()[valid]})
    out=out.drop_duplicates("available_date",keep="last").set_index("available_date")
    return out.value.reindex(spy_dates).ffill().astype(float)

def add_curve_features(d,spread,prefix):
    change20=spread-spread.shift(20)
    change63=spread-spread.shift(63)
    recent_inv=spread.rolling(126,min_periods=126).min()<0
    d[f"{prefix}_level"]=spread
    d[f"{prefix}_change20"]=change20
    d[f"{prefix}_change63"]=change63
    d[f"{prefix}_inverted"]=(spread<0).astype(float)
    d[f"{prefix}_recent_inversion126"]=recent_inv.astype(float)
    d[f"{prefix}_steepening_after_inversion20"]=(recent_inv & (change20>0)).astype(float)
    return d

def add_labels(d):
    p=d.adj_close.to_numpy(); n=len(d)
    dd20=np.full(n,np.nan); dd60=np.full(n,np.nan)
    ret20=np.full(n,np.nan); ret60=np.full(n,np.nan)
    for i in range(n-60):
        dd20[i]=np.min(p[i+1:i+21])/p[i]-1
        dd60[i]=np.min(p[i+1:i+61])/p[i]-1
        ret20[i]=p[i+20]/p[i]-1
        ret60[i]=p[i+60]/p[i]-1
    d["fwd_min_dd20"]=dd20; d["fwd_min_dd60"]=dd60
    d["fwd_ret20"]=ret20; d["fwd_ret60"]=ret60
    d["event_dd5_20"]=(d.fwd_min_dd20<=-.05).astype(float)
    d["event_dd8_60"]=(d.fwd_min_dd60<=-.08).astype(float)
    d.loc[d.fwd_min_dd20.isna(),"event_dd5_20"]=np.nan
    d.loc[d.fwd_min_dd60.isna(),"event_dd8_60"]=np.nan
    return d

def score_model(train,test,features,target,name):
    model=make_pipeline(StandardScaler(),LogisticRegression(C=1.0,max_iter=1500,solver="lbfgs"))
    model.fit(train[features],train[target].astype(int))
    prob=model.predict_proba(test[features])[:,1]
    y=test[target].astype(int).to_numpy()
    base=float(y.mean()); br=float(brier_score_loss(y,prob))
    auc=float(roc_auc_score(y,prob)) if len(np.unique(y))==2 else float("nan")
    cutoff=float(np.quantile(prob,.90)); alert=prob>=cutoff
    top=test.loc[alert]
    summary={"model":name,"target":target,"n":int(len(test)),"events":int(y.sum()),
      "event_rate":base,"brier":br,"constant_rate_brier":float(brier_score_loss(y,np.full(len(y),base))),
      "brier_skill_vs_constant":1-br/float(brier_score_loss(y,np.full(len(y),base))),
      "auc":auc,"top_decile_alerts":int(alert.sum()),
      "top_decile_event_rate":float(y[alert].mean()) if alert.any() else None,
      "top_decile_recall":float(y[alert].sum()/y.sum()) if y.sum() else None,
      "top_decile_mean_fwd_ret20":float(top.fwd_ret20.mean()),
      "top_decile_mean_fwd_ret60":float(top.fwd_ret60.mean()),
      "top_decile_mean_min_dd20":float(top.fwd_min_dd20.mean()),
      "top_decile_mean_min_dd60":float(top.fwd_min_dd60.mean())}
    clf=model.named_steps["logisticregression"]
    co={"model":name,"target":target,"intercept":float(clf.intercept_[0])}
    co.update({f:float(v) for f,v in zip(features,clf.coef_[0])})
    pred=pd.DataFrame({"date":test.index.strftime("%Y-%m-%d"),"target":target,
      "model":name,"probability":prob,"observed_event":y,
      "fwd_ret20":test.fwd_ret20.to_numpy(),"fwd_ret60":test.fwd_ret60.to_numpy(),
      "fwd_min_dd20":test.fwd_min_dd20.to_numpy(),"fwd_min_dd60":test.fwd_min_dd60.to_numpy()})
    # Diagnostics use the same fitted model; no refitting on month-end or subperiod data.
    periods=test.index.to_period("M")
    month_mask=np.r_[periods[:-1]!=periods[1:], True]
    sub=[]
    for label,mask in [("month_end",month_mask),
       ("2019_2022",(test.index>=pd.Timestamp("2019-01-01"))&(test.index<pd.Timestamp("2023-01-01"))),
       ("2023_plus",test.index>=pd.Timestamp("2023-01-01"))]:
        ix=np.asarray(mask)
        if ix.sum()<20: continue
        yy=y[ix]; pp=prob[ix]
        sub.append({"model":name,"target":target,"period":label,"n":int(ix.sum()),
          "events":int(yy.sum()),"brier":float(brier_score_loss(yy,pp)),
          "auc":float(roc_auc_score(yy,pp)) if len(np.unique(yy))==2 else None})
    return summary,co,pred,sub

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--spy-csv",required=True)
    ap.add_argument("--dgs10",required=True)
    ap.add_argument("--dgs3mo",required=True)
    ap.add_argument("--dgs2",required=True)
    ap.add_argument("--out",required=True)
    a=ap.parse_args()
    out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
    spy=load_spy_csv(a.spy_csv); source="Yahoo Finance SPY Adj Close via yfinance"; spy=spy.loc[spy.index>=pd.Timestamp(START)]
    raw=build_spreads(a.dgs10,a.dgs3mo,a.dgs2)
    aligned={}
    for c in ["spread_10y3m","spread_10y2y"]:
        aligned[c]=align_next_session(spy.index,raw[c])
    d=spy.copy()
    p=d.adj_close
    d["spy_mom20"]=p/p.shift(20)-1
    d["spy_vol20"]=p.pct_change().rolling(20).std()*np.sqrt(252)
    d["spy_dist252_high"]=p/p.rolling(252).max()-1
    d["spy_sma50_gap"]=p/p.rolling(50).mean()-1
    add_curve_features(d,aligned["spread_10y3m"],"yc10y3m")
    add_curve_features(d,aligned["spread_10y2y"],"yc10y2y")
    d=add_labels(d)
    f3=["yc10y3m_"+x for x in CURVE_SUFFIXES]
    f2=["yc10y2y_"+x for x in CURVE_SUFFIXES]
    needed=PRICE+f3+f2+["event_dd5_20","event_dd8_60","fwd_ret20","fwd_ret60","fwd_min_dd20","fwd_min_dd60"]
    d=d.replace([np.inf,-np.inf],np.nan).dropna(subset=needed)
    train=d.loc[(d.index>=pd.Timestamp("1994-01-01"))&(d.index<pd.Timestamp(TRAIN_END))].copy()
    test=d.loc[d.index>=pd.Timestamp(TEST_START)].copy()
    if len(train)<1500 or len(test)<1000:
        raise ValueError(f"Insufficient sample train={len(train)} test={len(test)}")
    summaries=[]; coeff=[]; preds=[]; diagnostics=[]
    for target in ["event_dd5_20","event_dd8_60"]:
      for name,features in [
        ("PRICE_ONLY",PRICE),
        ("10Y3M_ONLY",f3),
        ("PRICE_PLUS_10Y3M",PRICE+f3),
        ("10Y2Y_ONLY",f2),
        ("PRICE_PLUS_10Y2Y",PRICE+f2)]:
        s,c,pred,diag=score_model(train,test,features,target,name)
        summaries.append(s); coeff.append(c); preds.append(pred); diagnostics.extend(diag)
    pd.DataFrame(summaries).to_csv(out/"holdout_metrics.csv",index=False)
    pd.DataFrame(coeff).to_csv(out/"standardized_coefficients.csv",index=False)
    pd.concat(preds,ignore_index=True).to_csv(out/"holdout_predictions.csv",index=False)
    pd.DataFrame(diagnostics).to_csv(out/"diagnostics_monthend_subperiod.csv",index=False)
    aligned_out=pd.DataFrame({"date":d.index.strftime("%Y-%m-%d"),
      "spread_10y3m_asof":d.yc10y3m_level,"spread_10y2y_asof":d.yc10y2y_level,
      "10y3m_inverted":d.yc10y3m_inverted,"10y3m_recent_inversion126":d.yc10y3m_recent_inversion126,
      "10y3m_steepening_after_inversion20":d.yc10y3m_steepening_after_inversion20,
      "10y2y_inverted":d.yc10y2y_inverted,"10y2y_recent_inversion126":d.yc10y2y_recent_inversion126,
      "10y2y_steepening_after_inversion20":d.yc10y2y_steepening_after_inversion20})
    aligned_out.to_csv(out/"aligned_curve_features.csv",index=False)
    manifest={"screen":"Treasury yield-curve inversion and re-steepening incremental-value screen",
      "sample":{"spy_start":str(spy.index.min().date()),"spy_end":str(spy.index.max().date()),
        "feature_start":str(d.index.min().date()),"feature_end":str(d.index.max().date()),
        "train_start":str(train.index.min().date()),"train_end":str(train.index.max().date()),
        "test_start":str(test.index.min().date()),"test_end":str(test.index.max().date()),
        "train_observations":len(train),"test_observations":len(test)},
      "price_source":source,
      "yield_sources":{"10y":"FRED DGS10","3m":"FRED DGS3MO","2y":"FRED DGS2"},
      "spread_definitions":{"10y3m":"DGS10 minus DGS3MO, percentage points",
        "10y2y":"DGS10 minus DGS2, percentage points"},
      "availability":"Each daily yield observation is conservatively aligned to the second XNYS session strictly after its observation date, consistent with the existing BAA10Y screen's FRED/H.15 after-close convention. This is deliberately later than Treasury's approximately 3:30 p.m. ET input quotations.",
      "features":{"each_curve":CURVE_SUFFIXES,
        "recent_inversion126":"spread was below zero at least once during the prior 126 available observations",
        "steepening_after_inversion20":"recent_inversion126 AND 20-observation spread change > 0"},
      "targets":{"event_dd5_20":"minimum adjusted SPY close over next 20 sessions <= -5% from signal close",
        "event_dd8_60":"minimum adjusted SPY close over next 60 sessions <= -8% from signal close"},
      "method":"Train from the first valid SPY feature date (1994+) through 2018-09-28; chronological holdout from 2019-01-02. StandardScaler fitted on training only; L2 logistic regression C=1.0. Fixed top-decile alert budget. Month-end and subperiod diagnostics use the same fitted model.",
      "limitations":["Yahoo adjusted-close history is a retrospectively adjusted series and may be revised; it is used consistently for the full train/holdout screen, not as a point-in-time raw-price feed.",
        "FRED current-history downloads are not full point-in-time ALFRED vintage reconstructions. Treasury daily yields are generally not revised, but occasional recording errors can be corrected; this residual vintage risk remains.",
        "T10Y3M and T10Y2Y are related curve definitions, not independent hypotheses. The 10Y-3M model is primary; 10Y-2Y is a confirmatory replication.",
        "Overlapping forward labels make adjacent daily observations dependent; metrics are screening diagnostics, not formal independent-trial inference.",
        "This is a predictive screen, not a portfolio simulation. Candidates A and B remain unchanged."],
      "inputs":{"spy_extended_history_sha256":sha256(a.spy_csv),"dgs10_sha256":sha256(a.dgs10),
        "dgs3mo_sha256":sha256(a.dgs3mo),"dgs2_sha256":sha256(a.dgs2)},
      "outputs":{}}
    for path in out.iterdir():
        if path.is_file() and path.name!="run_manifest.json":
            manifest["outputs"][path.name]={"bytes":path.stat().st_size,"sha256":sha256(path)}
    (out/"run_manifest.json").write_text(json.dumps(manifest,indent=2))
    print(pd.DataFrame(summaries).to_string(index=False))
    print(json.dumps(manifest,indent=2))

if __name__=="__main__":
    main()
