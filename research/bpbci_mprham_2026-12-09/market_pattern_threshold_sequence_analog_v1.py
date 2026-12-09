#!/usr/bin/env python3
"""Chronological analogs using point-in-time paths after drawdown threshold crossing."""
from pathlib import Path
import argparse, hashlib, json
import numpy as np
import pandas as pd

PRICE="five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv"
BREADTH="sp500_breadth_v21.csv"
EVENTS="market_pattern_event_library_v1.csv"

def sha(p):
    h=hashlib.sha256()
    with open(p,"rb") as f:
        for z in iter(lambda:f.read(1<<20),b""): h.update(z)
    return h.hexdigest()

def robust_scale(x,q):
    med=x.median()
    iqr=x.quantile(.75)-x.quantile(.25)
    sd=x.std(ddof=0)
    scale=iqr.where((iqr!=0)&np.isfinite(iqr),sd)
    scale=scale.where((scale!=0)&np.isfinite(scale),1.0)
    return (x-med)/scale,(q-med)/scale

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--input-dir",default=".")
    ap.add_argument("--output-dir",default=".")
    a=ap.parse_args()
    d=Path(a.input_dir); o=Path(a.output_dir); o.mkdir(parents=True,exist_ok=True)
    px=pd.read_csv(d/PRICE)
    br=pd.read_csv(d/BREADTH)
    ev=pd.read_csv(d/EVENTS,parse_dates=["peak_date","threshold_cross_date","trough_date","recovery_date"])
    spy=px[px.ticker.eq("SPY")].copy()
    spy["date"]=pd.to_datetime(spy.date)
    spy=spy.sort_values("date").set_index("date")
    br["date"]=pd.to_datetime(br.date)
    b=br.set_index("date").reindex(spy.index)

    # Rolling indicators computed on full SPY calendar.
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
    for f in ["pct_above_20d","pct_above_50d","pct_above_200d"]:
        spy[f]=b[f]
        spy[f+"_change5"]=b[f].diff(5)
    spy["upvol_avg3"]=b.up_volume_share_observed.rolling(3,min_periods=3).mean()
    spy["upvol_change3"]=spy.upvol_avg3-spy.upvol_avg3.shift(3)
    spy["verified"]=(b.volume_signal_status.eq("VERIFIED") &
        (b.volume_coverage_directional_active>=.95) &
        b.coverage_price_flag.eq(True) & b.coverage_50d_flag.eq(True) &
        b.coverage_200d_flag.eq(True) & b.breadth_200d_status.eq("VERIFIED"))

    base_features=["drawdown63","above20","above50","above200","sma50_slope20","sma200_slope20","ret5","ret20","realized_vol20",
        "return_since_threshold","min_return_since_threshold","max_return_since_threshold","path_volatility"]
    ext_features=base_features+["pct_above_20d","pct_above_50d","pct_above_200d",
        "pct_above_20d_change_since_threshold","pct_above_50d_change_since_threshold","pct_above_200d_change_since_threshold",
        "pct_above_20d_change5","pct_above_50d_change5","upvol_avg3","upvol_change3"]

    snapshots=[]
    for _,e in ev.iterrows():
        start=e.threshold_cross_date
        si=spy.index.get_loc(start)
        start_px=spy.loc[start,"adj_close"]
        event_end=e.recovery_date if pd.notna(e.recovery_date) else spy.index.max()
        for stage in [5,10,20]:
            ix=si+stage
            if ix>=len(spy): continue
            dt=spy.index[ix]
            # A stage after the observed episode-recovery boundary is not part of that episode.
            if dt>event_end: continue
            path=spy.iloc[si:ix+1]
            q=spy.iloc[ix]
            r={"event_id":e.event_id,"stage":stage,"threshold_date":start.date().isoformat(),
               "snapshot_date":dt.date().isoformat(),"event_depth_outcome_only_pct":float(e.decline_pct)*100,
               "verified":bool(q.verified)}
            for f in base_features[:9]:
                r[f]=q[f]
            r["return_since_threshold"]=q.adj_close/start_px-1
            r["min_return_since_threshold"]=path.adj_close.min()/start_px-1
            r["max_return_since_threshold"]=path.adj_close.max()/start_px-1
            r["path_volatility"]=path.adj_close.pct_change().std()*np.sqrt(252)
            for f in ["pct_above_20d","pct_above_50d","pct_above_200d","upvol_avg3","upvol_change3","pct_above_20d_change5","pct_above_50d_change5"]:
                r[f]=q[f]
            for f in ["pct_above_20d","pct_above_50d","pct_above_200d"]:
                r[f+"_change_since_threshold"]=q[f]-spy.loc[start,f]
            ixq=ix
            for h in [20,60,120]:
                r[f"fwd{h}"]=(spy.adj_close.iloc[ixq+h]/q.adj_close-1) if ixq+h<len(spy) else np.nan
            snapshots.append(r)
    snap=pd.DataFrame(snapshots)
    snap_path=o/"market_pattern_threshold_sequence_snapshots_v1.csv"
    snap.to_csv(snap_path,index=False)

    matches=[]
    for stage in [5,10,20]:
        cohort=snap[snap.stage.eq(stage)].copy()
        for model,features in [("price_only",base_features),("price_plus_breadth_volume",ext_features)]:
            for _,q in cohort.iterrows():
                qx=q[features].to_frame().T
                if qx.isna().any(axis=None): continue
                if model=="price_plus_breadth_volume" and not q.verified: continue
                qdate=pd.Timestamp(q.snapshot_date)
                for h in [20,60,120]:
                    if pd.isna(q[f"fwd{h}"]): continue
                    eligible=[]
                    for _,tr in cohort[cohort.snapshot_date<q.snapshot_date].iterrows():
                        ti=spy.index.get_loc(pd.Timestamp(tr.snapshot_date))
                        if ti+h<len(spy) and spy.index[ti+h]<=qdate and pd.notna(tr[f"fwd{h}"]):
                            if model=="price_plus_breadth_volume" and not tr.verified: continue
                            eligible.append(tr)
                    train=pd.DataFrame(eligible)
                    if len(train)<5: continue
                    train=train.dropna(subset=features+[f"fwd{h}"])
                    if len(train)<5: continue
                    Z,Q=robust_scale(train[features].astype(float),qx[features].astype(float))
                    dist=np.sqrt(((Z-Q.iloc[0])**2).sum(axis=1))
                    train=train.assign(distance=dist.values).sort_values(["distance","snapshot_date"])
                    for k in [5,10,15]:
                        if len(train)<k: continue
                        n=train.head(k)
                        actual=float(q[f"fwd{h}"]); pred=float(n[f"fwd{h}"].median()); base=float(train[f"fwd{h}"].median())
                        matches.append({
                            "stage":stage,"model":model,"query_event_id":q.event_id,"query_date":qdate.date().isoformat(),
                            "horizon":h,"k":k,"matured_prior_events":len(train),
                            "neighbor_event_ids":";".join(n.event_id.astype(str)),
                            "neighbor_dates":";".join(n.snapshot_date.astype(str)),
                            "median_analog_return_pct":pred*100,"median_prior_unconditional_pct":base*100,
                            "actual_return_pct":actual*100,"analog_abs_error_pct":abs(pred-actual)*100,
                            "prior_abs_error_pct":abs(base-actual)*100,
                            "analog_direction_correct":(pred>0)==(actual>0),
                            "prior_direction_correct":(base>0)==(actual>0)
                        })
    m=pd.DataFrame(matches)
    mp=o/"market_pattern_threshold_sequence_analog_matches_v1.csv"
    m.to_csv(mp,index=False)
    if len(m):
        s=(m.groupby(["stage","model","horizon","k"])
            .agg(queries=("query_event_id","nunique"),
                analog_mae_pct=("analog_abs_error_pct","mean"),
                prior_mae_pct=("prior_abs_error_pct","mean"),
                analog_direction_accuracy_pct=("analog_direction_correct",lambda x:x.mean()*100),
                prior_direction_accuracy_pct=("prior_direction_correct",lambda x:x.mean()*100),
                median_analog_prediction_pct=("median_analog_return_pct","median"),
                median_actual_return_pct=("actual_return_pct","median"))
            .reset_index())
    else: s=pd.DataFrame()
    sp=o/"market_pattern_threshold_sequence_analog_summary_v1.csv"
    s.to_csv(sp,index=False)
    manifest={"experiment":"Market-pattern threshold-anchored sequence analog diagnostic v1",
      "as_of":"2026-12-09","inputs":{},"outputs":{},
      "method":{
        "anchor":"First SPY adjusted close at least 5% below running all-time high; anchor date is observable at that close.",
        "stages":"5, 10, and 20 SPY sessions after threshold crossing; omit a stage if the event has already reached its observable 99%-of-peak recovery boundary.",
        "features_price_only":base_features,"features_extended":ext_features,
        "path_features":"Return from threshold-cross close, minimum and maximum close return along path, and path realized volatility through snapshot date.",
        "training":"Only earlier same-stage event snapshots whose forward outcome had fully matured by query date.",
        "scaling":"Median/IQR robust scaling fit only on eligible prior snapshots; standard deviation fallback; no imputation.",
        "neighbors":[5,10,15],
        "forecast":"Median forward SPY adjusted-close return among nearest prior analogs.",
        "baseline":"Median forward return among all eligible prior same-stage snapshots.",
        "horizons":[20,60,120],
        "limitations":"39 baseline retrospective event labels; small sample; no portfolio or live strategy test; event recovery used only to end episode tracking, not to trigger."
      }}
    for n in [PRICE,BREADTH,EVENTS]:
        f=d/n; manifest["inputs"][n]={"bytes":f.stat().st_size,"sha256":sha(f)}
    for f in [snap_path,mp,sp]:
        manifest["outputs"][f.name]={"bytes":f.stat().st_size,"sha256":sha(f)}
    man=o/"market_pattern_threshold_sequence_manifest_v1.json"
    man.write_text(json.dumps(manifest,indent=2))
    print("snapshots",snap.groupby("stage").size().to_dict())
    print(s.to_string(index=False))
    for f in [snap_path,mp,sp,man]: print(f.name,f.stat().st_size,sha(f))

if __name__=="__main__": main()