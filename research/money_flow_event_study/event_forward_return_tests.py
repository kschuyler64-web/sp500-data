#!/usr/bin/env python3
"""Forward-return event study for the strongest pre-signal money-flow triggers."""
from pathlib import Path
import json
import numpy as np
import pandas as pd

O=Path("output")
panel=pd.read_csv(O/"daily_feature_panel.csv",parse_dates=["date"]).set_index("date").sort_index()
ledger=pd.read_csv(O/"event_ledger.csv",parse_dates=["signal_date","execution_date"])
matched=pd.read_csv(O/"state_matched_control_dates.csv",parse_dates=["signal_date","event_panel_date","control_date"])
dates=panel.index
# Build daily change features from D-1-known data.
for col,n in [("spy_cmf20",10),("qqq_minus_spy_mfi14",5),("trin_sp500_5d",5)]:
    panel[col+f"_change{n}"]=panel[col]-panel[col].shift(n)
# Canonical event groups: shared A/B allocation changes once; QQQ leadership switches remain B-only.
common=["entry_signal","exit_signal","monthly_defensive","monthly_risk_on"]
events=ledger[((ledger.model=="A")&ledger.event_type.isin(common))|
              ((ledger.model=="B")&ledger.event_type.isin(["QQQ_leadership_entry","QQQ_leadership_exit","B_monthly_risk_on_QQQ"]))].drop_duplicates(["model","event_type","signal_date"]).copy()
events["panel_date"]=[dates[dates<d][-1] if (dates<d).any() else pd.NaT for d in events.signal_date]
events=events.dropna(subset=["panel_date"]).copy()
# Each signal is confirmed by three consecutive closes. Direction is encoded in polarity:
# polarity -1 for TRIN because lower TRIN is bullish and rising TRIN is bearish.
specs=[
 {"name":"A_entry_netvolume_plus_CMF","event_type":"entry_signal","conditions":[("net_volume_share_10d",0.0,1,0.0),("spy_cmf20",0.0,1,0.0)],"return_type":"A_entry"},
 {"name":"A_entry_up_volume_share","event_type":"entry_signal","conditions":[("up_volume_share_5d",0.5,1,0.0)],"return_type":"A_entry"},
 {"name":"A_entry_up_down_ratio","event_type":"entry_signal","conditions":[("up_down_ratio_5d",1.0,1,0.0)],"return_type":"A_entry"},
 {"name":"A_entry_TRIN10","event_type":"entry_signal","conditions":[("trin_sp500_10d",1.0,-1,0.0)],"return_type":"A_entry"},
 {"name":"A_exit_TRIN5_change5","event_type":"exit_signal","conditions":[("trin_sp500_5d_change5",0.0,-1,0.0)],"return_type":"A_exit"},
 {"name":"A_monthly_risk_on_CMF_change10","event_type":"monthly_risk_on","conditions":[("spy_cmf20_change10",0.0,1,0.0)],"return_type":"A_monthly_risk_on"},
 {"name":"A_monthly_risk_on_TRIN10","event_type":"monthly_risk_on","conditions":[("trin_sp500_10d",1.0,-1,0.0)],"return_type":"A_monthly_risk_on"},
 {"name":"A_monthly_risk_on_updown_OBV","event_type":"monthly_risk_on","conditions":[("up_down_ratio_10d",1.0,1,0.0),("spy_obv_slope20_norm",0.0,1,0.0)],"return_type":"A_monthly_risk_on"},
 {"name":"B_monthly_risk_on_QQQ_relative_CMF_MFI","event_type":"B_monthly_risk_on_QQQ","conditions":[("qqq_minus_spy_cmf20",0.0,1,0.0),("qqq_minus_spy_mfi14",0.0,1,0.0)],"return_type":"B_monthly_risk_on_QQQ"},
 {"name":"B_monthly_risk_on_QQQ_TRIN5","event_type":"B_monthly_risk_on_QQQ","conditions":[("trin_sp500_5d",1.0,-1,0.0)],"return_type":"B_monthly_risk_on_QQQ"},
 {"name":"B_monthly_risk_on_QQQ_TRIN5_plus_relative_CMF_MFI","event_type":"B_monthly_risk_on_QQQ","conditions":[("trin_sp500_5d",1.0,-1,0.0),("qqq_minus_spy_cmf20",0.0,1,0.0),("qqq_minus_spy_mfi14",0.0,1,0.0)],"return_type":"B_monthly_risk_on_QQQ"},
 {"name":"B_monthly_risk_on_QQQ_netvolume10","event_type":"B_monthly_risk_on_QQQ","conditions":[("net_volume_share_10d",0.0,1,0.0)],"return_type":"B_monthly_risk_on_QQQ"},
 {"name":"A_monthly_defensive_TRIN5_change5","event_type":"monthly_defensive","conditions":[("trin_sp500_5d_change5",0.0,-1,0.0)],"return_type":"A_monthly_defensive"},
 {"name":"B_QQQ_entry_relative_CMF_MFI","event_type":"QQQ_leadership_entry","conditions":[("qqq_minus_spy_cmf20",0.0,1,0.0),("qqq_minus_spy_mfi14",0.0,1,0.0)],"return_type":"B_QQQ_entry"},
 {"name":"B_QQQ_exit_relative_CMF_MFI","event_type":"QQQ_leadership_exit","conditions":[("qqq_minus_spy_cmf20",0.0,1,0.0),("qqq_minus_spy_mfi14",0.0,1,0.0)],"return_type":"B_QQQ_exit"},
 {"name":"B_QQQ_exit_TRIN_change_plus_relative_MFI","event_type":"QQQ_leadership_exit","conditions":[("trin_sp500_5d_change5",0.0,-1,0.0),("qqq_minus_spy_mfi14",0.0,1,0.0)],"return_type":"B_QQQ_exit"},
]
def direction(typ):
    return 1 if typ in ["entry_signal","monthly_risk_on","B_monthly_risk_on_QQQ","QQQ_leadership_entry"] else -1
def find_persistent_triggers(date,typ,conditions,n=60):
    p=dates.get_loc(pd.Timestamp(date))
    w=dates[max(0,p-n+1):p+1]
    vals=[]
    for col,center,pol,threshold in conditions:
        x=pd.to_numeric(panel.reindex(w)[col],errors="coerce").to_numpy(float)
        score=(x-center)*direction(typ)*pol
        vals.append(np.isfinite(score)&(score>threshold))
    ok=np.logical_and.reduce(vals)
    segments=[]; start=None
    for i,v in enumerate(ok):
        if v and start is None:start=i
        if start is not None and ((not v) or i==len(ok)-1):
            end=i if v and i==len(ok)-1 else i-1
            if end-start+1>=3:segments.append((start,end))
            start=None
    out={}
    for variant,segment in [("first",segments[0] if segments else None),("latest",segments[-1] if segments else None)]:
        if segment is None:
            out[variant]={"triggered":False,"run_start_date":pd.NaT,"confirmation_date":pd.NaT,
                          "execution_date":pd.NaT,"lead_to_anchor_date_sessions":np.nan,"left_censored":False}
            continue
        start,end=segment
        # First variant executes after the first three-session confirmation.
        # Latest variant tests the condition still active at the anchor date.
        confirm=end if variant=="latest" else start+2
        confirm_date=pd.Timestamp(w[confirm])
        exec_pos=dates.get_loc(confirm_date)+1
        exec_date=pd.Timestamp(dates[exec_pos]) if exec_pos<len(dates) else pd.NaT
        out[variant]={"triggered":True,"run_start_date":pd.Timestamp(w[start]),
                      "confirmation_date":confirm_date,"execution_date":exec_date,
                      "lead_to_anchor_date_sessions":int(len(w)-confirm),
                      "left_censored":bool(start==0)}
    return out
def total_return(asset,exec_date,h):
    if pd.isna(exec_date) or exec_date not in dates:return np.nan
    i=dates.get_loc(exec_date); end=i+h-1
    if end>=len(dates):return np.nan
    op=panel.iloc[i].get(asset.lower()+"_adj_open",np.nan)
    cl=panel.iloc[end].get(asset.lower()+"_adj_close",np.nan)
    if pd.isna(op) or pd.isna(cl) or op<=0:return np.nan
    return float(cl/op-1)
def delta_return(return_type,exec_date,h):
    spy=total_return("SPY",exec_date,h)
    qqq=total_return("QQQ",exec_date,h)
    ief=total_return("IEF",exec_date,h)
    xlp=total_return("XLP",exec_date,h)
    if any(pd.isna(x) for x in [spy,ief,xlp]): return {}
    defensive=0.75*ief+0.25*xlp
    if return_type=="A_entry": delta=0.5*(spy-defensive); cost=0.0005
    elif return_type=="A_exit": delta=0.5*(defensive-spy); cost=0.0005
    elif return_type=="A_monthly_risk_on": delta=spy-defensive; cost=0.0010
    elif return_type=="A_monthly_defensive": delta=defensive-spy; cost=0.0010
    elif return_type=="B_monthly_risk_on_QQQ": delta=qqq-defensive if pd.notna(qqq) else np.nan; cost=0.0010
    elif return_type=="B_QQQ_entry": delta=qqq-spy if pd.notna(qqq) else np.nan; cost=0.0010
    elif return_type=="B_QQQ_exit": delta=spy-qqq if pd.notna(qqq) else np.nan; cost=0.0010
    else: delta=np.nan; cost=np.nan
    return {"SPY_return":spy,"QQQ_return":qqq,"IEF_return":ief,"XLP_return":xlp,
            "defensive_75_25_return":defensive,"incremental_return":delta,
            "transition_cost":cost,"incremental_return_after_cost":delta-cost}
details=[]; returns=[]
for spec in specs:
    typ=spec["event_type"]
    group=events[events.event_type==typ]
    for e in group.itertuples():
        control_rows=matched[(matched.model==e.model)&(matched.event_type==typ)&(matched.signal_date==e.signal_date)]
        samples=[("event",pd.Timestamp(e.panel_date),None)]
        samples += [("control",pd.Timestamp(d),pd.Timestamp(d)) for d in control_rows.control_date]
        for sample_type,anchor,control_date in samples:
            triggers=find_persistent_triggers(anchor,typ,spec["conditions"],60)
            for variant,sig in triggers.items():
                base={"model":e.model,"event_type":typ,"signal_name":spec["name"],
                      "trigger_variant":variant,"candidate_signal_date":e.signal_date,
                      "candidate_panel_date":e.panel_date,"sample_type":sample_type,"anchor_date":anchor,
                      "control_date":control_date,**sig}
                details.append(base)
                # A left-censored run began before the 60-session window; retain diagnostics but exclude returns.
                if not sig["triggered"] or sig["left_censored"] or pd.isna(sig["execution_date"]):continue
                for h in [5,10,20]:
                    r=delta_return(spec["return_type"],sig["execution_date"],h)
                    if not r or pd.isna(r.get("incremental_return")):continue
                    returns.append({**base,"horizon_sessions":h,**r})
detail=pd.DataFrame(details)
ret=pd.DataFrame(returns)
detail.to_csv(O/"flow_trigger_forward_return_details.csv",index=False)
ret.to_csv(O/"flow_trigger_forward_returns.csv",index=False)
# Summaries give each event equal weight: average its matched control triggers/returns first.
summ=[]
for (typ,name,variant,h),g in ret.groupby(["event_type","signal_name","trigger_variant","horizon_sessions"]):
    ev=g[g.sample_type=="event"]
    ctl=g[g.sample_type=="control"]
    ctl_by_event=ctl.groupby("candidate_signal_date").incremental_return.mean()
    ev_hit=detail[(detail.event_type==typ)&(detail.signal_name==name)&(detail.trigger_variant==variant)&(detail.sample_type=="event")]
    ctl_hit=detail[(detail.event_type==typ)&(detail.signal_name==name)&(detail.trigger_variant==variant)&(detail.sample_type=="control")]
    ctl_trigger_by_event=ctl_hit.groupby("candidate_signal_date").triggered.mean()
    ctl_nonleft_by_event=(ctl_hit.triggered & (~ctl_hit.left_censored)).groupby(ctl_hit.candidate_signal_date).mean()
    ctl_left_by_event=ctl_hit.groupby("candidate_signal_date").left_censored.mean()
    summ.append({"event_type":typ,"signal_name":name,"trigger_variant":variant,"horizon_sessions":h,
                 "event_trigger_rate":ev_hit.triggered.mean() if len(ev_hit) else np.nan,
                 "matched_control_trigger_rate":ctl_trigger_by_event.mean() if len(ctl_trigger_by_event) else np.nan,
                 "event_non_left_censored_trigger_rate":(ev_hit.triggered & (~ev_hit.left_censored)).mean() if len(ev_hit) else np.nan,
                 "matched_control_non_left_censored_trigger_rate":ctl_nonleft_by_event.mean() if len(ctl_nonleft_by_event) else np.nan,
                 "event_left_censored_rate":ev_hit.left_censored.mean() if len(ev_hit) else np.nan,
                 "matched_control_left_censored_rate":ctl_left_by_event.mean() if len(ctl_left_by_event) else np.nan,
                 "events_with_return":len(ev),"control_events_with_return":len(ctl_by_event),
                 "event_mean_incremental_return":ev.incremental_return.mean(),
                 "event_mean_incremental_return_after_cost":ev.incremental_return_after_cost.mean(),
                 "event_median_incremental_return_after_cost":ev.incremental_return_after_cost.median(),
                 "event_positive_rate_after_cost":(ev.incremental_return_after_cost>0).mean(),
                 "matched_control_mean_incremental_return":ctl_by_event.mean(),
                 "matched_control_mean_incremental_return_after_cost":ctl_by_event.mean()-ev.transition_cost.mean(),
                 "matched_control_positive_rate_after_cost":((ctl_by_event-ev.transition_cost.mean())>0).mean(),
                 "mean_incremental_lift":ev.incremental_return.mean()-ctl_by_event.mean(),
                 "mean_incremental_lift_after_cost":ev.incremental_return_after_cost.mean()-(ctl_by_event.mean()-ev.transition_cost.mean()),
                 "median_lead_to_candidate_signal_sessions":ev.lead_to_anchor_date_sessions.median(),
                 "left_censored_event_rate":ev_hit.left_censored.mean()})
pd.DataFrame(summ).to_csv(O/"flow_trigger_forward_return_summary.csv",index=False)
print(json.dumps({"signal_specs":len(specs),"event_or_control_windows":len(detail),
                  "triggered_windows":int(detail.triggered.sum()),"forward_return_rows":len(ret)},indent=2))
