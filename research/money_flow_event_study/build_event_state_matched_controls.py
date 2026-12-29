#!/usr/bin/env python3
"""Build event-state-matched non-event controls for the settled A/B money-flow study."""
from pathlib import Path
import json
import numpy as np
import pandas as pd

O=Path("output")
I=Path("research/money_flow_event_study/input")
panel=pd.read_csv(O/"daily_feature_panel.csv",parse_dates=["date"]).set_index("date").sort_index()
ledger=pd.read_csv(O/"event_ledger.csv",parse_dates=["signal_date","execution_date"])
raw=pd.read_csv(I/"candidate_A_events.csv",parse_dates=["date","signal_date"])
dates=panel.index
def as_bool(x):
    if pd.isna(x): return None
    if isinstance(x,str): return x.strip().lower() in ("true","1","yes")
    return bool(x)
panel["base_risk_on_bool"]=panel.monthly_base_risk_on.map(as_bool)
panel["qqq_lead_bool"]=panel.monthly_qqq_lead.map(as_bool)
# Canonical signal rows: shared A/B allocation changes once, Candidate B QQQ switches separately.
common=["entry_signal","exit_signal","monthly_defensive","monthly_risk_on","monthly_risk_on_override"]
events=ledger[((ledger.model=="A")&ledger.event_type.isin(common))|
              ((ledger.model=="B")&ledger.event_type.isin(["QQQ_leadership_entry","QQQ_leadership_exit","B_monthly_risk_on_QQQ"]))].copy()
events=events.drop_duplicates(["model","event_type","signal_date"]).reset_index(drop=True)
events["panel_date"]=[dates[dates<d][-1] if (dates<d).any() else pd.NaT for d in events.signal_date]
events=events.dropna(subset=["panel_date"]).copy()
events["event_id"]=np.arange(len(events))
# Exclude controls within 20 sessions of any actual signal or transition.
blocked=np.zeros(len(dates),dtype=bool)
for d in events.signal_date:
    p=dates.searchsorted(d)
    blocked[max(0,p-20):min(len(dates),p+21)]=True
# Reconstruct the defensive/early-entry state from the recorded state-machine events.
raw_by_date={d:g.to_dict("records") for d,g in raw.groupby("date")}
state_rows=[]
armed=False; active=False; running_low=np.nan; entry_fill=np.nan; reversal_ref=np.nan
prev_risk=None; entry_date=None
for d in dates:
    r=panel.loc[d]
    rr=r.get("base_risk_on_bool",None)
    if rr is None:
        state_rows.append({"date":d,"entry_armed":False,"early_entry_active":False,"running_low":np.nan,
                           "entry_fill":np.nan,"entry_age":np.nan,"rebound_pct":np.nan,"drawdown_from_fill":np.nan})
        continue
    risk=bool(rr)
    close=float(r.spy_close) if pd.notna(r.spy_close) else np.nan
    if risk:
        armed=False; active=False; running_low=np.nan; entry_fill=np.nan; reversal_ref=np.nan; entry_date=None
    else:
        if prev_risk is None or prev_risk:
            armed=True; active=False; running_low=close; entry_fill=np.nan; reversal_ref=np.nan; entry_date=None
        if armed and pd.notna(close):
            running_low=close if pd.isna(running_low) else min(running_low,close)
    age=(d-entry_date).days if entry_date is not None else np.nan
    rebound=close/running_low-1 if pd.notna(close) and pd.notna(running_low) and running_low>0 else np.nan
    dd=close/entry_fill-1 if pd.notna(close) and pd.notna(entry_fill) and entry_fill>0 else np.nan
    state_rows.append({"date":d,"entry_armed":armed,"early_entry_active":active,"running_low":running_low,
                       "entry_fill":entry_fill,"entry_age":age,"rebound_pct":rebound,"drawdown_from_fill":dd})
    # Apply the recorded close-triggered state transitions after recording that day's state.
    for ev in raw_by_date.get(d,[]):
        typ=ev["event"]
        if typ=="entry_signal":
            armed=False; active=True; running_low=np.nan; entry_date=d
        elif typ=="early_entry":
            active=True
            if pd.notna(ev.get("fill")): entry_fill=float(ev["fill"])
            if entry_date is None: entry_date=d
        elif typ=="exit_signal":
            active=False; armed=False; reversal_ref=close; entry_fill=np.nan; entry_date=None
        elif typ=="early_exit":
            active=False; armed=False; entry_fill=np.nan; entry_date=None
        elif typ=="rearmed_new_lower_close":
            armed=True; active=False; running_low=close; reversal_ref=np.nan
        elif typ=="monthly_risk_on_override":
            active=False; armed=False; running_low=np.nan; entry_fill=np.nan; entry_date=None
    prev_risk=risk
state=pd.DataFrame(state_rows).set_index("date")
panel=panel.join(state,how="left")
panel["vol_gate_declining"]=panel.spy_realized_vol20 < panel.spy_realized_vol20.shift(3)
panel["trend"]=panel.spy_above_sma200.fillna(False).astype(int)
panel["year_bin"]=(panel.index.year//5)*5
panel["blocked"]=blocked
# Common distance metric used only to select comparable controls, not to score flow.
def choose(pool,event_row,context_cols,n=5):
    pool=pool.copy()
    if pool.empty:return pool
    d=np.zeros(len(pool),dtype=float)
    for col,weight in context_cols:
        evv=event_row.get(col,np.nan)
        sd=panel[col].std()
        if pd.isna(evv) or not np.isfinite(sd) or sd==0: continue
        d += weight*((pd.to_numeric(pool[col],errors="coerce")-evv)/sd)**2
    pool["match_distance"]=d
    return pool.nsmallest(n,"match_distance")
matched=[]
# Entry and reversal event controls are drawn from the same live candidate state.
for e in events.itertuples():
    if e.event_type not in ["entry_signal","exit_signal"]: continue
    er=panel.loc[e.panel_date]
    trend=int(er.trend); yb=(e.panel_date.year//5)*5
    if e.event_type=="entry_signal":
        pool=panel[(~panel.blocked)&panel.entry_armed&(~panel.early_entry_active)&
                   (panel.base_risk_on_bool==False)&
                   (panel.trend==trend)&(panel.vol_gate_declining==bool(er.vol_gate_declining))&
                   (panel.year_bin==yb)].copy()
        if len(pool)<5:
            pool=panel[(~panel.blocked)&panel.entry_armed&(~panel.early_entry_active)&
                       (~panel.monthly_base_risk_on.fillna(True).astype(bool))&
                       (panel.trend==trend)&(panel.vol_gate_declining==bool(er.vol_gate_declining))].copy()
        pool=choose(pool,er,[("rebound_pct",1.0),("spy_realized_vol20",0.5),("spy_close_ret20",0.25)])
    else:
        pool=panel[(~panel.blocked)&panel.early_entry_active&(panel.trend==trend)&(panel.year_bin==yb)].copy()
        if len(pool)<5:
            pool=panel[(~panel.blocked)&panel.early_entry_active&(panel.trend==trend)].copy()
        pool=choose(pool,er,[("drawdown_from_fill",1.0),("entry_age",0.25),("spy_realized_vol20",0.5),("spy_close_ret20",0.25)])
    for d,r in pool.iterrows():
        matched.append({"event_id":e.event_id,"model":e.model,"event_type":e.event_type,
                        "signal_date":e.signal_date,"event_panel_date":e.panel_date,
                        "control_date":d,"control_type":"same_candidate_state",
                        "match_distance":r.match_distance})
# Monthly month-end controls: match the prior regime and proximity to the frozen monthly decision variables.
month_ends=pd.Series(dates,index=dates.to_period("M")).groupby(level=0).max().values
month_pre=[]
for me in month_ends:
    pre=dates[dates<me]
    if len(pre): month_pre.append((pd.Timestamp(me),pre[-1]))
month_pre=pd.DataFrame(month_pre,columns=["control_signal_date","control_date"])
for e in events.itertuples():
    if e.event_type not in ["monthly_defensive","monthly_risk_on","B_monthly_risk_on_QQQ","QQQ_leadership_entry","QQQ_leadership_exit"]: continue
    er=panel.loc[e.panel_date]; trend=int(er.trend); yb=(e.panel_date.year//5)*5
    candidates=month_pre.copy()
    candidates=candidates[~candidates.control_signal_date.apply(lambda d: bool(np.any(np.abs((events.signal_date-d).dt.days.values)<=20)))]
    candidates=candidates[candidates.control_date!=e.panel_date]
    candidates["state"]=candidates.control_date.map(panel.monthly_base_risk_on)
    candidates["lead"]=candidates.control_date.map(panel.monthly_qqq_lead)
    candidates["spread"]=candidates.control_date.map(panel.monthly_qqq_rsi_spread)
    candidates["ratio_mom"]=candidates.control_date.map(panel.monthly_ratio_mom_10m)
    candidates["trend"]=candidates.control_date.map(panel.trend)
    candidates["year_bin"]=candidates.control_date.map(panel.year_bin)
    candidates["blocked"]=candidates.control_date.map(panel.blocked)
    candidates=candidates[(~candidates.blocked.fillna(True))&(candidates.trend==trend)&(candidates.year_bin==yb)].copy()
    if e.event_type in ["monthly_defensive","monthly_risk_on"]:
        prior_state=as_bool(er.monthly_base_risk_on)
        candidates=candidates[candidates.state.map(lambda x: pd.notna(x) and bool(x)==prior_state)]
        pool=panel.reindex(candidates.control_date).copy()
        pool.index=candidates.control_date
        pool=choose(pool,er,[("monthly_ratio_mom_10m",1.0),("spy_realized_vol20",0.5),("spy_close_ret20",0.25)])
        cdates=pool.index
    elif e.event_type=="B_monthly_risk_on_QQQ":
        # Prior month was defensive; match the prior QQQ-lead state and both frozen monthly context variables.
        prior_lead=as_bool(er.monthly_qqq_lead)
        candidates=candidates[(candidates.state==False)&
            (candidates.lead.map(lambda x: pd.notna(x) and bool(x)==prior_lead))]
        pool=panel.reindex(candidates.control_date).copy()
        pool.index=candidates.control_date
        pool=choose(pool,er,[("monthly_ratio_mom_10m",1.0),("monthly_qqq_rsi_spread",1.0),
                             ("spy_realized_vol20",0.5),("spy_close_ret20",0.25)])
        cdates=pool.index
    else:
        prior_lead=as_bool(er.monthly_qqq_lead)
        candidates=candidates[(candidates.state==True)&(candidates.lead.map(lambda x: pd.notna(x) and bool(x)==prior_lead))]
        # Keep the same side of zero in the existing RSI spread and choose the nearest spread.
        spread=float(er.monthly_qqq_rsi_spread) if pd.notna(er.monthly_qqq_rsi_spread) else np.nan
        if pd.notna(spread):
            candidates=candidates[candidates.spread.map(lambda x: pd.notna(x) and np.sign(x)==np.sign(spread))]
        pool=panel.reindex(candidates.control_date).copy()
        pool.index=candidates.control_date
        pool=choose(pool,er,[("monthly_qqq_rsi_spread",1.0),("spy_realized_vol20",0.5),("spy_close_ret20",0.25)])
        cdates=pool.index
    for d in cdates:
        matched.append({"event_id":e.event_id,"model":e.model,"event_type":e.event_type,
                        "signal_date":e.signal_date,"event_panel_date":e.panel_date,
                        "control_date":d,"control_type":"same_monthly_state",
                        "match_distance":float("nan")})
md=pd.DataFrame(matched)
md.to_csv(O/"state_matched_control_dates.csv",index=False)
panel.reset_index(names="date").to_csv(O/"event_state_context_panel.csv",index=False)
print(json.dumps({"events":len(events),"matched_control_rows":len(md),
                  "matched_events":int(md.event_id.nunique()),
                  "counts":md.groupby("event_type").size().reset_index(name="control_rows").to_dict(orient="records")},indent=2,default=str))
