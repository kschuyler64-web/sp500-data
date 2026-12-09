#!/usr/bin/env python3
"""Chronological nearest-historical-analog diagnostic v1.

At each observable milestone, uses only earlier events whose forward label
has fully matured by the query date. Feature scaling is fit only on the
eligible historical training set. This is a small-sample diagnostic, not
a deployed predictive model.
"""
from pathlib import Path
import argparse, hashlib, json
import numpy as np
import pandas as pd

PRICE="five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv"
BREADTH="sp500_breadth_v21.csv"
MILESTONE="bpbci_point_in_time_milestone_episode_ledger_v1.csv"

def sha(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for x in iter(lambda:f.read(1<<20),b""): h.update(x)
    return h.hexdigest()

def scale_robust(train, query):
    med=train.median()
    iqr=train.quantile(.75)-train.quantile(.25)
    sd=train.std(ddof=0)
    scale=iqr.where((iqr!=0)&np.isfinite(iqr),sd)
    scale=scale.where((scale!=0)&np.isfinite(scale),1.0)
    return (train-med)/scale,(query-med)/scale

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--input-dir",default=".")
    ap.add_argument("--output-dir",default=".")
    a=ap.parse_args()
    d=Path(a.input_dir); o=Path(a.output_dir); o.mkdir(parents=True,exist_ok=True)
    px=pd.read_csv(d/PRICE)
    br=pd.read_csv(d/BREADTH)
    ml=pd.read_csv(d/MILESTONE)
    spy=px[px.ticker.eq("SPY")].copy()
    spy["date"]=pd.to_datetime(spy.date)
    spy=spy.sort_values("date").set_index("date")
    br["date"]=pd.to_datetime(br.date)
    b=br.set_index("date").reindex(spy.index)

    spy["drawdown63"]=spy.adj_close/spy.adj_close.rolling(63,min_periods=63).max()-1
    spy["sma20"]=spy.adj_close.rolling(20,min_periods=20).mean()
    spy["sma50"]=spy.adj_close.rolling(50,min_periods=50).mean()
    spy["sma200"]=spy.adj_close.rolling(200,min_periods=200).mean()
    spy["above20"]=spy.adj_close/spy.sma20-1
    spy["above50"]=spy.adj_close/spy.sma50-1
    spy["above200"]=spy.adj_close/spy.sma200-1
    spy["sma50_slope20"]=spy.sma50/spy.sma50.shift(20)-1
    spy["sma200_slope20"]=spy.sma200/spy.sma200.shift(20)-1
    spy["ret5"]=spy.adj_close.pct_change(5)
    spy["ret20"]=spy.adj_close.pct_change(20)
    spy["realized_vol20"]=spy.adj_close.pct_change().rolling(20,min_periods=20).std()*np.sqrt(252)
    for c in ["pct_above_20d","pct_above_50d","pct_above_200d"]:
        spy[c]=b[c]
    spy["b20_change5"]=b.pct_above_20d.diff(5)
    spy["b50_change5"]=b.pct_above_50d.diff(5)
    spy["upvol_avg3"]=b.up_volume_share_observed.rolling(3,min_periods=3).mean()
    spy["upvol_change3"]=spy.upvol_avg3-spy.upvol_avg3.shift(3)
    spy["verified"]=(b.volume_signal_status.eq("VERIFIED") &
        (b.volume_coverage_directional_active>=.95) &
        b.coverage_price_flag.eq(True) & b.coverage_50d_flag.eq(True) &
        b.coverage_200d_flag.eq(True) & b.breadth_200d_status.eq("VERIFIED"))

    price_features=["drawdown63","above20","above50","above200","sma50_slope20","sma200_slope20","ret5","ret20","realized_vol20"]
    breadth_features=price_features+["pct_above_20d","pct_above_50d","pct_above_200d","b20_change5","b50_change5","upvol_avg3","upvol_change3"]
    triggers=["runlow_plus3","price_above_sma5","breadth_reversal","breadth_plus_volume"]
    rows=[]
    for _,r in ml.iterrows():
        for t in triggers:
            ds=r.get(t+"_date","")
            if not isinstance(ds,str) or not ds: continue
            dt=pd.Timestamp(ds)
            ix=spy.index.get_loc(dt)
            row={"trigger":t,"event_id":r.event_id,"signal_date":dt}
            for f in set(price_features+breadth_features):
                row[f]=spy.loc[dt,f] if f in spy.columns else np.nan
            for h in [20,60,120]:
                row[f"fwd{h}"]=(spy.adj_close.iloc[ix+h]/spy.adj_close.iloc[ix]-1) if ix+h<len(spy) else np.nan
            rows.append(row)
    events=pd.DataFrame(rows)
    matches=[]
    for trig in triggers:
        e=events[events.trigger.eq(trig)].sort_values("signal_date").reset_index(drop=True)
        specs=[("price_only",price_features)]
        if trig in ["breadth_reversal","breadth_plus_volume"]:
            specs.append(("price_plus_breadth_volume",breadth_features))
        for model,features in specs:
            for _,q in e.iterrows():
                qdate=q.signal_date
                qx=q[features].to_frame().T
                if qx.isna().any(axis=None): continue
                for h in [20,60,120]:
                    if pd.isna(q[f"fwd{h}"]): continue
                    # Prior labels must be fully observable by query date.
                    elig=[]
                    for _,tr in e[e.signal_date<qdate].iterrows():
                        ti=spy.index.get_loc(tr.signal_date)
                        if ti+h<len(spy) and spy.index[ti+h]<=qdate and pd.notna(tr[f"fwd{h}"]):
                            elig.append(tr)
                    train=pd.DataFrame(elig)
                    if train.empty: continue
                    train=train.dropna(subset=features+[f"fwd{h}"])
                    if len(train)<5: continue
                    X=train[features].astype(float)
                    Z,Q=scale_robust(X,qx[features].astype(float))
                    dist=np.sqrt(((Z-Q.iloc[0])**2).sum(axis=1))
                    train=train.assign(distance=dist.values).sort_values(["distance","signal_date"])
                    for k in [5,10,15]:
                        if len(train)<k: continue
                        n=train.head(k)
                        actual=float(q[f"fwd{h}"])
                        pred=float(n[f"fwd{h}"].median())
                        base=float(train[f"fwd{h}"].median())
                        matches.append({
                            "trigger":trig,"model":model,"query_event_id":q.event_id,
                            "query_date":qdate.date().isoformat(),"horizon":h,"k":k,
                            "matured_prior_events":len(train),
                            "neighbor_event_ids":";".join(n.event_id.astype(str)),
                            "neighbor_dates":";".join(n.signal_date.dt.strftime("%Y-%m-%d")),
                            "median_analog_return_pct":pred*100,
                            "median_prior_unconditional_pct":base*100,
                            "actual_return_pct":actual*100,
                            "analog_abs_error_pct":abs(pred-actual)*100,
                            "prior_abs_error_pct":abs(base-actual)*100,
                            "analog_direction_correct":(pred>0)==(actual>0),
                            "prior_direction_correct":(base>0)==(actual>0)
                        })
    m=pd.DataFrame(matches)
    mpath=o/"bpbci_chronological_analog_matches_v1.csv"
    m.to_csv(mpath,index=False)
    if len(m):
        s=(m.groupby(["trigger","model","horizon","k"])
            .agg(queries=("query_event_id","nunique"),
                 analog_mae_pct=("analog_abs_error_pct","mean"),
                 prior_mae_pct=("prior_abs_error_pct","mean"),
                 analog_direction_accuracy_pct=("analog_direction_correct",lambda x:x.mean()*100),
                 prior_direction_accuracy_pct=("prior_direction_correct",lambda x:x.mean()*100),
                 median_analog_prediction_pct=("median_analog_return_pct","median"),
                 median_actual_return_pct=("actual_return_pct","median"))
            .reset_index())
    else: s=pd.DataFrame()
    spath=o/"bpbci_chronological_analog_summary_v1.csv"
    s.to_csv(spath,index=False)
    manifest={"experiment":"Chronological point-in-time nearest analog diagnostic v1",
      "as_of":"2026-12-09",
      "inputs":{},"outputs":{},
      "method":{
        "query_milestones":["first close >=3% above running low since -5% threshold crossing","first close above 5-session SMA","first frozen BPBCI breadth reversal","first frozen BPBCI breadth-plus-volume confirmation"],
        "training":"Only earlier episodes with the forward outcome fully matured on or before query date.",
        "features_price_only":price_features,
        "features_bp_extended":breadth_features,
        "scaling":"Median/IQR robust scaling fit only on eligible historical training events; SD fallback for zero IQR; no imputation.",
        "neighbors":[5,10,15],
        "forecast":"Median forward adjusted-close return among nearest prior analogs.",
        "baseline":"Median forward adjusted-close return among all eligible prior events of the same trigger cohort.",
        "outcomes":"20/60/120 SPY adjusted-close close-to-close returns; no portfolio execution or costs.",
        "limitations":"Only 39 retrospective event labels; small BPBCI cohorts; baseline event boundaries use future recovery labels for evaluation only; not a live predictive model."
      }}
    for name in [PRICE,BREADTH,MILESTONE]:
        f=d/name; manifest["inputs"][name]={"bytes":f.stat().st_size,"sha256":sha(f)}
    for f in [mpath,spath]:
        manifest["outputs"][f.name]={"bytes":f.stat().st_size,"sha256":sha(f)}
    manpath=o/"bpbci_chronological_analog_manifest_v1.json"
    manpath.write_text(json.dumps(manifest,indent=2))
    print(s.to_string(index=False))
    for f in [mpath,spath,manpath]: print(f.name,f.stat().st_size,sha(f))

if __name__=="__main__": main()