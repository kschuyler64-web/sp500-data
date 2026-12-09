import pandas as pd, numpy as np, json, hashlib
from pathlib import Path
P=Path('/mnt/data/bpbci')
L=pd.read_csv(P/'market_pattern_recovery_persistence_ledger_v1.csv')
S=pd.read_csv(P/'market_pattern_threshold_sequence_snapshots_v1.csv')
# One row per event/stage; repeated horizon rows carry the same snapshot predictors.
base=L.sort_values('horizon').drop_duplicates(['event_id','stage']).copy()
features=['pct_above_20d_change5','pct_above_50d_change5','pct_above_200d_change5','pct_above_20d_change20','pct_above_50d_change20','pct_above_200d_change20']
base['breadth5_score']=sum((base[c]>0).astype(int) for c in features[:3])
base['breadth20_score']=sum((base[c]>0).astype(int) for c in features[3:])
base['breadth5_majority_positive']=base.breadth5_score>=2
base['breadth20_majority_positive']=base.breadth20_score>=2
base['breadth_both_horizons_positive']=base.breadth5_majority_positive & base.breadth20_majority_positive
base['breadth_both_horizons_negative']=(base.breadth5_score<=1)&(base.breadth20_score<=1)
base['breadth_mixed']=~(base.breadth_both_horizons_positive|base.breadth_both_horizons_negative)
# Merge price-path observables known at snapshot.
S=S[['event_id','stage','above20','above50','above200','ret5','return_since_threshold','upvol_avg3','upvol_change3','verified']]
base=base.merge(S,on=['event_id','stage'],how='left',validate='one_to_one')
base['price_followthrough_positive']=(base['ret5']>0)&(base['return_since_threshold']>0)
base['price_above_20d']=base['above20']>0
base['volume_persistence_positive']=base['upvol_change5']>0
base['volume_persistence_positive20']=base['upvol_change20']>0
# Snapshot cohort comparisons, only complete outcome horizons.
rows=[]
cohorts={
 'all':'all',
 'breadth_5d_majority_positive':'breadth5_majority_positive',
 'breadth_5d_majority_not_positive':'breadth5_not',
 'breadth_20d_majority_positive':'breadth20_majority_positive',
 'breadth_both_horizons_positive':'breadth_both_horizons_positive',
 'breadth_both_horizons_negative':'breadth_both_horizons_negative',
 'breadth_mixed':'breadth_mixed',
 'price_followthrough_positive':'price_followthrough_positive',
 'price_followthrough_not_positive':'price_followthrough_not',
 'above_20d_sma':'price_above_20d',
 'below_or_at_20d_sma':'price_below20',
 'early_thrust':'early_thrust',
 'gradual_no_thrust':'gradual_no_thrust',
}
for stage in [5,10,20]:
 for h in [20,60,120]:
  d=L[(L.stage==stage)&(L.horizon==h)&(L.horizon_complete==True)].copy()
  b=base[base.stage==stage].copy()
  d=d.merge(b[['event_id','stage','breadth5_score','breadth20_score','breadth5_majority_positive','breadth20_majority_positive','breadth_both_horizons_positive','breadth_both_horizons_negative','breadth_mixed','price_followthrough_positive','price_above_20d','volume_persistence_positive','volume_persistence_positive20']],on=['event_id','stage'],how='left',validate='one_to_one')
  d['breadth5_not']=~d.breadth5_majority_positive; d['price_followthrough_not']=~d.price_followthrough_positive; d['price_below20']=~d.price_above_20d
  for name,key in cohorts.items():
   sub=d if key=='all' else d[d[key]==True] if key in d.columns else d[d.cohort==key]
   if len(sub)==0: continue
   rows.append(dict(stage=stage,horizon=h,group=name,snapshots=len(sub),events=sub.event_id.nunique(),raw_lower_low_rate=sub.raw_lower_low.mean(),lower_low_gt1pct_rate=sub.lower_low_gt1pct.mean(),revisit_low_rate=sub.revisit_within1pct_of_low.mean(),sma20_reclaim_rate=sub.reclaim_sma20_5consec.mean(),sma50_reclaim_rate=sub.reclaim_sma50_5consec.mean(),sma200_reclaim_rate=sub.reclaim_sma200_5consec.mean()))
  # verified volume subset, compare positive/negative change, not missing values.
  for name,mask in [('volume_change_positive',d.volume_verified_at_snapshot & (d.volume_persistence_positive==True)),('volume_change_nonpositive',d.volume_verified_at_snapshot & (d.volume_persistence_positive==False))]:
   sub=d[mask]
   if len(sub): rows.append(dict(stage=stage,horizon=h,group=name,snapshots=len(sub),events=sub.event_id.nunique(),raw_lower_low_rate=sub.raw_lower_low.mean(),lower_low_gt1pct_rate=sub.lower_low_gt1pct.mean(),revisit_low_rate=sub.revisit_within1pct_of_low.mean(),sma20_reclaim_rate=sub.reclaim_sma20_5consec.mean(),sma50_reclaim_rate=sub.reclaim_sma50_5consec.mean(),sma200_reclaim_rate=sub.reclaim_sma200_5consec.mean()))
summary=pd.DataFrame(rows)
# Feature ledger, one row per event-stage, for transparent audit.
base.to_csv(P/'market_pattern_conditional_persistence_snapshot_ledger_v1.csv',index=False)
summary.to_csv(P/'market_pattern_conditional_persistence_summary_v1.csv',index=False)
# Quality/sample comparison table
q=[]
for stage in [5,10,20]:
 b=base[base.stage==stage]
 q.append(dict(stage=stage,snapshots=len(b),events=b.event_id.nunique(),verified_volume=int(b.volume_verified_at_snapshot.sum()),early_thrust=int((b.cohort=='early_thrust').sum()),gradual_no_thrust=int((b.cohort=='gradual_no_thrust').sum()),breadth_both_positive=int(b.breadth_both_horizons_positive.sum()),breadth_both_negative=int(b.breadth_both_horizons_negative.sum()),price_followthrough=int(b.price_followthrough_positive.sum())))
pd.DataFrame(q).to_csv(P/'market_pattern_conditional_persistence_sample_audit_v1.csv',index=False)
# report
lines=['# Market Pattern Conditional Persistence Analysis v1','', 'Date: 2026-12-09','', '## Scope and predeclared definitions','', 'Used the existing threshold-anchored snapshots at +5, +10, and +20 sessions after first close at least 5% below the running all-time high. Outcomes are assessed over 20/60/120 subsequent sessions, using only complete horizons. Event-stage is the unit; the same event is not treated as independent across snapshot stages in interpretation.', '', 'Breadth persistence is described without fitting thresholds: a positive score means at least two of the three breadth measures (% above 20-, 50-, and 200-day averages) rose over the preceding 5 or 20 sessions. “Both horizons positive” requires both scores >=2; “both negative” requires both scores <=1. Price follow-through means both 5-session SPY return and return since threshold are positive at snapshot. Volume comparisons are limited to verified-volume snapshots and compare the change in the 3-session advancing-volume share against its value 5 sessions earlier.', '', '## Findings', '']
for stage in [5,10,20]:
 lines.append(f'### Snapshot +{stage} sessions')
 for h in [20,60,120]:
  z=summary[(summary.stage==stage)&(summary.horizon==h)]
  def fmt(g):
   r=z[z.group==g]
   if r.empty:return 'n/a'
   r=r.iloc[0];return f"{int(r.events)} events; >1% lower-low {r.lower_low_gt1pct_rate:.1%}; revisit-low {r.revisit_low_rate:.1%}; 20d-SMA reclaim {r.sma20_reclaim_rate:.1%}"
  lines.append(f'- {h}-session outcome: all {fmt("all")}; breadth both horizons positive {fmt("breadth_both_horizons_positive")}; breadth both horizons negative {fmt("breadth_both_horizons_negative")}; price follow-through positive {fmt("price_followthrough_positive")}.')
 lines.append('')
lines += ['## Interpretation and limitations','', 'This is a descriptive conditional analysis, not a validated predictive model or portfolio backtest. Event-stage cohorts are small and overlap across stages. Breadth states are descriptive groupings, not optimized cutoffs. The “price follow-through” condition is itself price-derived, so it is a price-only comparator rather than independent confirmation. Volume results are restricted to verified coverage and should not be generalized to the full sample. No statistical significance or causal claim is made.', '', 'No BPBCI trigger is adopted. No frozen investment model or testing protocol is changed.', '', '## Files','', '- `market_pattern_conditional_persistence_v1.py`', '- `market_pattern_conditional_persistence_snapshot_ledger_v1.csv`', '- `market_pattern_conditional_persistence_summary_v1.csv`', '- `market_pattern_conditional_persistence_sample_audit_v1.csv`']
(P/'MARKET_PATTERN_CONDITIONAL_PERSISTENCE_ANALYSIS_2026-12-09.md').write_text('\n'.join(lines))
manifest={'analysis':'Market Pattern Conditional Persistence Analysis v1','as_of':'2026-12-09','inputs':['market_pattern_recovery_persistence_ledger_v1.csv','market_pattern_threshold_sequence_snapshots_v1.csv'],'outputs':['MARKET_PATTERN_CONDITIONAL_PERSISTENCE_ANALYSIS_2026-12-09.md','market_pattern_conditional_persistence_snapshot_ledger_v1.csv','market_pattern_conditional_persistence_summary_v1.csv','market_pattern_conditional_persistence_sample_audit_v1.csv'],'definitions':{'breadth_positive':'At least two of % above 20d/50d/200d moving averages have positive change over the relevant 5- or 20-session window','breadth_both_positive':'Breadth positive on both 5- and 20-session windows','breadth_both_negative':'At most one of three breadth measures positive on both windows','price_followthrough':'5-session SPY return >0 and return since threshold >0','volume':'Verified snapshots only; up-volume share change over 5 sessions >0'},'caveats':['descriptive only','small samples','overlapping event stages','no significance claims','no strategy backtest','no model changes']}
(P/'market_pattern_conditional_persistence_manifest_v1.json').write_text(json.dumps(manifest,indent=2))
print('snapshot ledger',base.shape,'summary',summary.shape)
print(pd.DataFrame(q).to_string(index=False))
print('\nkey summary stage +5:')
print(summary[(summary.stage==5)&(summary.horizon==60)][['group','events','lower_low_gt1pct_rate','revisit_low_rate']].to_string(index=False))