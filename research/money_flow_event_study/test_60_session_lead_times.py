#!/usr/bin/env python3
"""60-session lead-time extension for the strongest event-centered money-flow candidates."""
from pathlib import Path
import json
import numpy as np
import pandas as pd

O=Path("output")
panel=pd.read_csv(O/"daily_feature_panel.csv",parse_dates=["date"]).set_index("date").sort_index()
ledger=pd.read_csv(O/"event_ledger.csv",parse_dates=["signal_date","execution_date"])
matched=pd.read_csv(O/"state_matched_control_dates.csv",parse_dates=["signal_date","event_panel_date","control_date"])
common=["entry_signal","exit_signal","monthly_defensive","monthly_risk_on","monthly_risk_on_override"]
events=ledger[((ledger.model=="A")&ledger.event_type.isin(common))|
              ((ledger.model=="B")&ledger.event_type.isin(["QQQ_leadership_entry","QQQ_leadership_exit","B_monthly_risk_on_QQQ"]))].drop_duplicates(["model","event_type","signal_date"]).copy()
dates=panel.index
events["panel_date"]=[dates[dates<d][-1] if (dates<d).any() else pd.NaT for d in events.signal_date]
events=events.dropna(subset=["panel_date"]).copy()
# Remove controls whose 60-session lookback is contaminated by any candidate signal.
signal_positions=np.array([dates.searchsorted(d) for d in events.signal_date])
def clean_controls(e):
    m=matched[(matched.model==e.model)&(matched.event_type==e.event_type)&(matched.signal_date==e.signal_date)].copy()
    keep=[]
    for d in m.control_date:
        p=dates.get_loc(pd.Timestamp(d))
        keep.append(not np.any(np.abs(signal_positions-p)<=60))
    return m.loc[keep]
# Fixed thresholds only. These are selected from the 20-session screen, not re-optimized.
specs={
 "constituent_net_volume_share_5d":("net_volume_share_5d",0.0,1,0.0),
 "constituent_TRIN_5d":("trin_sp500_5d",1.0,-1,0.0),
 "constituent_TRIN_10d":("trin_sp500_10d",1.0,-1,0.0),
 "constituent_up_down_ratio_5d":("up_down_ratio_5d",1.0,1,0.0),
 "constituent_adv_dec_ratio_5d":("adv_dec_ratio_5d",1.0,1,0.0),
 "constituent_up_volume_share_5d":("up_volume_share_5d",0.5,1,0.0),
 "constituent_cum_flow_slope20":("cum_net_volume_share_slope20",0.0,1,0.0),
 "SPY_CMF20":("spy_cmf20",0.0,1,0.0),
 "SPY_MFI14":("spy_mfi14",50.0,1,0.0),
 "SPY_OBV_slope20":("spy_obv_slope20_norm",0.0,1,0.0),
 "QQQ_minus_SPY_CMF20":("qqq_minus_spy_cmf20",0.0,1,0.0),
 "QQQ_minus_SPY_MFI14":("qqq_minus_spy_mfi14",0.0,1,0.0),
 "QQQ_minus_SPY_OBV_slope20":("qqq_minus_spy_obv_slope20_norm",0.0,1,0.0),
}
panel["trin_sp500_5d_change5"]=panel.trin_sp500_5d-panel.trin_sp500_5d.shift(5)
panel["trin_sp500_5d_change10"]=panel.trin_sp500_5d-panel.trin_sp500_5d.shift(10)
specs["constituent_TRIN_5d_change5"]=("trin_sp500_5d_change5",0.0,-1,0.0)
specs["constituent_TRIN_5d_change10"]=("trin_sp500_5d_change10",0.0,-1,0.0)
# Trailing percentile ranks for a few leading indicators, fixed 60/40 bands.
for name in ["constituent_net_volume_share_5d","constituent_up_down_ratio_5d",
             "constituent_up_volume_share_5d","QQQ_minus_SPY_CMF20","QQQ_minus_SPY_MFI14"]:
    col,center,pol,thr=specs[name]
    rank=col+"_rank252"
    panel[rank]=panel[col].rolling(252,min_periods=100).rank(pct=True)
    specs[name+"_rank252"]=(rank,0.5,pol,0.10)
def direction(typ):
    return 1 if typ in ["entry_signal","monthly_risk_on","monthly_risk_on_override","QQQ_leadership_entry","B_monthly_risk_on_QQQ"] else -1
def window(date,n=60):
    p=dates.get_loc(date)
    return dates[max(0,p-n+1):p+1]
def run_stats(ok,minimum=3):
    runs=[]; run=0
    for i,v in enumerate(ok):
        run=run+1 if v else 0
        if run>=minimum:runs.append((i-minimum+1,i))
    any_hit=bool(runs)
    first_lead=len(ok)-runs[0][0] if any_hit else np.nan
    latest_lead=len(ok)-runs[-1][1] if any_hit else np.nan
    current=bool(len(ok)>=minimum and np.asarray(ok[-minimum:]).all())
    return any_hit,first_lead,current,latest_lead
def feature_stats(date,typ,spec):
    w=window(date); col,center,pol,threshold=spec
    x=pd.to_numeric(panel.reindex(w)[col],errors="coerce").to_numpy(float)
    score=(x-center)*direction(typ)*pol
    return run_stats(np.isfinite(score)&(score>threshold))
dynamic={
 "SPY_OBV_divergence_20":("spy_obv_div_bull20","spy_obv_div_bear20"),
 "SPY_OBV_divergence_60":("spy_obv_div_bull60","spy_obv_div_bear60"),
 "SPY_AD_divergence_20":("spy_ad_div_bull20","spy_ad_div_bear20"),
 "SPY_AD_divergence_60":("spy_ad_div_bull60","spy_ad_div_bear60"),
 "constituent_cum_flow_divergence_20":("constituent_cum_flow_div_bull20","constituent_cum_flow_div_bear20"),
 "constituent_cum_flow_divergence_60":("constituent_cum_flow_div_bull60","constituent_cum_flow_div_bear60"),
}
def divergence_stats(date,typ,cols):
    col=cols[0] if direction(typ)>0 else cols[1]
    x=panel.reindex(window(date))[col].fillna(False).astype(bool).to_numpy()
    return run_stats(x)
rows=[]
for e in events.itertuples():
    controls=clean_controls(e)
    if controls.empty: continue
    for name,spec in specs.items():
        eh,ef,ec,el=feature_stats(e.panel_date,e.event_type,spec)
        cs=[feature_stats(pd.Timestamp(d),e.event_type,spec) for d in controls.control_date]
        rows.append({"event_type":e.event_type,"indicator":name,"signal_date":e.signal_date,
                     "controls":len(cs),"event_any_3day_rate":eh,
                     "control_any_3day_rate":np.mean([x[0] for x in cs]),
                     "event_current_3day_rate":ec,
                     "control_current_3day_rate":np.mean([x[2] for x in cs]),
                     "current_lift":ec-np.mean([x[2] for x in cs]),
                     "median_first_lead_sessions":ef,
                     "median_latest_run_lead_sessions":el})
    for name,cols in dynamic.items():
        eh,ef,ec,el=divergence_stats(e.panel_date,e.event_type,cols)
        cs=[divergence_stats(pd.Timestamp(d),e.event_type,cols) for d in controls.control_date]
        rows.append({"event_type":e.event_type,"indicator":name,"signal_date":e.signal_date,
                     "controls":len(cs),"event_any_3day_rate":eh,
                     "control_any_3day_rate":np.mean([x[0] for x in cs]),
                     "event_current_3day_rate":ec,
                     "control_current_3day_rate":np.mean([x[2] for x in cs]),
                     "current_lift":ec-np.mean([x[2] for x in cs]),
                     "median_first_lead_sessions":ef,
                     "median_latest_run_lead_sessions":el})
detail=pd.DataFrame(rows)
summary=[]
for (typ,ind),g in detail.groupby(["event_type","indicator"]):
    first=g.median_first_lead_sessions.dropna(); latest=g.median_latest_run_lead_sessions.dropna()
    summary.append({"event_type":typ,"indicator":ind,"events":len(g),"total_control_matches":int(g.controls.sum()),
                    "event_any_3day_rate":g.event_any_3day_rate.mean(),
                    "control_any_3day_rate":g.control_any_3day_rate.mean(),
                    "event_current_3day_rate":g.event_current_3day_rate.mean(),
                    "control_current_3day_rate":g.control_current_3day_rate.mean(),
                    "current_lift":g.current_lift.mean(),
                    "median_first_lead_sessions":first.median() if len(first) else np.nan,
                    "median_latest_run_lead_sessions":latest.median() if len(latest) else np.nan})
pd.DataFrame(summary).to_csv(O/"lead_time_60_session_tests.csv",index=False)
# Prespecified 3-day persistent pairs.
pairs=[
 ("constituent_net_volume_share_5d","net_volume_share_5d",0.0,1,"SPY_CMF20","spy_cmf20",0.0,1),
 ("constituent_net_volume_share_5d","net_volume_share_5d",0.0,1,"SPY_MFI14","spy_mfi14",50.0,1),
 ("constituent_TRIN_5d","trin_sp500_5d",1.0,-1,"SPY_CMF20","spy_cmf20",0.0,1),
 ("constituent_TRIN_5d","trin_sp500_5d",1.0,-1,"SPY_MFI14","spy_mfi14",50.0,1),
 ("constituent_TRIN_5d","trin_sp500_5d",1.0,-1,"QQQ_minus_SPY_CMF20","qqq_minus_spy_cmf20",0.0,1),
 ("constituent_TRIN_5d","trin_sp500_5d",1.0,-1,"QQQ_minus_SPY_MFI14","qqq_minus_spy_mfi14",0.0,1),
 ("constituent_TRIN_5d_change5","trin_sp500_5d_change5",0.0,-1,"SPY_CMF20","spy_cmf20",0.0,1),
 ("constituent_TRIN_5d_change5","trin_sp500_5d_change5",0.0,-1,"SPY_MFI14","spy_mfi14",50.0,1),
 ("constituent_TRIN_5d_change5","trin_sp500_5d_change5",0.0,-1,"QQQ_minus_SPY_CMF20","qqq_minus_spy_cmf20",0.0,1),
 ("constituent_TRIN_5d_change5","trin_sp500_5d_change5",0.0,-1,"QQQ_minus_SPY_MFI14","qqq_minus_spy_mfi14",0.0,1),
 ("QQQ_minus_SPY_CMF20","qqq_minus_spy_cmf20",0.0,1,"QQQ_minus_SPY_MFI14","qqq_minus_spy_mfi14",0.0,1),
]
pr=[]
for e in events.itertuples():
    controls=clean_controls(e)
    if controls.empty: continue
    for a,ca,ta,pa,b,cb,tb,pb in pairs:
        if (a.startswith("QQQ_") or b.startswith("QQQ_")) and not (e.event_type.startswith("QQQ_leadership") or e.event_type=="B_monthly_risk_on_QQQ"):continue
        def stats(d):
            w=window(pd.Timestamp(d))
            xa=pd.to_numeric(panel.reindex(w)[ca],errors="coerce").to_numpy(float)
            xb=pd.to_numeric(panel.reindex(w)[cb],errors="coerce").to_numpy(float)
            ok=np.isfinite(xa)&np.isfinite(xb)&(((xa-ta)*direction(e.event_type)*pa)>0)&(((xb-tb)*direction(e.event_type)*pb)>0)
            return run_stats(ok)
        es=stats(e.panel_date); cs=[stats(d) for d in controls.control_date]
        pr.append({"event_type":e.event_type,"pair":a+" + "+b,"signal_date":e.signal_date,
                   "controls":len(cs),"event_current_3day":es[2],
                   "control_current_3day_rate":np.mean([x[2] for x in cs]),
                   "current_lift":es[2]-np.mean([x[2] for x in cs]),
                   "event_first_lead":es[1],"event_latest_run_lead":es[3]})
ps=pd.DataFrame(pr)
ps.groupby(["event_type","pair"]).agg(events=("event_current_3day","size"),
    event_current_rate=("event_current_3day","mean"),control_current_rate=("control_current_3day_rate","mean"),
    current_lift=("current_lift","mean"),median_first_lead=("event_first_lead","median"),
    median_latest_lead=("event_latest_run_lead","median")).reset_index().to_csv(O/"lead_time_60_session_pair_tests.csv",index=False)
print(json.dumps({"event_indicator_rows":len(detail),"pair_rows":len(ps),
                  "controls_used":int(detail.groupby(["event_type","signal_date"]).controls.first().sum())},indent=2))
