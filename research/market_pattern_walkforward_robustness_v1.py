import pandas as pd, numpy as np, json, hashlib
from pathlib import Path
B=Path('/mnt/data/bpbci')
d=pd.read_csv(B/'market_pattern_conditional_persistence_snapshot_ledger_v1.csv')
d=d[(d.stage==5)&(d.horizon_complete==True)].copy()
d['snapshot_date']=pd.to_datetime(d.snapshot_date)
px=pd.read_csv(B/'five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv')
dc='date' if 'date' in px.columns else 'Date'; sc='symbol' if 'symbol' in px.columns else 'ticker'
sessions=pd.DatetimeIndex(pd.to_datetime(px.loc[px[sc]=='SPY',dc]).sort_values().unique())
def maturity(dt):
 i=sessions.searchsorted(dt); return sessions[i+20] if i+20<len(sessions) else pd.NaT
d['maturity_date']=d.snapshot_date.map(maturity)
d=d.sort_values('snapshot_date').reset_index(drop=True)
# fixed conditions, no threshold changes
pos={
 'breadth_both_positive':d.breadth_both_horizons_positive.fillna(False).astype(bool),
 'price_followthrough':d.price_followthrough_positive.fillna(False).astype(bool),
 'breadth_AND_price':d.breadth_both_horizons_positive.fillna(False).astype(bool)&d.price_followthrough_positive.fillna(False).astype(bool),
 'breadth_OR_price':d.breadth_both_horizons_positive.fillna(False).astype(bool)|d.price_followthrough_positive.fillna(False).astype(bool),
}
y=d.lower_low_gt1pct.astype(bool)
rows=[]
for mincohort in [3,5,8]:
 for name,mask in pos.items():
  for polarity in [True,False]:
   preds=[]
   for i,r in d.iterrows():
    prior_idx=[j for j in range(i) if d.loc[j,'maturity_date']<=r.snapshot_date]
    if len(prior_idx)<8: continue
    cohort_idx=[j for j in prior_idx if bool(mask.iloc[j])==polarity]
    if len(cohort_idx)<mincohort: continue
    p=float(y.iloc[cohort_idx].mean()); base=float(y.iloc[prior_idx].mean()); actual=int(y.iloc[i])
    preds.append({'event_id':r.event_id,'condition':name,'polarity':('positive' if polarity else 'negative'),'min_cohort':mincohort,'n_prior':len(prior_idx),'n_cohort':len(cohort_idx),'p':p,'base':base,'y':actual,'brier':(p-actual)**2,'base_brier':(base-actual)**2,'abs':abs(p-actual),'base_abs':abs(base-actual)})
   if preds:
    g=pd.DataFrame(preds)
    rows.append({'min_prior_cohort':mincohort,'condition':name,'polarity':'positive' if polarity else 'negative','n_predictions':len(g),'unique_events':g.event_id.nunique(),'mean_prior_cohort_n':g.n_cohort.mean(),'observed_rate':g.y.mean(),'mean_predicted_risk':g.p.mean(),'brier':g.brier.mean(),'baseline_brier_same_events':g.base_brier.mean(),'brier_improvement':g.base_brier.mean()-g.brier.mean(),'mae':g['abs'].mean(),'baseline_mae_same_events':g.base_abs.mean(),'mae_improvement':g.base_abs.mean()-g['abs'].mean()})
   else: rows.append({'min_prior_cohort':mincohort,'condition':name,'polarity':'positive' if polarity else 'negative','n_predictions':0,'unique_events':0})
s=pd.DataFrame(rows)
s.to_csv(B/'market_pattern_walkforward_robustness_summary_v1.csv',index=False)
# Event influence: baseline cohort= breadth+price positive, min prior cohort 3; calculate metric leave-one-current-event-out from predictions.
# Also one-at-a-time deletion of a prior training event is beyond simple OOS holdout; report cohort sizes and single-event fragility.
lines=['# Market Pattern Walk-Forward Robustness Audit v1','', 'Date: 2026-12-09','', '## Design','', 'Reuses the frozen +5-session snapshot and 20-session lower-low outcome. Only earlier snapshots whose 20-session label matured by the current snapshot date are eligible. Baseline requires 8 prior events. No feature thresholds are refit. The audit raises the minimum prior cohort size from 3 to 5 and 8. Positive and negative sides are evaluated separately for breadth-both-positive, price follow-through, breadth AND price, and breadth OR price. Brier score and MAE are compared with the unconditional prior-event probability on exactly the same current predictions.','',f'Eligible +5 events in source ledger: {len(d)}.','', '## Results','',s.to_markdown(index=False,floatfmt='.3f'),'','## Interpretation','', 'This is a sensitivity audit, not a new model selection exercise. Higher minimum cohort sizes reduce prediction counts and can eliminate the apparently strongest small cohorts. Conditions overlap and are not independent. Brier/MAE comparisons remain noisy because the number of distinct market events is small. This design does not establish a tradable edge, causality, or statistical significance. The current event is never included in its own historical cohort or baseline.','', 'No thresholds or triggers adopted. No Leading Candidate A, QQQ overlay, or frozen investment testing protocol changed.']
(B/'MARKET_PATTERN_WALKFORWARD_ROBUSTNESS_AUDIT_2026-12-09.md').write_text('\n'.join(lines))
manifest={'analysis':'Market Pattern Walk-Forward Robustness Audit v1','date':'2026-12-09','input':'market_pattern_conditional_persistence_snapshot_ledger_v1.csv','stage':5,'outcome_horizon':20,'minimum_prior_events':8,'minimum_prior_cohort_sensitivity':[3,5,8],'conditions':list(pos),'metrics':['Brier','MAE'],'rows':len(s),'files':['MARKET_PATTERN_WALKFORWARD_ROBUSTNESS_AUDIT_2026-12-09.md','market_pattern_walkforward_robustness_v1.py','market_pattern_walkforward_robustness_summary_v1.csv','market_pattern_walkforward_robustness_manifest_v1.json']}
(B/'market_pattern_walkforward_robustness_manifest_v1.json').write_text(json.dumps(manifest,indent=2))
print('events',len(d)); print(s.to_string(index=False))