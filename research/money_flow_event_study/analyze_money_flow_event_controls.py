#!/usr/bin/env python3
"""Matched-control and lead-time diagnostics for settled A/B money-flow events."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu

O=Path("output")
panel=pd.read_csv(O/"daily_feature_panel.csv",parse_dates=["date"]).set_index("date").sort_index()
ledger=pd.read_csv(O/"event_ledger.csv",parse_dates=["signal_date","execution_date"])
# Keep one record per actual signal. A/B share the SPY decision stream; retain A only.
common=["entry_signal","exit_signal","monthly_defensive","monthly_risk_on","monthly_risk_on_override"]
events=ledger[((ledger.model=="A")&ledger.event_type.isin(common))|
              ((ledger.model=="B")&ledger.event_type.isin(["QQQ_leadership_entry","QQQ_leadership_exit"]))].copy()
events=events.drop_duplicates(["model","event_type","signal_date"]).reset_index(drop=True)
events["signal_date"]=pd.to_datetime(events.signal_date)
# Feature values are measured at D-1, strictly before the signal close.
dates=panel.index
events["panel_date"]=[dates[dates<=d][-1] if (dates<=d).any() else pd.NaT for d in events.signal_date]
events=events.dropna(subset=["panel_date"]).copy()
events["event_id"]=np.arange(len(events))
# No control observation may lie within 20 sessions of any event signal.
event_pos=np.array([dates.get_loc(d) for d in events.panel_date])
blocked=np.zeros(len(dates),dtype=bool)
for p in event_pos: blocked[max(0,p-20):min(len(dates),p+21)]=True
controls=panel.copy()
controls["pos"]=np.arange(len(controls))
controls["year_bin"]=(controls.index.year//5)*5
controls["vol_bin"]=pd.qcut(controls["spy_realized_vol20"],5,labels=False,duplicates="drop")
controls["ret_bin"]=pd.qcut(controls["spy_close_ret20"],5,labels=False,duplicates="drop")
controls["trend"]=controls["spy_above_sma200"].fillna(False).astype(int)
controls["blocked"]=blocked
features=[
"net_volume_share","net_volume_share_5d","net_volume_share_10d","net_volume_share_20d_slope",
"up_down_volume_ratio","up_down_ratio_5d","up_down_ratio_10d",
"spy_cmf20","spy_mfi14","spy_obv_slope20_norm","spy_ad_slope20_norm",
"spy_obv_div_bear20","spy_ad_div_bear20","spy_obv_div_bull20","spy_ad_div_bull20",
"qqq_minus_spy_cmf20","qqq_minus_spy_mfi14","qqq_minus_spy_obv_slope20_norm","qqq_minus_spy_ad_slope20_norm"]
matched=[]; summary=[]
for e in events.itertuples():
    row=panel.loc[e.panel_date]
    ctrl=controls[(~controls.blocked)&(controls.trend==int(bool(row.get("spy_above_sma200",False))))&
                  (controls.year_bin==(e.panel_date.year//5)*5)].copy()
    # Relax decade matching only if fewer than 20 controls are available.
    if len(ctrl)<20:
        ctrl=controls[(~controls.blocked)&(controls.trend==int(bool(row.get("spy_above_sma200",False))))].copy()
    if ctrl.empty: continue
    # Nearest-neighbour matching on 20d volatility and return; controls are not future observations.
    for col in ["spy_realized_vol20","spy_close_ret20"]:
        med=controls[col].median(); sd=controls[col].std()
        ctrl[col+"_z"]=(ctrl[col]-med)/(sd if sd and np.isfinite(sd) else 1)
        target=(row[col]-med)/(sd if sd and np.isfinite(sd) else 1)
        ctrl[col+"_dist"]=(ctrl[col+"_z"]-target)**2
    ctrl["distance"]=ctrl["spy_realized_vol20_dist"]+ctrl["spy_close_ret20_dist"]
    chosen=ctrl.nsmallest(5,"distance")
    for d,r in chosen.iterrows():
        matched.append({"event_id":e.event_id,"model":e.model,"event_type":e.event_type,
                        "signal_date":e.signal_date,"control_date":d,"distance":r.distance})
    # Matched-control means per event, then paired event-minus-control differences.
    for f in features:
        evval=pd.to_numeric(pd.Series([row.get(f)]),errors="coerce").iloc[0]
        cv=pd.to_numeric(chosen[f],errors="coerce").dropna()
        if pd.notna(evval) and len(cv):
            summary.append({"event_id":e.event_id,"model":e.model,"event_type":e.event_type,
                            "signal_date":e.signal_date,"feature":f,"event_value":evval,
                            "matched_control_mean":cv.mean(),"difference":evval-cv.mean(),
                            "control_n":len(cv)})
match_df=pd.DataFrame(matched); match_df.to_csv(O/"matched_control_dates.csv",index=False)
sd=pd.DataFrame(summary)
if len(sd):
    out=[]
    for (typ,f),g in sd.groupby(["event_type","feature"]):
        x=g.event_value.dropna(); y=g.matched_control_mean.dropna()
        try: p=mannwhitneyu(x,y,alternative="two-sided").pvalue if len(x)>1 and len(y)>1 else np.nan
        except Exception: p=np.nan
        out.append({"event_type":typ,"feature":f,"events":len(g),
                    "event_median":x.median(),"matched_control_median":y.median(),
                    "median_paired_difference":g.difference.median(),
                    "fraction_event_above_control":(g.difference>0).mean(),
                    "mann_whitney_p_unadjusted":p})
    pd.DataFrame(out).to_csv(O/"matched_control_feature_results.csv",index=False)
# D-20 to D-1 trajectory change and monotonic-direction evidence for each actual event.
sn=pd.read_csv(O/"event_snapshots.csv",parse_dates=["signal_date","snapshot_date"])
sn=sn.merge(events[["model","event_type","signal_date","event_id"]],on=["model","event_type","signal_date"],how="inner")
traj_features=["net_volume_share_10d","net_volume_share_20d_slope","up_down_ratio_10d",
"spy_cmf20","spy_mfi14","spy_obv_slope20_norm","spy_ad_slope20_norm",
"qqq_minus_spy_cmf20","qqq_minus_spy_mfi14","qqq_minus_spy_obv_slope20_norm","qqq_minus_spy_ad_slope20_norm"]
piv=sn[sn.sessions_before.isin([20,1])].pivot_table(index=["event_id","model","event_type","signal_date"],columns="sessions_before",values=traj_features,aggfunc="first")
piv.columns=[f"{a}_Dminus{b}" for a,b in piv.columns]
piv=piv.reset_index()
piv.to_csv(O/"event_indicator_trajectory_changes.csv",index=False)
# Group summary with expected direction (positive for bullish transitions, negative for bearish transitions).
bull=["entry_signal","monthly_risk_on","monthly_risk_on_override","QQQ_leadership_entry"]
bear=["exit_signal","monthly_defensive","QQQ_leadership_exit"]
tr=[]
for f in traj_features:
    dcol=f+"_Dminus1"; old=f+"_Dminus20"
    if dcol not in piv or old not in piv: continue
    piv[f+"_delta"]=piv[dcol]-piv[old]
    for typ,g in piv.groupby("event_type"):
        x=g[f+"_delta"].dropna()
        expected=1 if typ in bull else (-1 if typ in bear else 0)
        tr.append({"event_type":typ,"feature":f,"events":len(x),"median_Dminus20_to_Dminus1_change":x.median(),
                   "fraction_in_expected_direction":((x*expected)>0).mean() if expected else np.nan,
                   "expected_direction":"rising" if expected==1 else ("falling" if expected==-1 else "n/a")})
pd.DataFrame(tr).to_csv(O/"event_trajectory_direction_results.csv",index=False)
print(json.dumps({"events":len(events),"matched_pairs":len(match_df),"matched_feature_rows":len(sd),
                  "daily_panel_rows":len(panel),"control_dates_available":int((~blocked).sum())},indent=2))
