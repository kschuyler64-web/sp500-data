import pandas as pd, numpy as np, json
from pathlib import Path
B=Path('/mnt/data/bpbci')
snap=pd.read_csv(B/'market_pattern_conditional_persistence_snapshot_ledger_v1.csv')
d=snap[(snap.stage==5)&(snap.horizon_complete==True)].copy().sort_values('snapshot_date').reset_index(drop=True)
px=pd.read_csv(B/'five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv')
spy=px[px.ticker=='SPY'].copy(); spy['date']=pd.to_datetime(spy.date); spy=spy.sort_values('date').reset_index(drop=True)
sessions=pd.DatetimeIndex(spy.date)
# Recompute each path low and next-20-session labels from canonical SPY adjusted closes.
checks=[]
for _,r in d.iterrows():
    td,sd=pd.Timestamp(r.threshold_date),pd.Timestamp(r.snapshot_date)
    low=spy.loc[spy.date.between(td,sd),'adj_close'].min()
    future=spy.loc[spy.date>sd,'adj_close'].head(20)
    checks.append({'event_id':r.event_id,'recalc_path_low':low,'stored_path_low':r.snapshot_path_low,
      'raw_lower_low_recalc':bool((future<low).any()),'raw_lower_low_stored':bool(r.raw_lower_low),
      'lower_low_gt1pct_recalc':bool((future<low*.99).any()),'lower_low_gt1pct_stored':bool(r.lower_low_gt1pct),
      'future_sessions':len(future)})
audit=pd.DataFrame(checks); audit.to_csv(B/'market_pattern_event_label_recalculation_audit_v1.csv',index=False)
# Same-peak overlapping event intervals in the retrospective event library.
ev=pd.read_csv(B/'market_pattern_event_library_v1.csv')
for c in ['peak_date','threshold_cross_date','trough_date','recovery_date']: ev[c]=pd.to_datetime(ev[c])
pairs=[]
for i,a in ev.iterrows():
 for j,b in ev.iterrows():
  if j<=i: continue
  if max(a.peak_date,b.peak_date)<=min(a.recovery_date,b.recovery_date):
   pairs.append({'event_a':a.event_id,'event_b':b.event_id,'peak_date_a':a.peak_date,'peak_date_b':b.peak_date,'recovery_a':a.recovery_date,'recovery_b':b.recovery_date})
pd.DataFrame(pairs).to_csv(B/'market_pattern_overlapping_event_pairs_v1.csv',index=False)
# Walk-forward forecast reconstruction, focal condition breadth-both-positive AND price follow-through.
d['snapshot_date']=pd.to_datetime(d.snapshot_date)
d['maturity_date']=d.snapshot_date.map(lambda dt: sessions[sessions.searchsorted(dt)+20] if sessions.searchsorted(dt)+20<len(sessions) else pd.NaT)
d=d.sort_values('snapshot_date').reset_index(drop=True)
y=d.lower_low_gt1pct.astype(int)
mask=d.breadth_both_horizons_positive.fillna(False).astype(bool)&d.price_followthrough_positive.fillna(False).astype(bool)
def forecast(omit=None):
 rows=[]
 for i,r in d.iterrows():
  if omit==r.event_id: continue
  prior=[j for j in range(i) if d.loc[j,'maturity_date']<=r.snapshot_date and d.loc[j,'event_id']!=omit]
  cohort=[j for j in prior if bool(mask.iloc[j])]
  if len(prior)<8 or len(cohort)<3: continue
  p=float(y.iloc[cohort].mean()); base=float(y.iloc[prior].mean()); actual=int(y.iloc[i])
  rows.append({'event_id':r.event_id,'n_prior':len(prior),'n_cohort':len(cohort),'p':p,'baseline_p':base,'actual':actual,'brier':(p-actual)**2,'baseline_brier':(base-actual)**2})
 return pd.DataFrame(rows)
base=forecast(); infl=[]
for eid in d.event_id:
 g=forecast(eid)
 if len(g): infl.append({'omitted_training_event':eid,'n_predictions':len(g),'condition_brier':g.brier.mean(),'baseline_brier':g.baseline_brier.mean()})
pd.DataFrame(infl).to_csv(B/'market_pattern_leave_one_event_out_influence_v1.csv',index=False)
summary={'n_events':len(d),'path_low_mismatches':int((audit.recalc_path_low-audit.stored_path_low).abs().gt(1e-8).sum()),
 'raw_label_mismatches':int((audit.raw_lower_low_recalc!=audit.raw_lower_low_stored).sum()),
 'gt1_label_mismatches':int((audit.lower_low_gt1pct_recalc!=audit.lower_low_gt1pct_stored).sum()),
 'overlap_pairs':len(pairs),'focal_predictions':len(base),'condition_brier':float(base.brier.mean()),
 'baseline_brier':float(base.baseline_brier.mean()),'leave_one_out_min_brier':float(pd.DataFrame(infl).condition_brier.min()),
 'leave_one_out_max_brier':float(pd.DataFrame(infl).condition_brier.max())}
(B/'market_pattern_event_label_influence_manifest_v1.json').write_text(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2))