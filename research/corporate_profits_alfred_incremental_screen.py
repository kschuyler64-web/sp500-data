#!/usr/bin/env python3
"""Point-in-time BEA corporate-profits proxy incremental-value screen."""
from __future__ import annotations
import argparse, hashlib, io, json, time
from pathlib import Path
import duckdb
import numpy as np
import pandas as pd
import requests
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import brier_score_loss, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

START="2007-01-01"; END="2026-12-14"
TRAIN_END="2018-09-30"; TEST_START="2019-01-01"
PRICE=["spy_mom20","spy_vol20","spy_dist252_high","spy_sma50_gap"]
PROFIT=["cpat_yoy_growth","cpat_yoy_accel_2q"]
URL="https://fred.stlouisfed.org/graph/fredgraph.csv"  # Public keyless vintage-aware graph CSV; same vintage_date semantics, different host

def sha(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for b in iter(lambda:f.read(8*1024*1024),b""): h.update(b)
    return h.hexdigest()

def load_spy(path):
    con=duckdb.connect(); p=str(Path(path).resolve()).replace("'","''")
    src=con.execute(f"SELECT source FROM read_parquet('{p}') WHERE upper(ticker)='SPY' GROUP BY source ORDER BY count(*) DESC,source LIMIT 1").fetchone()[0]
    d=con.execute(f"SELECT CAST(date AS DATE) date,CAST(adj_close AS DOUBLE) adj_close FROM read_parquet('{p}') WHERE upper(ticker)='SPY' AND source={src!r} ORDER BY date").df()
    con.close(); d.date=pd.to_datetime(d.date); d=d.set_index("date").sort_index().loc[START:END]
    if d.index.duplicated().any() or d.adj_close.isna().any() or (d.adj_close<=0).any(): raise ValueError("Invalid SPY adjusted-close input")
    return d,str(src)

def vintage_features(spy_index,workers):
    """Retrieve point-in-time snapshots in small, retried, strictly validated batches.

    The public ALFRED graph endpoint can be slow or intermittently unresponsive.
    Small batches reduce response size; retries handle transient transport failures.
    Every returned vintage column is validated exactly before any values are used.
    """
    idx=pd.DatetimeIndex(spy_index)
    groups=pd.Series(idx,index=idx).groupby(idx.to_period("M"))
    vintages=pd.DatetimeIndex([g.iloc[-1] for _,g in groups])
    if len(vintages)==0 or vintages.max().date()>pd.Timestamp.today().date():
        raise ValueError("Invalid or future ALFRED vintage dates")
    all_frames=[]
    batch_size=3
    session=requests.Session()
    headers={"User-Agent":"SP500-Capital-Allocation-Research/1.0"}
    for offset in range(0,len(vintages),batch_size):
        chunk=vintages[offset:offset+batch_size]
        dates=[v.strftime("%Y-%m-%d") for v in chunk]
        params={"id":",".join(["CPATAX"]*len(dates)),
                "vintage_date":",".join(dates)}
        response=None
        for attempt in range(4):
            try:
                response=session.get(URL,params=params,timeout=(15,75),headers=headers)
                response.raise_for_status()
                break
            except (requests.Timeout,requests.ConnectionError) as exc:
                if attempt==3:
                    raise RuntimeError(
                        f"ALFRED transport failed after 4 attempts for "
                        f"{dates[0]}..{dates[-1]}: {exc}") from exc
                wait=5*(2**attempt)
                print(f"ALFRED transient network error for {dates[0]}..{dates[-1]}; "
                      f"retry {attempt+1}/3 in {wait}s: {exc}",flush=True)
                time.sleep(wait)
        if response is None:
            raise RuntimeError(f"No ALFRED response for batch {dates[0]}..{dates[-1]}")
        frame=pd.read_csv(io.StringIO(response.text),na_values=["."])
        expected=["observation_date"]+[f"CPATAX_{d.replace('-','')}" for d in dates]
        if frame.columns.tolist()!=expected:
            raise ValueError(
                f"ALFRED batch header mismatch for {dates[0]}..{dates[-1]}; "
                f"expected {expected}, received {frame.columns.tolist()}. "
                "Refusing possible silent vintage truncation or date mislabeling.")
        frame["observation_date"]=pd.to_datetime(frame["observation_date"],errors="raise")
        for date,col in zip(chunk,expected[1:]):
            one=frame[["observation_date",col]].dropna(subset=[col]).copy()
            one.columns=["observation_date","value"]
            one["vintage_date"]=date
            if len(one)<20:
                raise ValueError(f"Too few CPATAX observations for vintage {date}: {len(one)}")
            all_frames.append(one)
        if offset+batch_size<len(vintages):
            time.sleep(1.5)
    session.close()
    raw=pd.concat(all_frames,ignore_index=True).sort_values(
        ["vintage_date","observation_date"])
    rows=[]
    for date,g in raw.groupby("vintage_date",sort=True):
        s=g.set_index("observation_date").value.sort_index()
        yoy=s/s.shift(4)-1
        if yoy.notna().sum()<3:
            raise ValueError("Not enough history to calculate CPATAX growth")
        rows.append({"vintage_date":pd.Timestamp(date),
          "latest_profit_observation":s.index[-1],
          "latest_profit_level_saar_billions":float(s.iloc[-1]),
          "cpat_yoy_growth":float(yoy.iloc[-1]),
          "cpat_yoy_accel_2q":float(yoy.iloc[-1]-yoy.iloc[-3]),
          "vintage_observations":len(s)})
    panel=pd.DataFrame(rows).sort_values("vintage_date")
    if panel.vintage_date.duplicated().any() or panel[PROFIT].isna().any().any():
        raise ValueError("Invalid vintage feature panel")
    if len(panel)!=len(vintages):
        raise ValueError(f"Vintage count mismatch: requested {len(vintages)}, got {len(panel)}")
    return raw,panel

def panel_daily(spy,vintages):
    d=spy.copy(); p=d.adj_close
    d["spy_mom20"]=p/p.shift(20)-1
    d["spy_vol20"]=p.pct_change().rolling(20).std(ddof=1)*np.sqrt(252)
    d["spy_dist252_high"]=p/p.rolling(252).max()-1
    d["spy_sma50_gap"]=p/p.rolling(50).mean()-1
    # Vintage is usable from its XNYS date onward; merge_asof prevents look-ahead.
    x=pd.merge_asof(d.reset_index().sort_values("date"),vintages.sort_values("vintage_date"),
        left_on="date",right_on="vintage_date",direction="backward",allow_exact_matches=True)
    return x.set_index("date").sort_index()

def targets(d):
    a=d.adj_close.to_numpy(float); n=len(d)
    dd20=np.full(n,np.nan); dd60=np.full(n,np.nan); r20=dd20.copy(); r60=dd20.copy()
    for i in range(n-60):
        dd20[i]=np.min(a[i+1:i+21])/a[i]-1
        dd60[i]=np.min(a[i+1:i+61])/a[i]-1
        r20[i]=a[i+20]/a[i]-1; r60[i]=a[i+60]/a[i]-1
    d=d.copy()
    d["event_dd5_20"]=(dd20<=-.05).astype(float); d["event_dd5_20"][np.isnan(dd20)]=np.nan
    d["event_dd8_60"]=(dd60<=-.08).astype(float); d["event_dd8_60"][np.isnan(dd60)]=np.nan
    d["fwd_min_dd20"]=dd20; d["fwd_min_dd60"]=dd60; d["fwd_ret20"]=r20; d["fwd_ret60"]=r60
    return d

def evaluate(train,test,features,target,name):
    m=make_pipeline(SimpleImputer(strategy="median"),StandardScaler(),LogisticRegression(C=1.0,max_iter=2000))
    m.fit(train[features],train[target].astype(int))
    prob=m.predict_proba(test[features])[:,1]; y=test[target].astype(int).to_numpy()
    rate=float(y.mean()); brier=float(brier_score_loss(y,prob)); const=float(brier_score_loss(y,np.full(len(y),rate)))
    auc=float(roc_auc_score(y,prob)) if len(np.unique(y))==2 else float("nan")
    alert=prob>=np.quantile(prob,.90); top=test.loc[alert]
    pred=pd.DataFrame({"date":test.index.strftime("%Y-%m-%d"),"model":name,"target":target,
      "probability":prob,"observed_event":y,"fwd_min_dd20":test.fwd_min_dd20.to_numpy(),
      "fwd_min_dd60":test.fwd_min_dd60.to_numpy(),"fwd_ret20":test.fwd_ret20.to_numpy(),
      "fwd_ret60":test.fwd_ret60.to_numpy()})
    return {"model":name,"target":target,"n":len(y),"events":int(y.sum()),"event_rate":rate,
      "brier":brier,"constant_rate_brier":const,"brier_skill_vs_constant":1-brier/const if const else None,
      "auc":auc,"top_decile_alerts":int(alert.sum()),
      "top_decile_event_rate":float(y[alert].mean()) if alert.any() else None,
      "top_decile_recall":float(y[alert].sum()/y.sum()) if y.sum() else None,
      "top_decile_mean_min_dd20":float(top.fwd_min_dd20.mean()),
      "top_decile_mean_min_dd60":float(top.fwd_min_dd60.mean()),
      "top_decile_mean_fwd_ret20":float(top.fwd_ret20.mean()),
      "top_decile_mean_fwd_ret60":float(top.fwd_ret60.mean())},pred

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--parquet",required=True); ap.add_argument("--out",required=True)
    ap.add_argument("--workers",type=int,default=5); args=ap.parse_args()
    out=Path(args.out); out.mkdir(parents=True,exist_ok=True)
    spy,source=load_spy(args.parquet)
    raw,vintages=vintage_features(spy.index,args.workers)
    d=targets(panel_daily(spy,vintages))
    need=PRICE+PROFIT+["event_dd5_20","event_dd8_60","fwd_min_dd20","fwd_min_dd60","fwd_ret20","fwd_ret60"]
    d=d.replace([np.inf,-np.inf],np.nan).dropna(subset=need)
    train=d.loc[(d.index>=pd.Timestamp("2007-01-01"))&(d.index<pd.Timestamp(TRAIN_END))]
    test=d.loc[d.index>=pd.Timestamp(TEST_START)]
    if len(train)<1000 or len(test)<1000: raise ValueError(f"Insufficient train/test sizes: {len(train)}/{len(test)}")
    metrics=[]; predictions=[]
    for target in ["event_dd5_20","event_dd8_60"]:
        for name,features in [("PRICE_ONLY",PRICE),("PROFITS_ONLY",PROFIT),("PRICE_PLUS_PROFITS",PRICE+PROFIT)]:
            s,p=evaluate(train,test,features,target,name); metrics.append(s); predictions.append(p)
    pd.DataFrame(metrics).to_csv(out/"holdout_metrics.csv",index=False)
    pd.concat(predictions,ignore_index=True).to_csv(out/"holdout_predictions.csv",index=False)
    raw.to_csv(out/"cpat_tax_alfred_vintage_observations.csv",index=False)
    vintages.to_csv(out/"cpat_tax_month_end_vintage_features.csv",index=False)
    d[["adj_close"]+PRICE+PROFIT+["vintage_date","latest_profit_observation",
       "event_dd5_20","event_dd8_60","fwd_min_dd20","fwd_min_dd60"]].to_csv(out/"daily_aligned_features_and_labels.csv")
    last=vintages.iloc[-1]
    manifest={"screen":"ALFRED point-in-time BEA corporate profits proxy incremental-value screen",
      "price_source":source,"train_start":str(train.index.min().date()),"train_end":str(train.index.max().date()),
      "test_start":str(test.index.min().date()),"test_end":str(test.index.max().date()),
      "train_observations":len(train),"test_observations":len(test),"month_end_vintages":len(vintages),
      "profit_series":{"id":"CPATAX","title":"Corporate Profits After Tax with IVA and CCAdj",
      "source":"BEA via FRED/ALFRED","unit":"quarterly seasonally adjusted annual rate, billions USD",
      "url":"https://fred.stlouisfed.org/series/CPATAX",
      "vintage_method":"Public ALFRED as-of graph CSV, one snapshot per completed XNYS month-end; values joined from vintage date forward only."},
      "features":{"price":PRICE,"profit":PROFIT,"cpat_yoy_growth":"latest available quarterly value divided by value four quarters earlier minus one",
      "cpat_yoy_accel_2q":"current y/y growth less y/y growth two quarters earlier"},
      "method":"Train through 2018-09-30; 2019-01-01 onward holdout; StandardScaler+L2 logistic C=1; fixed top-decile alert budget. Predictive screen only.",
      "latest_vintage":{"date":str(pd.Timestamp(last.vintage_date).date()),
      "latest_profit_observation":str(pd.Timestamp(last.latest_profit_observation).date()),
      "cpat_yoy_growth":float(last.cpat_yoy_growth),"cpat_yoy_accel_2q":float(last.cpat_yoy_accel_2q)},
      "limitations":["CPATAX is aggregate corporate profits, not S&P 500 analyst EPS revisions or constituent revision breadth.",
      "Quarterly data repeated across daily records creates serial dependence; metrics are descriptive and effective sample size is lower than daily n.",
      "Nominal aggregate billions, not per-share or real profits.","No portfolio simulation; no candidate strategy changes."]}
    manifest["input_sha256"]={"prices":sha(args.parquet)}
    manifest["outputs"]={p.name:{"bytes":p.stat().st_size,"sha256":sha(p)} for p in out.iterdir() if p.is_file() and p.name!="run_manifest.json"}
    (out/"run_manifest.json").write_text(json.dumps(manifest,indent=2))
    print(pd.DataFrame(metrics).to_string(index=False)); print(json.dumps(manifest,indent=2))

if __name__=="__main__": main()
