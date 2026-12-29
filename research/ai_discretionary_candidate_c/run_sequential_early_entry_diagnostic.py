#!/usr/bin/env python3
"""Sequential post-entry evidence diagnostic for Candidate A early entries.

Landmark snapshots at sessions 1, 3, 5, and 10 after the next-session-open
execution date. Only events not yet resolved by the landmark close are
included. This is descriptive event research, not a trading-rule backtest.
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu

ROOT=Path(".")
OUT=ROOT/"output"; OUT.mkdir(exist_ok=True)
LEDGER=OUT/"event_ledger.csv"
PANEL=OUT/"event_state_context_panel.csv"
HORIZONS=(1,3,5,10)
FEATURES=(
    "spy_return_from_fill",
    "breadth_net_adv_5d",
    "breadth_net_adv_10d",
    "net_volume_share_5d",
    "up_down_ratio_5d",
    "vol_change_from_signal",
    "qqq_minus_spy_ret5",
)

def main():
    ledger=pd.read_csv(LEDGER,parse_dates=["signal_date","execution_date"])
    panel=pd.read_csv(PANEL,low_memory=False,parse_dates=["date"]).sort_values("date")
    panel=panel.drop_duplicates("date").set_index("date")
    numeric=[c for c in panel.columns if c!="date"]
    panel[numeric]=panel[numeric].apply(pd.to_numeric,errors="coerce")
    a=ledger[ledger.model.eq("A")].sort_values("signal_date")
    entries=a[a.event_type.eq("early_entry")]
    events=[]
    for e in entries.itertuples():
        nxt=a[(a.signal_date>e.signal_date)&
              a.event_type.isin(["early_exit","monthly_risk_on_override"])].sort_values("signal_date").head(1)
        if nxt.empty or e.signal_date not in panel.index or e.execution_date not in panel.index:
            continue
        events.append({"signal_date":e.signal_date,"execution_date":e.execution_date,
                       "outcome":"reversal" if nxt.iloc[0].event_type=="early_exit" else "override",
                       "next_state_date":nxt.iloc[0].signal_date})
    eventdf=pd.DataFrame(events)
    if eventdf.empty: raise RuntimeError("No eligible Candidate A early-entry events")
    rows=[]
    for e in eventdf.itertuples():
        base=panel.loc[e.signal_date]
        fill=panel.loc[e.execution_date,"spy_adj_open"]
        future_dates=panel.index[panel.index>=e.execution_date]
        for h in HORIZONS:
            if len(future_dates)<h: continue
            dt=future_dates[h-1]
            # A transition signaled on or before this close means the event
            # is no longer unresolved at the landmark.
            if e.next_state_date<=dt: continue
            row=panel.loc[dt]
            rows.append({
                "signal_date":e.signal_date.date().isoformat(),
                "execution_date":e.execution_date.date().isoformat(),
                "outcome":e.outcome,"horizon_sessions":h,
                "landmark_date":dt.date().isoformat(),
                "spy_return_from_fill":row.spy_adj_close/fill-1 if pd.notna(fill) and fill>0 else np.nan,
                "breadth_net_adv_5d":row.net_advancer_share_5d,
                "breadth_net_adv_10d":row.net_advancer_share_10d,
                "net_volume_share_5d":row.net_volume_share_5d,
                "up_down_ratio_5d":row.up_down_ratio_5d,
                "vol_change_from_signal":row.spy_realized_vol20/base.spy_realized_vol20-1
                    if pd.notna(row.spy_realized_vol20) and pd.notna(base.spy_realized_vol20)
                    and base.spy_realized_vol20!=0 else np.nan,
                "qqq_minus_spy_ret5":row.qqq_minus_spy_close_ret5,
            })
    snap=pd.DataFrame(rows)
    snap.to_csv(OUT/"sequential_early_entry_landmarks.csv",index=False)
    results=[]
    for h,g in snap.groupby("horizon_sessions"):
        for feature in FEATURES:
            ov=g.loc[g.outcome.eq("override"),feature].dropna().to_numpy()
            rv=g.loc[g.outcome.eq("reversal"),feature].dropna().to_numpy()
            if not len(ov) or not len(rv): continue
            auc=float(np.mean([(x>y)+.5*(x==y) for x in ov for y in rv]))
            p=float(mannwhitneyu(ov,rv,alternative="two-sided",method="exact").pvalue)
            results.append({"horizon_sessions":int(h),"feature":feature,
                            "n_override":len(ov),"n_reversal":len(rv),
                            "median_override":float(np.median(ov)),
                            "median_reversal":float(np.median(rv)),
                            "auc_override_higher":auc,"exact_two_sided_p":p})
    result=pd.DataFrame(results)
    result.to_csv(OUT/"sequential_early_entry_feature_results.csv",index=False)
    # Event latency in panel trading sessions.
    latency=[]
    for e in eventdf.itertuples():
        sessions=int(((panel.index>=e.execution_date)&(panel.index<=e.next_state_date)).sum())
        latency.append({"outcome":e.outcome,"trading_sessions":sessions,
                        "calendar_days":int((e.next_state_date-e.execution_date).days)})
    lat=pd.DataFrame(latency)
    lat.to_csv(OUT/"sequential_early_entry_latency.csv",index=False)
    counts={str(h):snap[snap.horizon_sessions.eq(h)].outcome.value_counts().to_dict() for h in HORIZONS}
    summary={"early_entry_events":len(eventdf),
             "outcomes":eventdf.outcome.value_counts().to_dict(),
             "landmark_counts_unresolved":counts,
             "latency_sessions":lat.groupby("outcome").trading_sessions.agg(["count","median","mean","min","max"]).round(3).to_dict("index"),
             "tests":result.to_dict("records"),
             "caveat":"Landmark samples condition on remaining unresolved through each horizon; sample sizes shrink as reversals occur. Features are exploratory, seven features at four horizons (28 comparisons), with no multiple-testing adjustment. Events cluster by market episode. No portfolio simulation or allocation rule is tested."}
    (OUT/"sequential_early_entry_summary.json").write_text(json.dumps(summary,indent=2))
    print(json.dumps(summary,indent=2))

if __name__=="__main__": main()
