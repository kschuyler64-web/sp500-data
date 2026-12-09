#!/usr/bin/env python3
"""Point-in-time recovery milestone audit v1.

Uses the canonical SPY/breadth inputs and the existing retrospective event
library only to associate dates with episodes and calculate outcomes.
Triggers are computed from information available on the trigger date.
"""
from pathlib import Path
import argparse, hashlib, json
import numpy as np
import pandas as pd

PRICE_NAME = "five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv"
BREADTH_NAME = "sp500_breadth_v21.csv"
EVENT_NAME = "market_pattern_event_library_v1.csv"

def sha256(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for block in iter(lambda:f.read(1<<20),b""):
            h.update(block)
    return h.hexdigest()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--input-dir",default=".")
    ap.add_argument("--output-dir",default=".")
    args=ap.parse_args()
    idir=Path(args.input_dir); odir=Path(args.output_dir); odir.mkdir(parents=True,exist_ok=True)

    px=pd.read_csv(idir/PRICE_NAME)
    br=pd.read_csv(idir/BREADTH_NAME)
    ev=pd.read_csv(idir/EVENT_NAME,parse_dates=["peak_date","threshold_cross_date","trough_date","recovery_date"])

    spy=px.loc[px.ticker.eq("SPY")].copy()
    spy["date"]=pd.to_datetime(spy.date)
    spy=spy.sort_values("date").set_index("date")
    br["date"]=pd.to_datetime(br.date)
    b=br.set_index("date").reindex(spy.index)

    # All rolling calculations occur on the complete SPY calendar.
    spy["sma5"]=spy.adj_close.rolling(5,min_periods=5).mean()
    spy["drawdown63"]=spy.adj_close/spy.adj_close.rolling(63,min_periods=63).max()-1
    spy["b50_change5"]=b.pct_above_50d.diff(5)
    spy["b20_change5"]=b.pct_above_20d.diff(5)
    spy["upvol_avg3"]=b.up_volume_share_observed.rolling(3,min_periods=3).mean()
    spy["upvol_change3"]=spy.upvol_avg3-spy.upvol_avg3.shift(3)
    spy["verified"]=(
        b.volume_signal_status.eq("VERIFIED") &
        (b.volume_coverage_directional_active>=0.95) &
        b.coverage_price_flag.eq(True) &
        b.coverage_50d_flag.eq(True) &
        b.coverage_200d_flag.eq(True) &
        b.breadth_200d_status.eq("VERIFIED")
    )
    spy["pullback"]=spy.drawdown63<=-0.05
    spy["breadth_reversal"]=(
        spy.verified & spy.pullback & (spy.adj_close<spy.sma5) &
        (spy.b50_change5>0) & (spy.b20_change5>0)
    )
    spy["breadth_plus_volume"]=spy.breadth_reversal & (spy.upvol_avg3>=0.50) & (spy.upvol_change3>0)

    rows=[]
    for _,e in ev.iterrows():
        start=e.threshold_cross_date
        end=e.recovery_date if pd.notna(e.recovery_date) else spy.index.max()
        seg=spy.loc[(spy.index>=start)&(spy.index<=end)].copy()
        if seg.empty: continue
        seg["running_low"]=seg.adj_close.cummin()
        triggers={
            "runlow_plus3":seg.index[seg.adj_close>=seg.running_low*1.03],
            "price_above_sma5":seg.index[seg.adj_close>seg.sma5],
            "breadth_reversal":seg.index[seg.breadth_reversal],
            "breadth_plus_volume":seg.index[seg.breadth_plus_volume],
        }
        trough_idx=spy.index.get_loc(e.trough_date) if pd.notna(e.trough_date) else None
        r={
            "event_id":e.event_id,
            "threshold_cross_date":start.date().isoformat(),
            "event_peak_date":e.peak_date.date().isoformat() if pd.notna(e.peak_date) else "",
            "event_trough_date":e.trough_date.date().isoformat() if pd.notna(e.trough_date) else "",
            "event_recovery_date":e.recovery_date.date().isoformat() if pd.notna(e.recovery_date) else "",
            "event_depth_pct":round(float(e.decline_pct)*100,4),
            "right_censored":bool(e.right_censored),
        }
        for name,dates in triggers.items():
            d=dates[0] if len(dates) else pd.NaT
            r[name+"_date"]=d.date().isoformat() if pd.notna(d) else ""
            if pd.isna(d):
                r[name+"_sessions_from_threshold"]=np.nan
                r[name+"_sessions_before_after_final_trough"]=np.nan
                r[name+"_new_low_after_signal_pct"]=np.nan
                r[name+"_new_low_over_1pct_after_signal"]=np.nan
                for h in (20,60,120):
                    r[f"{name}_fwd{h}_pct"]=np.nan
                    r[f"{name}_worst_close{h}_pct"]=np.nan
                continue
            idx=spy.index.get_loc(d)
            r[name+"_sessions_from_threshold"]=idx-spy.index.get_loc(start)
            r[name+"_sessions_before_after_final_trough"]=trough_idx-idx if trough_idx is not None else np.nan
            prior_low=seg.loc[:d,"adj_close"].min()
            later=seg.loc[seg.index>d,"adj_close"]
            post_low=later.min() if len(later) else np.nan
            r[name+"_new_low_after_signal_pct"]=(post_low/prior_low-1)*100 if pd.notna(post_low) else np.nan
            r[name+"_new_low_over_1pct_after_signal"]=bool(pd.notna(post_low) and post_low<prior_low*0.99)
            for h in (20,60,120):
                if idx+h<len(spy):
                    r[f"{name}_fwd{h}_pct"]=(spy.adj_close.iloc[idx+h]/spy.adj_close.iloc[idx]-1)*100
                    r[f"{name}_worst_close{h}_pct"]=(spy.adj_close.iloc[idx+1:idx+h+1].min()/spy.adj_close.iloc[idx]-1)*100
                else:
                    r[f"{name}_fwd{h}_pct"]=np.nan
                    r[f"{name}_worst_close{h}_pct"]=np.nan
        rows.append(r)

    ledger=pd.DataFrame(rows)
    ledger_path=odir/"bpbci_point_in_time_milestone_episode_ledger_v1.csv"
    ledger.to_csv(ledger_path,index=False)

    summaries=[]
    for name in ("runlow_plus3","price_above_sma5","breadth_reversal","breadth_plus_volume"):
        sub=ledger.loc[ledger[name+"_date"].ne("")].copy()
        before=sub[name+"_sessions_before_after_final_trough"]>0
        later_fail=sub[name+"_new_low_over_1pct_after_signal"].eq(True)
        rec={
            "trigger":name,"episodes_with_signal":len(sub),
            "signal_before_final_trough":int(before.sum()),
            "signal_on_or_after_final_trough":int((~before).sum()),
            "new_low_over_1pct_after_signal":int(later_fail.sum()),
            "new_low_failure_rate_pct":round(later_fail.mean()*100,1) if len(sub) else np.nan,
        }
        for h in (20,60,120):
            vals=sub[f"{name}_fwd{h}_pct"].dropna()
            mae=sub[f"{name}_worst_close{h}_pct"].dropna()
            rec[f"n_fwd{h}"]=len(vals)
            rec[f"positive_fwd{h}_pct"]=round((vals>0).mean()*100,1) if len(vals) else np.nan
            rec[f"median_fwd{h}_pct"]=round(vals.median(),2) if len(vals) else np.nan
            rec[f"median_worst_close{h}_pct"]=round(mae.median(),2) if len(mae) else np.nan
        summaries.append(rec)
    summary=pd.DataFrame(summaries)
    summary_path=odir/"bpbci_point_in_time_milestone_summary_v1.csv"
    summary.to_csv(summary_path,index=False)

    manifest={
        "experiment":"BPBCI point-in-time recovery milestone audit v1",
        "created_utc":"2026-12-09",
        "method":{
            "episode_labels":"Existing market_pattern_event_library_v1, baseline retrospective 99%-of-peak recovery segmentation.",
            "trigger_runlow_plus3":"First close at least 3% above the lowest adjusted close observed since the episode threshold-cross date; running low updates each day. Observable at close, but may be followed by a lower low.",
            "trigger_price_above_sma5":"First close above the trailing 5-session adjusted-close simple moving average after threshold crossing.",
            "trigger_breadth_reversal":"Frozen BPBCI v1 breadth reversal: verified date, SPY at least 5% below rolling 63-session high, SPY below 5-session SMA, and 5-session changes in both % above 20d and 50d MAs positive.",
            "trigger_breadth_plus_volume":"Breadth reversal plus 3-session mean advancing-volume share >=50% and increase versus its value three sessions earlier.",
            "signal_timing":"Trigger evaluated using same-day close and features available through that close; no future trough/recovery information enters trigger.",
            "episode_association":"Retrospective episode start/end used only to assign a signal to an event and measure whether a later lower low occurred before event recovery.",
            "new_low_failure":"Lowest later close before retrospective episode end is more than 1% below the lowest close observed up to and including the signal date.",
            "forward_returns":"SPY adjusted-close close-to-close returns from signal-date close to close h trading sessions later; worst close is minimum of the next h closes versus signal close.",
            "no_execution_backtest":True
        },
        "inputs":{},
        "outputs":{}
    }
    for nm in (PRICE_NAME,BREADTH_NAME,EVENT_NAME):
        path=idir/nm
        manifest["inputs"][nm]={"bytes":path.stat().st_size,"sha256":sha256(path)}
    for path in (ledger_path,summary_path):
        manifest["outputs"][path.name]={"bytes":path.stat().st_size,"sha256":sha256(path)}
    manifest_path=odir/"bpbci_point_in_time_milestone_manifest_v1.json"
    manifest_path.write_text(json.dumps(manifest,indent=2))
    print(summary.to_string(index=False))
    print("ledger",ledger_path,sha256(ledger_path))
    print("summary",summary_path,sha256(summary_path))
    print("manifest",manifest_path,sha256(manifest_path))

if __name__=="__main__":
    main()