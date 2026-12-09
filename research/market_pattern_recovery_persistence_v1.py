import pandas as pd, numpy as np, json, hashlib, os
from pathlib import Path
P=Path('/mnt/data/bpbci')
snap=pd.read_csv(P/'market_pattern_threshold_sequence_snapshots_v1.csv',parse_dates=['threshold_date','snapshot_date'])
px=pd.read_csv(P/'five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv')
px=px[px.ticker.eq('SPY')].copy(); px['date']=pd.to_datetime(px.date); px=px.sort_values('date').reset_index(drop=True)
px['sma20']=px.adj_close.rolling(20,min_periods=20).mean(); px['sma50']=px.adj_close.rolling(50,min_periods=50).mean(); px['sma200']=px.adj_close.rolling(200,min_periods=200).mean()
px['idx']=np.arange(len(px))
br=pd.read_csv(P/'sp500_breadth_v21.csv'); br['date']=pd.to_datetime(br.date)
# Exact date join; no fill/interpolation.
px=px.merge(br[['date','pct_above_20d','pct_above_50d','pct_above_200d','up_volume_share_observed','volume_signal_status','volume_coverage_directional_active','breadth_200d_status']],on='date',how='left',validate='one_to_one')
px=px.set_index('date',drop=False)
idxmap={d:i for i,d in enumerate(px.date)}
# Cohort classification known at +5 snapshot: early thrust if max close during first 5 sessions after threshold is >=3% above threshold close; else gradual/no-thrust.
events=snap[['event_id','threshold_date']].drop_duplicates().set_index('event_id')
cohort={}
for eid,r in events.iterrows():
    ti=idxmap.get(r.threshold_date)
    if ti is None or ti+5>=len(px): cohort[eid]='unclassified'
    else:
        base=float(px.iloc[ti].adj_close); peak=float(px.iloc[ti+1:ti+6].adj_close.max())
        cohort[eid]='early_thrust' if peak/base-1>=.03 else 'gradual_no_thrust'
rows=[]
for _,s in snap.iterrows():
    si=idxmap.get(s.snapshot_date)
    if si is None: continue
    prior=px.iloc[:si+1]
    pathlow=float(prior.loc[prior.index>=s.threshold_date,'adj_close'].min())
    start=float(px.iloc[si].adj_close)
    # outcomes measured forward from next session; horizons in SPY sessions
    for h in [20,60,120]:
        end=min(si+h,len(px)-1); fut=px.iloc[si+1:end+1]
        complete=(si+h)<len(px)
        if len(fut):
            lower=fut.adj_close.min()<pathlow
            lower_gt1=fut.adj_close.min()<pathlow*.99
            revisit=bool((fut.adj_close<=pathlow*1.01).any())
        else: lower=lower_gt1=revisit=False
        rec={'event_id':s.event_id,'stage':int(s.stage),'threshold_date':s.threshold_date.date().isoformat(),'snapshot_date':s.snapshot_date.date().isoformat(),'horizon':h,'horizon_complete':complete,'cohort':cohort.get(s.event_id,'unclassified'),'snapshot_path_low':pathlow,'snapshot_close':start,'raw_lower_low':bool(lower),'lower_low_gt1pct':bool(lower_gt1),'revisit_within1pct_of_low':bool(revisit)}
        for ma in [20,50,200]:
            key=f'sma{ma}'; hit=False; hitdate=None
            vals=px.iloc[si+1:end+1][['adj_close',key]]
            if len(vals)>=5:
                above=(vals.adj_close>vals[key]).fillna(False).to_numpy()
                for j in range(len(above)-4):
                    if above[j:j+5].all(): hit=True; hitdate=vals.index[j+4].date().isoformat(); break
            rec[f'reclaim_sma{ma}_5consec']=hit if complete else (hit if len(fut) else np.nan)
            rec[f'reclaim_sma{ma}_date']=hitdate
        # breadth deltas exact-date; breadth snapshot and +5/+20 observations from complete calendar
        for b in ['pct_above_20d','pct_above_50d','pct_above_200d']:
            b0=px.iloc[si][b]; b5=px.iloc[min(si+5,len(px)-1)][b]; b20=px.iloc[min(si+20,len(px)-1)][b]
            rec[f'{b}_change5']=b5-b0 if pd.notna(b5) and pd.notna(b0) else np.nan
            rec[f'{b}_change20']=b20-b0 if pd.notna(b20) and pd.notna(b0) else np.nan
        # Volume persistence only for verified coverage at snapshot and subsequent observation.
        vstat=px.iloc[si].volume_signal_status
        rec['volume_verified_at_snapshot']=bool(vstat=='VERIFIED' and pd.notna(px.iloc[si].volume_coverage_directional_active) and px.iloc[si].volume_coverage_directional_active>=.95)
        v5=px.iloc[min(si+5,len(px)-1)].up_volume_share_observed
        v20=px.iloc[min(si+20,len(px)-1)].up_volume_share_observed
        v0=px.iloc[si].up_volume_share_observed
        rec['upvol_change5']=v5-v0 if rec['volume_verified_at_snapshot'] and pd.notna(v5) and pd.notna(v0) else np.nan
        rec['upvol_change20']=v20-v0 if rec['volume_verified_at_snapshot'] and pd.notna(v20) and pd.notna(v0) else np.nan
        rows.append(rec)
ledger=pd.DataFrame(rows)
ledger.to_csv(P/'market_pattern_recovery_persistence_ledger_v1.csv',index=False)
# event-level summary: each event-stage-horizon is one row, but report episode counts; stages repeated across events.
summary=[]
for (stage,h),g in ledger.groupby(['stage','horizon']):
  for cohort_name,gg in [('all',g),('early_thrust',g[g.cohort=='early_thrust']),('gradual_no_thrust',g[g.cohort=='gradual_no_thrust']),('verified_volume',g[g.volume_verified_at_snapshot])]:
    gg=gg[gg.horizon_complete]
    if len(gg)==0: continue
    row={'stage':stage,'horizon':h,'cohort':cohort_name,'snapshots':len(gg),'unique_events':gg.event_id.nunique(),'complete_horizons':int(gg.horizon_complete.sum()),'raw_lower_low_rate':gg.raw_lower_low.mean(),'lower_low_gt1pct_rate':gg.lower_low_gt1pct.mean(),'revisit_low_rate':gg.revisit_within1pct_of_low.mean()}
    for ma in [20,50,200]: row[f'reclaim_sma{ma}_rate']=gg[f'reclaim_sma{ma}_5consec'].mean()
    for b in ['pct_above_20d','pct_above_50d','pct_above_200d']:
      for n in [5,20]:
        x=gg[f'{b}_change{n}'].dropna(); row[f'{b}_change{n}_median']=x.median() if len(x) else np.nan; row[f'{b}_change{n}_positive_share']=(x>0).mean() if len(x) else np.nan; row[f'{b}_change{n}_n']=len(x)
    for n in [5,20]:
      x=gg[f'upvol_change{n}'].dropna(); row[f'upvol_change{n}_median']=x.median() if len(x) else np.nan; row[f'upvol_change{n}_positive_share']=(x>0).mean() if len(x) else np.nan; row[f'upvol_change{n}_n']=len(x)
    summary.append(row)
sumdf=pd.DataFrame(summary); sumdf.to_csv(P/'market_pattern_recovery_persistence_summary_v1.csv',index=False)
# Price-only vs breadth/volume quality groups per stage and horizon
comp=[]
for (stage,h),g in ledger.groupby(['stage','horizon']):
  groups={'all_price_snapshots':g,'breadth_verified':g[g.pct_above_200d_change5.notna()],'volume_verified':g[g.volume_verified_at_snapshot]}
  for name,gg in groups.items():
    comp.append({'stage':stage,'horizon':h,'subset':name,'snapshots':len(gg),'events':gg.event_id.nunique(),'raw_lower_low_rate':gg.raw_lower_low.mean() if len(gg) else np.nan,'lower_low_gt1pct_rate':gg.lower_low_gt1pct.mean() if len(gg) else np.nan,'revisit_low_rate':gg.revisit_within1pct_of_low.mean() if len(gg) else np.nan,'sma20_reclaim_rate':gg.reclaim_sma20_5consec.mean() if len(gg) else np.nan,'sma50_reclaim_rate':gg.reclaim_sma50_5consec.mean() if len(gg) else np.nan,'sma200_reclaim_rate':gg.reclaim_sma200_5consec.mean() if len(gg) else np.nan})
pd.DataFrame(comp).to_csv(P/'market_pattern_recovery_persistence_quality_comparison_v1.csv',index=False)
# manifest + concise report
files=['market_pattern_recovery_persistence_ledger_v1.csv','market_pattern_recovery_persistence_summary_v1.csv','market_pattern_recovery_persistence_quality_comparison_v1.csv','market_pattern_recovery_persistence_v1.py']
manifest={'version':'v1','source_files':['market_pattern_threshold_sequence_snapshots_v1.csv','market_pattern_event_library_v1.csv','sp500_breadth_v21.csv','five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv'],'definitions':{'raw_lower_low':'any subsequent adjusted close below the lowest adjusted close observed from threshold-cross date through snapshot date','lower_low_gt1pct':'any subsequent adjusted close below 99% of that path low','revisit_low':'any subsequent adjusted close within 1% above or below the path low','sustained_reclaim':'five consecutive closes strictly above the corresponding full-calendar trailing SMA','early_thrust':'maximum close during first five sessions after threshold at least 3% above threshold-date close; otherwise gradual_no_thrust','breadth':'exact-date join, no forward fill; changes measured from snapshot to +5/+20 sessions','volume':'only included when snapshot volume status VERIFIED and directional active coverage >=0.95'},'notes':['Horizon outcomes measured over next 20/60/120 SPY sessions; incomplete horizons at data edge flagged.','Snapshots from same event are repeated measures, not independent episodes.','No p-values or strategy returns; descriptive diagnostic only.','SMA and breadth calculations use complete SPY calendar before quality filters.']}
for f in files:
 b=(P/f).read_bytes(); manifest.setdefault('artifacts',{})[f]={'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
(P/'market_pattern_recovery_persistence_manifest_v1.json').write_text(json.dumps(manifest,indent=2))
# report
lines=['# Market Pattern Recovery Persistence and Failure Audit v1','', '## Scope and predeclared definitions','', 'Evaluates observable snapshots at +5, +10 and +20 SPY sessions after first close at least 5% below the running all-time adjusted-close high. This is descriptive event research, not a trading strategy.', '', '- Raw lower low: any subsequent adjusted close below the lowest close observed from threshold date through snapshot date.','- Material lower low: any subsequent close below 99% of that path low (>1% lower).','- Low revisit: any subsequent close within 1% of the path low.','- Sustained SMA reclaim: five consecutive closes strictly above the 20-, 50-, or 200-session SMA, measured within 20/60/120 sessions.','- Early thrust: first five sessions after threshold include a close at least 3% above threshold-date close. Other episodes are gradual/no-thrust.','- Breadth changes: exact-date snapshot to +5/+20 sessions; no fill/interpolation.','- Volume: reported only if snapshot has VERIFIED directional volume and >=95% directional-active coverage.','', '## Data and cautions','', f'Snapshot rows analyzed: {len(ledger)}; unique events: {ledger.event_id.nunique()}. The same event can contribute up to three snapshots, so snapshot counts are not independent episode counts. Horizons truncated by the Dec 3, 2026 data edge are flagged. Early-thrust label uses only information available by +5 sessions and is fixed across that event’s snapshots.', '', 'The 39-event retrospective library supplies event grouping only; future trough/recovery labels are not used as features. SMA calculations use the full SPY trading calendar. Breadth is joined on exact date.', '', '## Key results by stage and horizon','', 'Rates below are descriptive; always inspect sample sizes and unique events.','']
for stage in [5,10,20]:
  lines += [f'### +{stage} sessions','', '| Horizon | Complete events | Complete snapshots | >1% lower-low | Revisit low | 20d SMA reclaim | 50d SMA reclaim | 200d SMA reclaim |','|---:|---:|---:|---:|---:|---:|---:|---:|']
  for h in [20,60,120]:
    g=ledger[(ledger.stage==stage)&(ledger.horizon==h)&(ledger.horizon_complete)]
    if len(g): lines.append(f"| {h} | {g.event_id.nunique()} | {len(g)} | {g.lower_low_gt1pct.mean():.1%} | {g.revisit_within1pct_of_low.mean():.1%} | {g.reclaim_sma20_5consec.mean():.1%} | {g.reclaim_sma50_5consec.mean():.1%} | {g.reclaim_sma200_5consec.mean():.1%} |")
  lines.append('')
lines += ['## Interpretation limits','', 'These results are not evidence of predictive edge or investable performance. The three stages overlap within events; event clustering and small counts limit inference. The thrust split is a descriptive stratification, not a fitted threshold. Volume-verified subsets cover only the later data era. The +20 snapshot cohort has fewer eligible events and can be biased toward longer/delayed recoveries because snapshots are included only while the event remains unrecovered.', '', 'No BPBCI trigger is adopted. No changes are made to Leading Candidate A, its QQQ overlay, or the frozen testing protocol.', '', '## Artifacts','']+[f'- `{f}`' for f in files]+['- `market_pattern_recovery_persistence_manifest_v1.json`']
(P/'MARKET_PATTERN_RECOVERY_PERSISTENCE_AUDIT_2026-12-09.md').write_text('\n'.join(lines))
print('snapshots',len(ledger),'events',ledger.event_id.nunique())
print(sumdf[['stage','horizon','cohort','snapshots','unique_events','lower_low_gt1pct_rate','revisit_low_rate','reclaim_sma20_rate','reclaim_sma50_rate','reclaim_sma200_rate']].to_string(index=False))