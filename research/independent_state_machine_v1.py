#!/usr/bin/env python3
"""Independent, standalone reconstruction of the 4%/1% + vol20-declining early-entry rules.
Does not import or execute the original parameter-grid engine or its state machine.
Monthly Candidate A / QQQ signals are independently recomputed from adjusted month-end closes.
"""
from pathlib import Path
import pandas as pd, numpy as np, json, hashlib
ROOT=Path(__file__).resolve().parent
PRICE=ROOT/'five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv'
ARCHIVE=ROOT/'tech'/'technical_factor_filter_daily_v1.csv'
OUT=ROOT/'independent_state_machine_v1'
OUT.mkdir(exist_ok=True)
ASSETS=['SPY','QQQ','IEF','XLP']
raw=pd.read_csv(PRICE,parse_dates=['date'])
raw=raw[raw.ticker.isin(['SPY','XLU','QQQ','IEF','XLP'])].copy()
# Separate raw execution/trigger prices from adjusted closes used only for monthly signals.
wide={c:raw.pivot(index='date',columns='ticker',values=c).sort_index() for c in ['open','close','adj_close']}
start,end=pd.Timestamp('2007-01-03'),pd.Timestamp('2026-12-03')
calendar=wide['close'].loc[start:end,ASSETS+['XLU']].dropna().index
rawclose=wide['close'].loc[calendar]
rawopen=wide['open'].loc[calendar]
adjclose=wide['adj_close']

# Independently compute monthly Candidate A signal: SPY/XLU month-end ratio vs 10 completed months prior.
month_px=adjclose[['SPY','XLU']].resample('ME').last().dropna()
# Reproduce the historical engine's explicit sample truncation before computing its 10-month change.
month_px=month_px.loc[month_px.index>=start]
ratio=month_px.SPY/month_px.XLU
ratio_change=ratio/ratio.shift(10)-1
base_signal=ratio_change.gt(0)
base_signal=base_signal.where(ratio_change.notna())

# Independent Wilder RSI implementation on month-end adjusted closes.
def wilder_rsi(series,n=14):
    delta=series.diff(); up=delta.clip(lower=0); down=(-delta).clip(lower=0)
    out=pd.Series(np.nan,index=series.index,dtype=float)
    if len(series)<=n:return out
    ag=float(up.iloc[1:n+1].mean()); al=float(down.iloc[1:n+1].mean())
    def val(g,l):
        if l==0:return 100.0 if g>0 else 50.0
        return 100.0-100.0/(1.0+g/l)
    out.iloc[n]=val(ag,al)
    for j in range(n+1,len(series)):
        ag=((n-1)*ag+float(up.iloc[j]))/n
        al=((n-1)*al+float(down.iloc[j]))/n
        out.iloc[j]=val(ag,al)
    return out
monthly_pair=adjclose[['SPY','QQQ']].resample('ME').last().dropna()
rsi_spy=wilder_rsi(monthly_pair.SPY,14); rsi_qqq=wilder_rsi(monthly_pair.QQQ,14)
qqq_leads=rsi_qqq.gt(rsi_spy).fillna(False)

# Daily completed-close volatility gate; strictly less than the reading 3 completed sessions earlier.
spy=rawclose.SPY.astype(float)
vol20=spy.pct_change().rolling(20).std(ddof=1)*np.sqrt(252)
vol_gate=(vol20<vol20.shift(3)).fillna(False)

# Map month-end decision to the first available daily session after that month end.
base_by_period={d.to_period('M'):v for d,v in base_signal.items()}
qqq_by_period={d.to_period('M'):bool(v) for d,v in qqq_leads.items()}


def weights_for(base_risk_on, qqq_leads_spy, overlay):
    if not base_risk_on:return {'SPY':0.,'QQQ':0.,'IEF':.75,'XLP':.25}
    use_q=overlay and qqq_leads_spy
    return {'SPY':0. if use_q else 1.,'QQQ':1. if use_q else 0.,'IEF':0.,'XLP':0.}


def build(overlay):
    # State labels: MONTHLY_RISK_ON, DEFENSIVE, EARLY_ENTRY_PENDING, EARLY_ACTIVE, EXIT_PENDING.
    state='MONTHLY_RISK_ON'; base_risk_on=True
    current={'SPY':1.,'QQQ':0.,'IEF':0.,'XLP':0.}
    saved_pre_entry=None; early_target=None; entry_fill=None
    attempt_armed=True; running_low=np.inf; rearm_reference=None
    pending_entry=False; pending_exit=False; exit_signal_date=None; exit_signal_close=None
    rows=[]; events=[]
    # Initial holding is 100% SPY. Day 0 is the opening valuation anchor; decisions start after completed close.
    for i,day in enumerate(calendar):
        previous=calendar[i-1] if i else None
        # Monthly regime decision is known at the prior completed month end and executes at today's open.
        if i and day.to_period('M')!=previous.to_period('M'):
            period=previous.to_period('M')
            b=base_by_period.get(period,np.nan)
            if pd.notna(b):
                base_risk_on=bool(b)
                if base_risk_on:
                    current=weights_for(True,qqq_by_period.get(period,False),overlay)
                    # Ordinary monthly risk-on supersedes temporary early-entry state and resets it.
                    if state in ('EARLY_ACTIVE','EARLY_ENTRY_PENDING','EXIT_PENDING'):
                        events.append({'date':day.date().isoformat(),'event':'monthly_risk_on_override'})
                    state='MONTHLY_RISK_ON'; saved_pre_entry=None; early_target=None; entry_fill=None
                    attempt_armed=True; running_low=np.inf; rearm_reference=None
                    pending_entry=False; pending_exit=False; exit_signal_date=None; exit_signal_close=None
                else:
                    # Monthly defensive state changes the holdings only when no early sleeve is active.
                    if state not in ('EARLY_ACTIVE','EXIT_PENDING','EARLY_ENTRY_PENDING'):
                        current={'SPY':0.,'QQQ':0.,'IEF':.75,'XLP':.25}
                        state='DEFENSIVE'
        # Open-time transitions: only signals from a prior completed close are executed here.
        if pending_entry and not base_risk_on and state=='EARLY_ENTRY_PENDING':
            saved_pre_entry=current.copy()
            early_target={k:0.5*v for k,v in saved_pre_entry.items()}
            early_target['SPY']+=0.5
            current=early_target.copy(); entry_fill=float(rawopen.loc[day,'SPY'])
            state='EARLY_ACTIVE'; pending_entry=False
            events.append({'date':day.date().isoformat(),'event':'early_entry','fill':entry_fill,'signal_date':previous.date().isoformat()})
        if pending_exit and state=='EXIT_PENDING':
            # Restore exact pre-entry allocation, not a hard-coded defensive mix.
            current=saved_pre_entry.copy(); state='DEFENSIVE'
            events.append({'date':day.date().isoformat(),'event':'early_exit','fill':float(rawopen.loc[day,'SPY']),
                           'signal_date':exit_signal_date.date().isoformat(),'signal_close':exit_signal_close})
            attempt_armed=False; rearm_reference=float(exit_signal_close); running_low=np.inf
            saved_pre_entry=None; early_target=None; entry_fill=None
            pending_exit=False; exit_signal_date=None; exit_signal_close=None
        # State/target weights at the close of this session.
        rows.append({'date':day,'state':state,'base_risk_on':base_risk_on,**current,
                     'running_low':running_low if np.isfinite(running_low) else np.nan,
                     'entry_fill':entry_fill if entry_fill is not None else np.nan,
                     'vol20_declining_3d':bool(vol_gate.loc[day])})
        # Signals formed only after today's completed close; execute next session open.
        if i==len(calendar)-1: continue
        close_today=float(rawclose.loc[day,'SPY'])
        if not base_risk_on and state=='DEFENSIVE' and not pending_entry and not pending_exit:
            if not attempt_armed:
                if close_today < rearm_reference:
                    running_low=close_today; attempt_armed=True
                    events.append({'date':day.date().isoformat(),'event':'rearmed_new_lower_close','close':close_today})
            if attempt_armed:
                running_low=min(running_low,close_today)
                rebound=close_today>=running_low*1.04
                if rebound and bool(vol_gate.loc[day]):
                    pending_entry=True; state='EARLY_ENTRY_PENDING'
                    events.append({'date':day.date().isoformat(),'event':'entry_signal','close':close_today,'running_low':running_low})
        elif state=='EARLY_ACTIVE' and not pending_exit:
            # Strict buffered reversal: close below 99% of actual entry execution open.
            if close_today < entry_fill*0.99:
                pending_exit=True; state='EXIT_PENDING'; exit_signal_date=day; exit_signal_close=close_today
                events.append({'date':day.date().isoformat(),'event':'exit_signal','close':close_today,'threshold':entry_fill*0.99})
    return pd.DataFrame(rows),pd.DataFrame(events)

for model,overlay in [('A',False),('A+QQQ100',True)]:
    d,e=build(overlay)
    d['model']=model; e['model']=model
    d.to_csv(OUT/f'{model}_independent_daily.csv',index=False,float_format='%.15g')
    e.to_csv(OUT/f'{model}_independent_events.csv',index=False,float_format='%.15g')
    archived=pd.read_csv(ARCHIVE,parse_dates=['date'])
    archived=archived[(archived.model==model)&(archived.entry_threshold_pct==4.0)&(archived.reversal_buffer_pct==1.0)&(archived.technical_filter=='vol20_declining_3d')].sort_values('date').reset_index(drop=True)
    d=d.sort_values('date').reset_index(drop=True)
    report={'model':model,'independent_rows':len(d),'archived_rows':len(archived),'date_match':bool(d.date.equals(archived.date)),
            'weight_diffs':{},'state_counts':d.state.value_counts().to_dict(),'event_counts':e.event.value_counts().to_dict()}
    for asset in ASSETS:
        c=asset+'_weight'
        report['weight_diffs'][c]={'max_abs_diff':float(np.max(np.abs(d[asset].to_numpy()-archived[c].to_numpy()))),
                                   'mismatches_gt_1e-12':int(np.sum(np.abs(d[asset].to_numpy()-archived[c].to_numpy())>1e-12))}
    report['state_match']={'archived_early_sleeve_days':int(((archived.SPY_weight>0)&(archived.IEF_weight>0)).sum()),
                           'independent_early_sleeve_days':int((d.state=='EARLY_ACTIVE').sum())}
    (OUT/f'{model}_comparison.json').write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))
manifest={'method':'independent state machine, no import/exec of original engine','source_price_sha256':hashlib.sha256(PRICE.read_bytes()).hexdigest(),
          'archive_weight_sha256':hashlib.sha256(ARCHIVE.read_bytes()).hexdigest(),'sample_start':str(calendar[0].date()),'sample_end':str(calendar[-1].date()),
          'observations':len(calendar),'volatility_gate':'sample std of 20 daily SPY close returns annualized by sqrt(252), strictly below 3-session lag',
          'early_entry':'4% rebound from running low, with volatility gate; wait while rebound remains true until gate passes',
          'stop':'completed close strictly below 99% of actual entry-session raw SPY open; restore saved pre-entry weights next session open',
          'rearm':'after exit, wait for fresh close below exit-signal close before establishing new running low and rearming',
          'monday_suspension':'OFF','costs_bps_per_traded_side':5,'note':'This file compares target weights only; portfolio accounting is intentionally not recomputed here.'}
(OUT/'manifest.json').write_text(json.dumps(manifest,indent=2))