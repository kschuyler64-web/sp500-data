import pandas as pd, numpy as np, json, hashlib, os
from pathlib import Path
base=Path('/mnt/data/bpbci')
df=pd.read_csv(base/'market_pattern_conditional_persistence_snapshot_ledger_v1.csv')
df=df[(df.stage==5)&(df.horizon_complete==True)].copy()
df['snapshot_date']=pd.to_datetime(df.snapshot_date)
# outcome horizon is 20 SPY sessions. Recover actual session dates from full SPY daily file.
px=pd.read_csv(base/'five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv')
spy=px[px.symbol=='SPY'].copy() if 'symbol' in px.columns else px[px.ticker=='SPY'].copy()
datecol='date' if 'date' in spy.columns else 'Date'
sessions=pd.DatetimeIndex(pd.to_datetime(spy[datecol]).sort_values().unique())
# Only allow a prior event into the historical baseline if its 20-session outcome was observable before current snapshot.
def outcome_end(d):
    i=sessions.searchsorted(d)
    return sessions[min(i+20,len(sessions)-1)] if i<len(sessions) else pd.NaT
# Each snapshot is at close; +20 session close label is known only after that close.
df['label_maturity_date']=df.snapshot_date.map(outcome_end)
df=df.sort_values('snapshot_date').reset_index(drop=True)
conditions={
 'breadth_both_positive':df.breadth_both_horizons_positive.fillna(False).astype(bool),
 'breadth_both_negative':df.breadth_both_horizons_negative.fillna(False).astype(bool),
 'price_followthrough':df.price_followthrough_positive.fillna(False).astype(bool),
 'breadth_positive_AND_price':(df.breadth_both_horizons_positive.fillna(False).astype(bool)&df.price_followthrough_positive.fillna(False).astype(bool)),
 'breadth_positive_OR_price':(df.breadth_both_horizons_positive.fillna(False).astype(bool)|df.price_followthrough_positive.fillna(False).astype(bool)),
}
rows=[]
for i,r in df.iterrows():
    prior=df[(df.index<i)&(df.label_maturity_date<=r.snapshot_date)]
    if len(prior)<8: continue
    y=prior.lower_low_gt1pct.astype(bool)
    baseline=float(y.mean())
    for name,mask in conditions.items():
        cur=bool(mask.iloc[i])
        trainmask=mask.iloc[prior.index].astype(bool).values
        group=prior.loc[trainmask]
        # current case is only forecastable if it belongs to a cohort with >=3 prior matured examples
        if cur and len(group)>=3:
            p=float(group.lower_low_gt1pct.astype(bool).mean())
            pred_group=name
        elif (not cur):
            # negative complement evaluated separately for each condition
            group=prior.loc[~trainmask]
            if len(group)<3: continue
            p=float(group.lower_low_gt1pct.astype(bool).mean())
            pred_group='not_'+name
        else:
            continue
        rows.append({'event_id':r.event_id,'snapshot_date':r.snapshot_date.date().isoformat(),'condition':pred_group,'current_signal':cur,'prior_matured_n':len(prior),'prior_cohort_n':len(group),'prior_unconditional_rate':baseline,'prior_cohort_rate':p,'actual_lower_low_gt1pct':bool(r.lower_low_gt1pct),'forecast_error_vs_actual':abs(p-float(bool(r.lower_low_gt1pct))),'baseline_error_vs_actual':abs(baseline-float(bool(r.lower_low_gt1pct)))})
wf=pd.DataFrame(rows)
# Aggregate by cohort prediction; compare Brier-like absolute error and calibration. One prediction per event-condition; not independent across conditions.
summary=[]
for cond,g in wf.groupby('condition'):
    summary.append({'condition':cond,'walkforward_predictions':len(g),'mean_prior_events':g.prior_matured_n.mean(),'mean_prior_cohort_n':g.prior_cohort_n.mean(),'mean_predicted_risk':g.prior_cohort_rate.mean(),'observed_failure_rate':g.actual_lower_low_gt1pct.mean(),'mae_cohort_probability':g.forecast_error_vs_actual.mean(),'mae_unconditional_probability':g.baseline_error_vs_actual.mean(),'mae_improvement_vs_baseline':g.baseline_error_vs_actual.mean()-g.forecast_error_vs_actual.mean()})
sumdf=pd.DataFrame(summary).sort_values('mae_improvement_vs_baseline',ascending=False)
wf.to_csv(base/'market_pattern_walkforward_predictions_v1.csv',index=False)
sumdf.to_csv(base/'market_pattern_walkforward_summary_v1.csv',index=False)
# Event eligibility audit and data hash
elig=df[['event_id','snapshot_date','label_maturity_date','lower_low_gt1pct','breadth_both_horizons_positive','breadth_both_horizons_negative','price_followthrough_positive']].copy()
elig['eligible_prior_min8']=df.index>=8
elig.to_csv(base/'market_pattern_walkforward_event_audit_v1.csv',index=False)
lines=['# Market Pattern Walk-Forward Conditional Validation v1','', 'Date: 2026-12-09','', '## Design','', 'Primary stage: +5 SPY sessions after the first observable close at least 5% below the running all-time high. Primary outcome: a subsequent close more than 1% below the lowest close observed through snapshot, within the next 20 SPY sessions. Fixed descriptive cohorts carried forward unchanged from Conditional Persistence v1: both breadth windows positive, both negative, price follow-through positive, and combined breadth/price variants. No thresholds were fitted.','', 'Expanding chronological evaluation: for each event, only earlier +5 snapshots whose 20-session label had matured by the current snapshot date are eligible. Require at least 8 prior matured events for an unconditional baseline and at least 3 prior members in a cohort before issuing that cohort rate. Each current event is scored against both its cohort historical rate and the unconditional prior-event rate. No same-event leakage. This is a descriptive probability calibration exercise, not a tradable backtest.','',f'Eligible current-event predictions: {wf.event_id.nunique() if len(wf) else 0} unique events; {len(wf)} event-condition predictions.','', '## Results','']
if len(sumdf):
    lines.append(sumdf.to_markdown(index=False,floatfmt='.3f'))
else: lines.append('No eligible predictions met the predeclared minimum sample constraints.')
lines += ['', '## Interpretation limits','', 'Small event counts and correlated conditions make this exploratory. The current condition is evaluated against its prior cohort rate; the unconditional rate is the comparator. Absolute error on a single binary outcome is noisy and not a proper standalone validation metric. Multiple condition rows can refer to the same event, so do not treat them as independent. Events are defined retrospectively for outcome grouping, though the threshold and snapshot date are observable. The event set is not a random sample of all market pullbacks. No statistical significance, causal effect, or portfolio value is established.','', 'No BPBCI trigger adopted. No Leading Candidate A, QQQ overlay, or frozen testing protocol changed.','']
(base/'MARKET_PATTERN_WALKFORWARD_VALIDATION_2026-12-09.md').write_text('\n'.join(lines))
manifest={'analysis':'Market Pattern Walk-Forward Conditional Validation v1','date':'2026-12-09','input':'market_pattern_conditional_persistence_snapshot_ledger_v1.csv','primary_stage':5,'outcome_horizon_sessions':20,'minimum_prior_events':8,'minimum_prior_cohort':3,'walkforward_predictions':len(wf),'unique_current_events':int(wf.event_id.nunique()) if len(wf) else 0,'files':['MARKET_PATTERN_WALKFORWARD_VALIDATION_2026-12-09.md','market_pattern_walkforward_validation_v1.py','market_pattern_walkforward_predictions_v1.csv','market_pattern_walkforward_summary_v1.csv','market_pattern_walkforward_event_audit_v1.csv']}
(base/'market_pattern_walkforward_manifest_v1.json').write_text(json.dumps(manifest,indent=2))
print('events',len(df),'predictions',len(wf),'unique',wf.event_id.nunique() if len(wf) else 0)
print(sumdf.to_string(index=False))