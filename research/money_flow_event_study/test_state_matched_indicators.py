#!/usr/bin/env python3
"""Isolated indicator discrimination and small independent confirmation-pair tests."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu
from sklearn.metrics import roc_auc_score

O=Path("output")
panel=pd.read_csv(O/"daily_feature_panel.csv",parse_dates=["date"]).set_index("date").sort_index()
ledger=pd.read_csv(O/"event_ledger.csv",parse_dates=["signal_date","execution_date"])
matched=pd.read_csv(O/"state_matched_control_dates.csv",parse_dates=["signal_date","control_date"])
common=["entry_signal","exit_signal","monthly_defensive","monthly_risk_on","monthly_risk_on_override"]
events=ledger[((ledger.model=="A")&ledger.event_type.isin(common))|
              ((ledger.model=="B")&ledger.event_type.isin(["QQQ_leadership_entry","QQQ_leadership_exit","B_monthly_risk_on_QQQ"]))].copy()
events=events.drop_duplicates(["model","event_type","signal_date"])
dates=panel.index
events["panel_date"]=[dates[dates<d][-1] if (dates<d).any() else pd.NaT for d in events.signal_date]
events=events.dropna(subset=["panel_date"]).copy()
# Independent indicators; no composite is allowed to contain two near-duplicates from the same formula family.
base={
 "constituent_net_volume_10d":("net_volume_share_10d",0.0),
 "constituent_TRIN_5d":("trin_sp500_5d",1.0), "constituent_net_volume_slope":("net_volume_share_20d_slope",0.0),
 "constituent_up_down_volume_5d":("up_down_ratio_5d",1.0),
 "constituent_up_down_volume_10d":("up_down_ratio_10d",1.0),
 "constituent_TRIN_10d":("trin_sp500_10d",1.0),
 "constituent_adv_dec_ratio_5d":("adv_dec_ratio_5d",1.0),
 "constituent_adv_dec_ratio_10d":("adv_dec_ratio_10d",1.0),
 "constituent_net_advancer_share_5d":("net_advancer_share_5d",0.0),
 "constituent_net_advancer_share_10d":("net_advancer_share_10d",0.0),
 "constituent_up_volume_share_5d":("up_volume_share_5d",0.5),
 "constituent_up_volume_share_10d":("up_volume_share_10d",0.5),
 "constituent_down_volume_share_5d":("down_volume_share_5d",0.5),
 "constituent_down_volume_share_10d":("down_volume_share_10d",0.5),
 "constituent_cum_net_volume_slope20":("cum_net_volume_share_slope20",0.0),
 "constituent_net_volume_share_5d":("net_volume_share_5d",0.0),
 "constituent_net_volume_share_10d":("net_volume_share_10d",0.0),
 "SPY_CMF20":("spy_cmf20",0.0),
 "SPY_MFI14":("spy_mfi14",50.0),
 "SPY_OBV_slope20":("spy_obv_slope20_norm",0.0),
 "QQQ_minus_SPY_CMF20":("qqq_minus_spy_cmf20",0.0),
 "QQQ_minus_SPY_MFI14":("qqq_minus_spy_mfi14",0.0),
 "QQQ_minus_SPY_OBV_slope20":("qqq_minus_spy_obv_slope20_norm",0.0),
}
# Add 5-session and 10-session changes, then trailing 252-session ranks.
for name,(col,center) in list(base.items()):
    for n in [5,10]:
        new=f"{col}_change{n}"
        panel[new]=panel[col]-panel[col].shift(n)
        base[name+f"_change{n}"]=(new,0.0)
dynamic={
 "OBV_divergence_20":("spy_obv_div_bull20","spy_obv_div_bear20"),
 "OBV_divergence_60":("spy_obv_div_bull60","spy_obv_div_bear60"),
 "AD_divergence_20":("spy_ad_div_bull20","spy_ad_div_bear20"),
 "AD_divergence_60":("spy_ad_div_bull60","spy_ad_div_bear60"),
 "constituent_cum_flow_divergence_20":("constituent_cum_flow_div_bull20","constituent_cum_flow_div_bear20"),
 "constituent_cum_flow_divergence_60":("constituent_cum_flow_div_bull60","constituent_cum_flow_div_bear60"),
 "QQQ_OBV_divergence_20":("qqq_obv_div_bull20","qqq_obv_div_bear20"),
 "QQQ_OBV_divergence_60":("qqq_obv_div_bull60","qqq_obv_div_bear60"),
 "QQQ_AD_divergence_20":("qqq_ad_div_bull20","qqq_ad_div_bear20"),
 "QQQ_AD_divergence_60":("qqq_ad_div_bull60","qqq_ad_div_bear60"),
}
for name,(col,center) in list(base.items()):
    pct=col+"_rank252"
    panel[pct]=panel[col].rolling(252,min_periods=100).rank(pct=True)
    base[name+"_rank252"]=(pct,0.5)
# Pull event values and matched control mean per event and indicator.
rows=[]
for e in events.itertuples():
    if e.panel_date not in panel.index: continue
    evrow=panel.loc[e.panel_date]
    m=matched[(matched.model==e.model)&(matched.event_type==e.event_type)&(matched.signal_date==e.signal_date)]
    if m.empty: continue
    ctrl_rows=panel.reindex(pd.to_datetime(m.control_date))
    ctrl=ctrl_rows.mean(numeric_only=True)
    direction=1 if e.event_type in ["entry_signal","monthly_risk_on","monthly_risk_on_override","QQQ_leadership_entry","B_monthly_risk_on_QQQ"] else -1
    for name,(col,center) in base.items():
        evv=pd.to_numeric(pd.Series([evrow.get(col)]),errors="coerce").iloc[0]
        cv=pd.to_numeric(ctrl_rows[col],errors="coerce").mean()
        polarity=-1 if ("down_volume_share" in name or "TRIN" in name) else 1
        if pd.notna(evv) and pd.notna(cv):
            rows.append({"model":e.model,"event_type":e.event_type,"signal_date":e.signal_date,
                         "indicator":name,"raw_event":float(evv),"raw_control":float(cv),
                         "oriented_event":float((evv-center)*direction*polarity),
                         "oriented_control":float((cv-center)*direction*polarity),
                         "event_hit":bool((evv-center)*direction*polarity>0)})
    bullish=e.event_type in ["entry_signal","monthly_risk_on","monthly_risk_on_override","QQQ_leadership_entry","B_monthly_risk_on_QQQ"]
    for name,(bull_col,bear_col) in dynamic.items():
        col=bull_col if bullish else bear_col
        evv=pd.to_numeric(pd.Series([evrow.get(col)]),errors="coerce").iloc[0]
        cv=pd.to_numeric(ctrl_rows[col],errors="coerce").mean()
        if pd.notna(evv) and pd.notna(cv):
            rows.append({"model":e.model,"event_type":e.event_type,"signal_date":e.signal_date,
                         "indicator":name,"raw_event":float(evv),"raw_control":float(cv),
                         "oriented_event":float(evv),"oriented_control":float(cv),
                         "event_hit":bool(evv>0.5)})
iso=pd.DataFrame(rows)
out=[]
for (typ,ind),g in iso.groupby(["event_type","indicator"]):
    x=g.oriented_event.astype(float).values; y=g.oriented_control.astype(float).values
    auc=roc_auc_score(np.r_[np.ones(len(x)),np.zeros(len(y))],np.r_[x,y]) if len(x) and len(y) else np.nan
    p=mannwhitneyu(x,y,alternative="two-sided").pvalue if len(x)>1 and len(y)>1 else np.nan
    out.append({"event_type":typ,"indicator":ind,"n_events":len(g),"AUC_expected_direction":auc,
                "event_hit_rate_at_neutral_threshold":g.event_hit.mean(),
                "control_hit_rate_at_neutral_threshold":(g.oriented_control>0).mean(),
                "hit_rate_lift":g.event_hit.mean()-(g.oriented_control>0).mean(),
                "mann_whitney_p_unadjusted":p})
pd.DataFrame(out).to_csv(O/"state_isolated_indicator_tests.csv",index=False)
# Confirmation tests use fixed neutral thresholds, not optimized thresholds.
thresholds={
 "constituent_net_volume_10d":("net_volume_share_10d",0.0),
 "constituent_up_down_volume_10d":("up_down_ratio_10d",1.0),
 "constituent_TRIN_5d":("trin_sp500_5d",1.0),
 "constituent_TRIN_5d_change5":("trin_sp500_5d_change5",0.0),
 "SPY_CMF20":("spy_cmf20",0.0),
 "SPY_MFI14":("spy_mfi14",50.0),
 "SPY_OBV_slope20":("spy_obv_slope20_norm",0.0),

 "QQQ_minus_SPY_CMF20":("qqq_minus_spy_cmf20",0.0),
 "QQQ_minus_SPY_MFI14":("qqq_minus_spy_mfi14",0.0),
}
pairs=[
 ("constituent_net_volume_10d","SPY_CMF20"),
 ("constituent_net_volume_10d","SPY_MFI14"),
 ("constituent_TRIN_5d","SPY_CMF20"),
 ("constituent_TRIN_5d","SPY_MFI14"),
 ("constituent_TRIN_5d","QQQ_minus_SPY_CMF20"),
 ("constituent_TRIN_5d","QQQ_minus_SPY_MFI14"),
 ("constituent_TRIN_5d_change5","SPY_CMF20"),
 ("constituent_TRIN_5d_change5","SPY_MFI14"),
 ("constituent_TRIN_5d_change5","QQQ_minus_SPY_CMF20"),
 ("constituent_TRIN_5d_change5","QQQ_minus_SPY_MFI14"),
 ("constituent_up_down_volume_10d","SPY_OBV_slope20"),
 ("constituent_net_volume_10d","SPY_OBV_slope20"),
 ("SPY_CMF20","SPY_MFI14"),
 ("QQQ_minus_SPY_CMF20","QQQ_minus_SPY_MFI14"),
]
pair_rows=[]
for e in events.itertuples():
    if e.panel_date not in panel.index: continue
    row=panel.loc[e.panel_date]
    m=matched[(matched.model==e.model)&(matched.event_type==e.event_type)&(matched.signal_date==e.signal_date)]
    if m.empty: continue
    ctrl_rows=panel.reindex(pd.to_datetime(m.control_date))
    bullish=e.event_type in ["entry_signal","monthly_risk_on","monthly_risk_on_override","QQQ_leadership_entry"]
    relevant=[p for p in pairs if (not p[0].startswith("QQQ_") and not p[1].startswith("QQQ_")) or e.event_type.startswith("QQQ_leadership") or e.event_type=="B_monthly_risk_on_QQQ"]
    for a,b in relevant:
        def hit(r,key):
            col,cut=thresholds[key]
            val=pd.to_numeric(pd.Series([r.get(col)]),errors="coerce").iloc[0]
            polarity=-1 if "TRIN" in key else 1
            direction=1 if bullish else -1
            return bool((val-cut)*direction*polarity>0)
        ea,eb=hit(row,a),hit(row,b)
        controls_hit=[hit(r,a) and hit(r,b) for _,r in ctrl_rows.iterrows()]
        pair_rows.append({"event_type":e.event_type,"signal_date":e.signal_date,"pair":a+" + "+b,
                          "event_both":ea and eb,"event_a":ea,"event_b":eb,
                          "control_both_rate":np.mean(controls_hit),
                          "control_a_rate":np.mean([hit(r,a) for _,r in ctrl_rows.iterrows()]),
                          "control_b_rate":np.mean([hit(r,b) for _,r in ctrl_rows.iterrows()])})
pr=pd.DataFrame(pair_rows)
out=[]
for (typ,pair),g in pr.groupby(["event_type","pair"]):
    n=len(g); eventboth=g.event_both.mean(); ctrlboth=g.control_both_rate.mean()
    out.append({"event_type":typ,"pair":pair,"n_events":n,"event_confirmation_rate":eventboth,
                "matched_control_confirmation_rate":ctrlboth,"confirmation_lift":eventboth-ctrlboth,
                "indicator_A_event_rate":g.event_a.mean(),"indicator_B_event_rate":g.event_b.mean(),
                "A_control_rate":g.control_a_rate.mean(),"B_control_rate":g.control_b_rate.mean()})
pd.DataFrame(out).to_csv(O/"state_confirmation_pair_tests.csv",index=False)
print(json.dumps({"isolated_rows":len(iso),"pair_rows":len(pr),"events":len(events),"matched_control_rows":len(matched),"matched_events":int(matched.event_id.nunique())},indent=2))
