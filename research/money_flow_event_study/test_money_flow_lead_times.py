#!/usr/bin/env python3
"""Pre-signal persistence and lead-time tests for isolated flow indicators and a few pairs."""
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
              ((ledger.model=="B")&ledger.event_type.isin(["QQQ_leadership_entry","QQQ_leadership_exit","B_monthly_risk_on_QQQ"]))].copy()
events=events.drop_duplicates(["model","event_type","signal_date"]).reset_index(drop=True)
dates=panel.index
events["panel_date"]=[dates[dates<d][-1] if (dates<d).any() else pd.NaT for d in events.signal_date]
events=events.dropna(subset=["panel_date"]).copy()
# Main level indicators with neutral thresholds. polarity=-1 reverses the expected sign for down-volume share.
base={
 "constituent_net_volume_share_5d":("net_volume_share_5d",0.0,1),
 "constituent_net_volume_share_10d":("net_volume_share_10d",0.0,1),
 "constituent_TRIN_5d":("trin_sp500_5d",1.0,-1),
 "constituent_TRIN_10d":("trin_sp500_10d",1.0,-1),
 "constituent_net_volume_slope20":("net_volume_share_20d_slope",0.0,1),
 "constituent_up_down_ratio_5d":("up_down_ratio_5d",1.0,1),
 "constituent_up_down_ratio_10d":("up_down_ratio_10d",1.0,1),
 "constituent_adv_dec_ratio_5d":("adv_dec_ratio_5d",1.0,1),
 "constituent_adv_dec_ratio_10d":("adv_dec_ratio_10d",1.0,1),
 "constituent_net_advancer_share_5d":("net_advancer_share_5d",0.0,1),
 "constituent_net_advancer_share_10d":("net_advancer_share_10d",0.0,1),
 "constituent_up_volume_share_5d":("up_volume_share_5d",0.5,1),
 "constituent_up_volume_share_10d":("up_volume_share_10d",0.5,1),
 "constituent_down_volume_share_5d":("down_volume_share_5d",0.5,-1),
 "constituent_down_volume_share_10d":("down_volume_share_10d",0.5,-1),
 "constituent_cum_flow_slope20":("cum_net_volume_share_slope20",0.0,1),
 "SPY_CMF20":("spy_cmf20",0.0,1),
 "SPY_MFI14":("spy_mfi14",50.0,1),
 "SPY_OBV_slope20":("spy_obv_slope20_norm",0.0,1),
 "QQQ_minus_SPY_CMF20":("qqq_minus_spy_cmf20",0.0,1),
 "QQQ_minus_SPY_MFI14":("qqq_minus_spy_mfi14",0.0,1),
 "QQQ_minus_SPY_OBV_slope20":("qqq_minus_spy_obv_slope20_norm",0.0,1),
}
specs={}
for name,(col,center,polarity) in base.items():
    specs[name]=(col,center,polarity,0.0)
# Changes over 5 and 10 sessions, with zero as the fixed threshold.
for name in ["constituent_net_volume_share_10d","constituent_up_down_ratio_10d","constituent_TRIN_5d",
             "SPY_CMF20","SPY_MFI14","SPY_OBV_slope20",
             "QQQ_minus_SPY_CMF20","QQQ_minus_SPY_MFI14","QQQ_minus_SPY_OBV_slope20"]:
    col,center,pol=base[name]
    for n in [5,10]:
        new=f"{col}_change{n}"
        if new not in panel: panel[new]=panel[col]-panel[col].shift(n)
        specs[name+f"_change{n}"]=(new,0.0,pol,0.0)
# Trailing 252-session percentile ranks, tested against fixed 60/40 directional bands.
for name,(col,center,polarity) in base.items():
    rank=col+"_rank252"
    panel[rank]=panel[col].rolling(252,min_periods=100).rank(pct=True)
    specs[name+"_rank252"]=(rank,0.5,polarity,0.10)
# Direction-specific divergence flags are tested as a persistent on/off condition.
dynamic={
 "SPY_OBV_divergence_20":("spy_obv_div_bull20","spy_obv_div_bear20"),
 "SPY_OBV_divergence_60":("spy_obv_div_bull60","spy_obv_div_bear60"),
 "SPY_AD_divergence_20":("spy_ad_div_bull20","spy_ad_div_bear20"),
 "SPY_AD_divergence_60":("spy_ad_div_bull60","spy_ad_div_bear60"),
 "constituent_cum_flow_divergence_20":("constituent_cum_flow_div_bull20","constituent_cum_flow_div_bear20"),
 "constituent_cum_flow_divergence_60":("constituent_cum_flow_div_bull60","constituent_cum_flow_div_bear60"),
 "QQQ_OBV_divergence_20":("qqq_obv_div_bull20","qqq_obv_div_bear20"),
 "QQQ_OBV_divergence_60":("qqq_obv_div_bull60","qqq_obv_div_bear60"),
 "QQQ_AD_divergence_20":("qqq_ad_div_bull20","qqq_ad_div_bear20"),
 "QQQ_AD_divergence_60":("qqq_ad_div_bull60","qqq_ad_div_bear60"),
}
bull_types={"entry_signal","monthly_risk_on","monthly_risk_on_override","QQQ_leadership_entry","B_monthly_risk_on_QQQ"}
def direction(typ): return 1 if typ in bull_types else -1
def window(date):
    p=dates.get_loc(date)
    return dates[max(0,p-19):p+1]
def run_stats(ok,minimum=3):
    runs=[]; run=0
    for i,v in enumerate(ok):
        run=run+1 if v else 0
        if run>=minimum: runs.append((i-minimum+1,i))
    any_hit=bool(runs)
    first_lead=(len(ok)-runs[0][0]) if any_hit else np.nan
    latest_lead=(len(ok)-runs[-1][1]) if any_hit else np.nan
    current_hit=bool(len(ok)>=minimum and np.asarray(ok[-minimum:]).all())
    return any_hit,first_lead,current_hit,latest_lead
def persistent_hit(date,typ,spec,minimum=3):
    w=window(date); col,center,pol,threshold=spec
    x=pd.to_numeric(panel.reindex(w)[col],errors="coerce").to_numpy(dtype=float)
    score=(x-center)*direction(typ)*pol
    ok=np.isfinite(score)&(score>threshold)
    return run_stats(ok,minimum)
def divergence_hit(date,typ,cols,minimum=3):
    col=cols[0] if direction(typ)>0 else cols[1]
    x=panel.reindex(window(date))[col].fillna(False).astype(bool).to_numpy()
    return run_stats(x,minimum)
rows=[]
for e in events.itertuples():
    controls=matched[(matched.model==e.model)&(matched.event_type==e.event_type)&(matched.signal_date==e.signal_date)]
    if controls.empty: continue
    for name,spec in specs.items():
        eh,el,ecurrent,elatest=persistent_hit(e.panel_date,e.event_type,spec)
        cr=[]; ccurrent=[]
        for d in controls.control_date:
            h,_,cur,_=persistent_hit(pd.Timestamp(d),e.event_type,spec)
            cr.append(h); ccurrent.append(cur)
        rows.append({"event_type":e.event_type,"indicator":name,"signal_date":e.signal_date,
                     "event_hit":eh,"event_first_lead_sessions":el,"event_current_3day_hit":ecurrent,
                     "event_latest_run_lead_sessions":elatest,"control_hit_rate":np.mean(cr),
                     "control_current_3day_rate":np.mean(ccurrent),"control_n":len(cr)})
    for name,cols in dynamic.items():
        eh,el,ecurrent,elatest=divergence_hit(e.panel_date,e.event_type,cols)
        cr=[]; ccurrent=[]
        for d in controls.control_date:
            h,_,cur,_=divergence_hit(pd.Timestamp(d),e.event_type,cols)
            cr.append(h); ccurrent.append(cur)
        rows.append({"event_type":e.event_type,"indicator":name,"signal_date":e.signal_date,
                     "event_hit":eh,"event_first_lead_sessions":el,"event_current_3day_hit":ecurrent,
                     "event_latest_run_lead_sessions":elatest,"control_hit_rate":np.mean(cr),
                     "control_current_3day_rate":np.mean(ccurrent),"control_n":len(cr)})
detail=pd.DataFrame(rows)
out=[]
for (typ,ind),g in detail.groupby(["event_type","indicator"]):
    first_leads=g.loc[g.event_hit,"event_first_lead_sessions"].dropna()
    latest_leads=g.loc[g.event_hit,"event_latest_run_lead_sessions"].dropna()
    out.append({"event_type":typ,"indicator":ind,"events":len(g),
                "event_any_3day_persistence_rate":g.event_hit.mean(),
                "matched_control_any_3day_persistence_rate":g.control_hit_rate.mean(),
                "any_persistence_lift":g.event_hit.mean()-g.control_hit_rate.mean(),
                "event_current_3day_persistence_rate":g.event_current_3day_hit.mean(),
                "matched_control_current_3day_rate":g.control_current_3day_rate.mean(),
                "current_persistence_lift":g.event_current_3day_hit.mean()-g.control_current_3day_rate.mean(),
                "median_first_lead_sessions":first_leads.median() if len(first_leads) else np.nan,
                "median_latest_run_lead_sessions":latest_leads.median() if len(latest_leads) else np.nan,
                "events_with_any_persistent_hit":int(g.event_hit.sum())})
pd.DataFrame(out).to_csv(O/"lead_time_persistence_tests.csv",index=False)
# Three prespecified confirmation pairs, both conditions required for the same 3-session run.
pair_specs=[
 ("constituent_net_volume_share_10d","net_volume_share_10d",0.0,1,"SPY_CMF20","spy_cmf20",0.0,1),
 ("constituent_net_volume_share_10d","net_volume_share_10d",0.0,1,"SPY_MFI14","spy_mfi14",50.0,1),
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
pairout=[]
for e in events.itertuples():
    controls=matched[(matched.model==e.model)&(matched.event_type==e.event_type)&(matched.signal_date==e.signal_date)]
    if controls.empty: continue
    for a,ca,ta,pa,b,cb,tb,pb in pair_specs:
        if (a.startswith("QQQ_") or b.startswith("QQQ_")) and not (e.event_type.startswith("QQQ_leadership") or e.event_type=="B_monthly_risk_on_QQQ"): continue
        def both_stats(d):
            w=window(pd.Timestamp(d))
            xa=pd.to_numeric(panel.reindex(w)[ca],errors="coerce").to_numpy(dtype=float)
            xb=pd.to_numeric(panel.reindex(w)[cb],errors="coerce").to_numpy(dtype=float)
            sa=(xa-ta)*direction(e.event_type)*pa>0
            sb=(xb-tb)*direction(e.event_type)*pb>0
            ok=np.isfinite(xa)&np.isfinite(xb)&sa&sb
            return run_stats(ok)
        eh,efirst,ecurrent,elatest=both_stats(e.panel_date)
        cs=[both_stats(d) for d in controls.control_date]
        pairout.append({"event_type":e.event_type,"pair":a+" + "+b,"signal_date":e.signal_date,
                        "event_hit":eh,"event_current_3day_hit":ecurrent,
                        "event_latest_run_lead_sessions":elatest,
                        "control_hit_rate":np.mean([x[0] for x in cs]),
                        "control_current_3day_rate":np.mean([x[2] for x in cs]),
                        "control_n":len(controls)})
po=pd.DataFrame(pairout)
summ=[]
for (typ,pair),g in po.groupby(["event_type","pair"]):
    summ.append({"event_type":typ,"pair":pair,"events":len(g),
                 "event_any_3day_confirmation_rate":g.event_hit.mean(),
                 "matched_control_any_3day_confirmation_rate":g.control_hit_rate.mean(),
                 "any_confirmation_lift":g.event_hit.mean()-g.control_hit_rate.mean(),
                 "event_current_3day_confirmation_rate":g.event_current_3day_hit.mean(),
                 "matched_control_current_3day_rate":g.control_current_3day_rate.mean(),
                 "current_confirmation_lift":g.event_current_3day_hit.mean()-g.control_current_3day_rate.mean()})
pd.DataFrame(summ).to_csv(O/"lead_time_confirmation_pair_tests.csv",index=False)
print(json.dumps({"events":len(events),"indicator_tests":len(detail),"pair_tests":len(po)},indent=2))
