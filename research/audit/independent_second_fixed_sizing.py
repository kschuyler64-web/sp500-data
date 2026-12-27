#!/usr/bin/env python3
"""Independent second implementation of Candidate A and fixed QQQ sizing challengers.

Intentionally does not import or call the primary audit engine. Uses pandas
month-end resampling and a bisection-based fee solver as a separate code path.
"""
from __future__ import annotations
import json, hashlib, argparse, math
from pathlib import Path
import numpy as np
import pandas as pd
import exchange_calendars as xc

ASSETS=['SPY','QQQ','XLU','IEF','XLP']
FEE_RATE=0.0005
CAPITAL=100000.0
FIRST_DAY=pd.Timestamp('2007-01-03')
LAST_DAY=pd.Timestamp('2026-12-14')
SPLIT_DAY=pd.Timestamp('2025-12-05')
EVENTS=[('Great Recession','2007-10-09','2009-03-09'),('2015 correction','2015-05-21','2015-08-25'),('2015-16 correction','2015-11-03','2016-02-11'),('2018 volatility shock','2018-01-26','2018-02-08'),('2018 Q4 decline','2018-09-20','2018-12-24'),('COVID decline','2020-02-19','2020-03-23'),('2022 bear market','2022-01-03','2022-10-12'),('2023 correction','2023-07-31','2023-10-27'),('2025 correction','2025-02-19','2025-04-08'),('2026 correction 1','2026-01-27','2026-03-30'),('2026 correction 2','2026-10-06','2026-11-20')]

def read_inputs(price_csv, distribution_csv):
    raw=pd.read_csv(price_csv,parse_dates=['date'])
    raw=raw[raw.ticker.isin(ASSETS)].copy()
    if raw.duplicated(['date','ticker']).any(): raise ValueError('Duplicate price observations')
    def wide(col): return raw.pivot(index='date',columns='ticker',values=col).reindex(columns=ASSETS).sort_index()
    px={k:wide(k) for k in ['open','close','volume']}
    dist=pd.read_csv(distribution_csv,parse_dates=['ex_date','payable_date'])
    dist=dist[(dist.ex_date>=pd.Timestamp('2005-01-01'))&(dist.ex_date<=LAST_DAY)].copy()
    if dist.duplicated(['ticker','ex_date']).any(): raise ValueError('Duplicate distribution event')
    return px,dist

def make_signal_series(close, dist):
    # Construct independent total-return indices from split-adjusted close prices.
    tri=pd.DataFrame(index=close.index,columns=ASSETS,dtype=float)
    for asset in ASSETS:
        events=dist[dist.ticker==asset].set_index('ex_date')['amount_split_adjusted']
        cash=events.reindex(close.index).fillna(0.0)
        series=close[asset].dropna()
        returns=(series+cash.reindex(series.index))/series.shift(1)
        returns.iloc[0]=np.nan
        tri.loc[series.index,asset]=100.0*returns.fillna(1.0).cumprod().values
    return tri

def wilder_rsi_independent(series, length=14):
    vals=series.astype(float).to_numpy(); out=np.full(len(vals),np.nan)
    if len(vals)<=length: return pd.Series(out,index=series.index)
    changes=np.diff(vals); ups=np.maximum(changes,0.0); downs=np.maximum(-changes,0.0)
    avg_up=float(ups[:length].mean()); avg_down=float(downs[:length].mean())
    def rsi(u,d):
        if d==0: return 100.0 if u>0 else 50.0
        return 100.0-(100.0/(1.0+u/d))
    out[length]=rsi(avg_up,avg_down)
    for j in range(length+1,len(vals)):
        k=j-1
        avg_up=((length-1)*avg_up+ups[k])/length
        avg_down=((length-1)*avg_down+downs[k])/length
        out[j]=rsi(avg_up,avg_down)
    return pd.Series(out,index=series.index)

def calendar_month_ends(last_day):
    cal=xc.get_calendar('XNYS',start='1995-01-01',end=(last_day+pd.DateOffset(months=2)).strftime('%Y-%m-%d'))
    sess=pd.DatetimeIndex(cal.sessions)
    if sess.tz is not None: sess=sess.tz_localize(None)
    s=pd.Series(sess,index=sess.to_period('M'))
    return s.groupby(level=0).max()

def create_monthly_decisions(tri):
    last_sessions=calendar_month_ends(LAST_DAY)
    # Resample to month-end then select only months whose final XNYS session exists in the data.
    month_last=tri.resample('ME').last()
    rows=[]
    for period,session in last_sessions.items():
        if session>LAST_DAY or session not in tri.index: continue
        rows.append((period,session))
    mapping=pd.DataFrame(rows,columns=['period','signal_date']).set_index('period')
    monthly=tri.loc[mapping.signal_date.values,ASSETS].copy(); monthly.index=mapping.index
    # Candidate A's base lookback starts at Jan 2007, preserving the frozen 10-month warm-in.
    ratio=(monthly.SPY/monthly.XLU)
    ratio=ratio[ratio.index>=FIRST_DAY.to_period('M')]
    change=ratio/ratio.shift(10)-1.0
    base=change.gt(0).where(change.notna())
    # RSI warm-up begins two years before the first portfolio date.
    rsi_frame=monthly.loc[monthly.index>=pd.Timestamp('2005-01-01').to_period('M'),['SPY','QQQ']]
    rs=rsi_frame.apply(wilder_rsi_independent,axis=0)
    lead=rs.QQQ>rs.SPY
    sessions=pd.DatetimeIndex(xc.get_calendar('XNYS',start='1995-01-01',end=(LAST_DAY+pd.DateOffset(months=2)).strftime('%Y-%m-%d')).sessions)
    if sessions.tz is not None:sessions=sessions.tz_localize(None)
    out=[]
    for p,row in mapping.iterrows():
        if p<FIRST_DAY.to_period('M') or p>LAST_DAY.to_period('M'):continue
        later=sessions[sessions>row.signal_date]
        exec_day=later[0] if len(later) else pd.NaT
        if pd.notna(exec_day) and exec_day>LAST_DAY:exec_day=pd.NaT
        out.append({'month':str(p),'signal_date':row.signal_date,'ratio_10m_change':change.get(p,np.nan),
                    'base_risk_on':base.get(p,pd.NA),'SPY_RSI14':rs.SPY.get(p,np.nan),'QQQ_RSI14':rs.QQQ.get(p,np.nan),
                    'QQQ_leads_SPY':bool(lead.get(p,False)),'execution_date':exec_day})
    return pd.DataFrame(out)

def state_name(w):
    if w is None:return 'INITIAL_SPY'
    q=float(w.get('QQQ',0.0)); sp=float(w.get('SPY',0.0))
    if q==1.0:return 'QQQ_100'
    if q==0.5 and sp==0.5:return 'QQQ_50'
    if q==0.25 and sp==0.75:return 'QQQ_25'
    if sp==1.0:return 'SPY'
    return 'DEFENSIVE_IEF_XLP'

def state_weights(base, qlead, qqq_weight):
    if pd.isna(base):return None
    if not bool(base):return {'SPY':0.0,'QQQ':0.0,'XLU':0.0,'IEF':0.75,'XLP':0.25}
    if bool(qlead) and qqq_weight>0:return {'SPY':1.0-qqq_weight,'QQQ':qqq_weight,'XLU':0.0,'IEF':0.0,'XLP':0.0}
    return {'SPY':1.0,'QQQ':0.0,'XLU':0.0,'IEF':0.0,'XLP':0.0}

def solve_trade_by_bisection(holdings, cash, prices, weights):
    current={a:holdings[a]*prices[a] for a in ASSETS}
    before=sum(current.values())+cash
    lo,hi=0.0,before
    # Solve post-NAV + 5bps * gross buys/sells(post-NAV) = pre-trade NAV.
    for _ in range(120):
        mid=(lo+hi)/2.0
        turnover=sum(abs(weights.get(a,0.0)*mid-current[a]) for a in ASSETS)
        f=mid+FEE_RATE*turnover-before
        if f>0:hi=mid
        else:lo=mid
    post=(lo+hi)/2.0
    changes={a:weights.get(a,0.0)*post-current[a] for a in ASSETS}
    turnover=sum(abs(v) for v in changes.values())
    fee=FEE_RATE*turnover
    newshares={a:weights.get(a,0.0)*post/prices[a] for a in ASSETS}
    cash_after=before-post-fee
    if abs(cash_after)>1e-6: raise AssertionError(f'Cash not zero after target rebalance: {cash_after}')
    return newshares,0.0,changes,turnover,fee,post


def run_synthetic_transition_tests():
    prices={a:100.0 for a in ASSETS}
    targets=[
      ('SPY',{'SPY':1.0}),
      ('QQQ_25',{'SPY':0.75,'QQQ':0.25}),
      ('QQQ_50',{'SPY':0.50,'QQQ':0.50}),
      ('SPY_restore',{'SPY':1.0}),
      ('DEFENSIVE',{'IEF':0.75,'XLP':0.25}),
      ('QQQ_25_reentry',{'SPY':0.75,'QQQ':0.25}),
      ('QQQ_100',{'QQQ':1.0}),
    ]
    holdings={a:0.0 for a in ASSETS}; holdings['SPY']=CAPITAL/prices['SPY']; cash=0.0
    rows=[]
    for name,w in targets:
        full={a:float(w.get(a,0.0)) for a in ASSETS}
        newshares,newcash,changes,turnover,fee,post=solve_trade_by_bisection(holdings,cash,prices,full)
        nav=sum(newshares[a]*prices[a] for a in ASSETS)+newcash
        weights={a:(newshares[a]*prices[a]/nav if nav else 0.0) for a in ASSETS}
        err=max(abs(weights[a]-full[a]) for a in ASSETS)
        assert abs(newcash)<1e-6 and err<1e-10 and abs(nav+fee-(sum(holdings[a]*prices[a] for a in ASSETS)+cash))<1e-6
        rows.append({'transition':name,'turnover':turnover,'fee':fee,'post_nav':nav,'max_weight_error':err,'cash_after':newcash})
        holdings=newshares;cash=newcash
    return {'passed':True,'transitions':rows,'fee_bps_per_side':FEE_RATE*10000}

def simulate_one(px, dist, signals, qqq_weight):
    all_dates=px['close'].index
    dates=all_dates[(all_dates>=FIRST_DAY)&(all_dates<=LAST_DAY)]
    # Reconstruct as-traded XLU prices from split-adjusted source OHLC.
    op=px['open'][ASSETS].copy(); cl=px['close'][ASSETS].copy()
    op.loc[op.index<SPLIT_DAY,'XLU']*=2.0; cl.loc[cl.index<SPLIT_DAY,'XLU']*=2.0
    op=op.loc[dates];cl=cl.loc[dates]
    if op.isna().any().any() or cl.isna().any().any():raise ValueError('Missing common-session execution price')
    schedule={}
    for _,r in signals.iterrows():
        if pd.isna(r.execution_date) or pd.isna(r.base_risk_on):continue
        w=state_weights(r.base_risk_on,r.QQQ_leads_SPY,qqq_weight)
        if w is not None:schedule[pd.Timestamp(r.execution_date)]=w
    holdings={a:0.0 for a in ASSETS};cash=0.0;target={'SPY':1.0,'QQQ':0.0,'XLU':0.0,'IEF':0.0,'XLP':0.0}
    first=dates[0];initial_buy=CAPITAL/(1+FEE_RATE);initial_fee=CAPITAL-initial_buy
    holdings['SPY']=initial_buy/op.loc[first,'SPY']
    fees_paid=initial_fee;state_changes=0;rebalance_events=0
    receivables=[];ex_events={};pay_events={}
    for _,e in dist.iterrows():
        t=e.ticker;ex=pd.Timestamp(e.ex_date);pay=pd.Timestamp(e.payable_date)
        if ex not in dates:continue
        payable_session=next((x for x in dates if x>=pay),None)
        item={'ticker':t,'ex_date':ex,'payable_date':pay,'amount':float(e.amount_as_traded),'paid_session':payable_session,'shares_entitled':0.0,'cash_amount':0.0,'status':'NOT_YET_ACCRUED'}
        ex_events.setdefault(ex,[]).append(item)
        if payable_session is not None:pay_events.setdefault(payable_session,[]).append(item)
    trades=[{'date':first,'event':'INITIAL_PURCHASE','ticker':'SPY','shares_delta':holdings['SPY'],'price':op.loc[first,'SPY'],'notional':initial_buy,'fee':initial_fee}]
    daily=[];distribution_log=[]
    prior_nav=CAPITAL
    for k,day in enumerate(dates):
        fee_rebalance=0.0;fee_reinvest=0.0;div_accrued=0.0;div_paid=0.0
        if day in ex_events:
            for e in ex_events[day]:
                entitled=holdings[e['ticker']] if k>0 else 0.0
                amount=entitled*e['amount'];e['shares_entitled']=entitled;e['cash_amount']=amount;e['status']='ACCRUED'
                receivables.append(e);div_accrued+=amount
                trades.append({'date':day,'event':'DIVIDEND_ACCRUAL','ticker':e['ticker'],'shares_delta':0.0,'price':op.loc[day,e['ticker']],'notional':amount,'fee':0.0})
        overnight=0.0
        if k>0:
            previous=dates[k-1]
            for a in ASSETS:
                prior=float(cl.loc[previous,a])
                if day==SPLIT_DAY and a=='XLU':prior/=2.0
                overnight+=holdings[a]*(op.loc[day,a]-prior)
        if day==SPLIT_DAY:
            old=holdings['XLU'];holdings['XLU']*=2.0
            trades.append({'date':day,'event':'SPLIT','ticker':'XLU','shares_delta':old,'price':op.loc[day,'XLU'],'notional':0.0,'fee':0.0})
        if day in schedule:
            wanted=schedule[day]
            if state_name(wanted)!=state_name(target):
                oldstate=state_name(target);newstate=state_name(wanted)
                holdings,cash,changes,turnover,fee,post=solve_trade_by_bisection(holdings,cash,op.loc[day].to_dict(),wanted)
                fees_paid+=fee;fee_rebalance+=fee;state_changes+=1;rebalance_events+=1;target=wanted
                for a,delta_value in changes.items():
                    if abs(delta_value)>1e-9:
                        sh_delta=delta_value/op.loc[day,a]
                        trades.append({'date':day,'event':'REBALANCE','ticker':a,'shares_delta':sh_delta,'price':op.loc[day,a],'notional':abs(delta_value),'fee':fee*abs(delta_value)/turnover if turnover else 0.0,'note':f'{oldstate}->{newstate}'})
        open_holdings=sum(holdings[a]*op.loc[day,a] for a in ASSETS)
        intraday=sum(holdings[a]*(cl.loc[day,a]-op.loc[day,a]) for a in ASSETS)
        # Cash distributions are reinvested at the payable-date close into the current target.
        if day in pay_events:
            paid_items=[e for e in pay_events[day] if e['status']=='ACCRUED']
            for e in paid_items:
                e['status']='PAID';div_paid+=e['cash_amount'];cash+=e['cash_amount']
            if cash>1e-10:
                spend=cash/(1+FEE_RATE);fee=cash-spend
                for a,w in target.items():
                    if w<=0:continue
                    add=spend*w;sh=add/cl.loc[day,a];holdings[a]+=sh
                    trades.append({'date':day,'event':'DIVIDEND_REINVESTMENT','ticker':a,'shares_delta':sh,'price':cl.loc[day,a],'notional':add,'fee':fee*w})
                fees_paid+=fee;fee_reinvest+=fee;cash=0.0
        outstanding=sum(e['cash_amount'] for e in receivables if e['status']=='ACCRUED')
        nav=sum(holdings[a]*cl.loc[day,a] for a in ASSETS)+cash+outstanding
        bridge=prior_nav+overnight+div_accrued+intraday-fee_rebalance-fee_reinvest
        if k==0:bridge=CAPITAL-initial_fee+intraday-fee_rebalance-fee_reinvest+div_accrued
        residual=nav-bridge
        daily.append({'date':day,'strategy':f'QQQ_{qqq_weight:.0%}' if qqq_weight else 'CANDIDATE_A','target_state':state_name(target),
                      'equity':nav,'daily_return':nav/prior_nav-1.0,'previous_nav':prior_nav,'overnight_pnl':overnight,
                      'intraday_pnl':intraday,'dividends_accrued':div_accrued,'dividends_paid':div_paid,
                      'rebalance_fee_today':fee_rebalance,'reinvestment_fee_today':fee_reinvest,'fees_cumulative':fees_paid,
                      'dividend_receivables':outstanding,'cash':cash,'nav_bridge_residual':residual,
                      **{a+'_shares':holdings[a] for a in ASSETS},
                      **{a+'_weight':holdings[a]*cl.loc[day,a]/nav for a in ASSETS}})
        prior_nav=nav
    daily=pd.DataFrame(daily);daily['drawdown']=daily.equity/daily.equity.cummax()-1.0
    trough_idx=daily.drawdown.idxmin();trough_date=daily.loc[trough_idx,'date'];peak_idx=daily.loc[:trough_idx,'equity'].idxmax();peak_date=daily.loc[peak_idx,'date'];peak_value=daily.loc[peak_idx,'equity']
    recovery=daily[(daily.date>trough_date)&(daily.equity>=peak_value)]
    returns=daily.daily_return.iloc[1:];vol=returns.std(ddof=1)*np.sqrt(252)
    years=(daily.date.iloc[-1]-daily.date.iloc[0]).days/365.25
    gross_buys=sum(x['notional'] for x in trades if x['event'] in ['INITIAL_PURCHASE','DIVIDEND_REINVESTMENT'] or (x['event']=='REBALANCE' and x['shares_delta']>0))
    gross_sells=sum(x['notional'] for x in trades if x['event']=='REBALANCE' and x['shares_delta']<0)
    summary={'strategy':f'Candidate A + {qqq_weight:.0%} QQQ when RSI leads' if qqq_weight else 'Leading Candidate A control',
             'ending_value':float(daily.equity.iloc[-1]),'CAGR':float((daily.equity.iloc[-1]/CAPITAL)**(1/years)-1),
             'max_drawdown':float(daily.drawdown.min()),'max_drawdown_peak_date':str(peak_date.date()),
             'max_drawdown_trough_date':str(trough_date.date()),'max_drawdown_recovery_date':str(recovery.date.iloc[0].date()) if len(recovery) else None,
             'annualized_volatility':float(vol),'Sharpe_rf0':float(returns.mean()/returns.std(ddof=1)*np.sqrt(252)),
             'total_fees':float(fees_paid),'allocation_state_changes':state_changes,'open_rebalance_events':rebalance_events,
             'max_abs_nav_bridge_residual':float(daily.nav_bridge_residual.abs().max()),'nav_bridge_rows_over_1e_6':int((daily.nav_bridge_residual.abs()>1e-6).sum()),
             'average_weights':{a:float(daily[a+'_weight'].mean()) for a in ASSETS}}
    for e in receivables:
        distribution_log.append({k:v for k,v in e.items()})
    return summary,daily,pd.DataFrame(trades),pd.DataFrame(distribution_log)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prices',required=True);ap.add_argument('--distributions',required=True);ap.add_argument('--primary-run',required=True);ap.add_argument('--out',default='independent_second_run')
    a=ap.parse_args();out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    px,dist=read_inputs(a.prices,a.distributions)
    tri=make_signal_series(px['close'],dist)
    signals=create_monthly_decisions(tri)
    signals.to_csv(out/'second_monthly_signals.csv',index=False,float_format='%.15g')
    primary=Path(a.primary_run)
    ref=pd.read_csv(primary/'monthly_signal_ledger.csv',parse_dates=['signal_date','execution_date'])
    chk=signals.merge(ref,on='month',suffixes=('_second','_primary'))
    signal_check={'overlap_months':len(chk),'base_mismatches':int((chk.base_risk_on_second.astype('boolean').fillna(False)!=chk.base_risk_on_primary.astype('boolean').fillna(False)).sum()),
                  'qqq_lead_mismatches':int((chk.QQQ_leads_SPY_second.fillna(False)!=chk.QQQ_leads_SPY_primary.fillna(False)).sum()),
                  'base_missingness_mismatches':int((chk.base_risk_on_second.isna()!=chk.base_risk_on_primary.isna()).sum()),
                  'max_signal_date_diff_days':int((chk.signal_date_second-chk.signal_date_primary).dt.days.abs().max()),
                  'max_execution_date_diff_days':int((chk.execution_date_second-chk.execution_date_primary).dt.days.abs().max()),
                  'max_abs_ratio_10m_difference':float((chk.ratio_10m_change_second-chk.ratio_10m_change_primary).abs().max()),
                  'max_abs_spy_rsi_difference':float((chk.SPY_RSI14_second-chk.SPY_RSI14_primary).abs().max()),
                  'max_abs_qqq_rsi_difference':float((chk.QQQ_RSI14_second-chk.QQQ_RSI14_primary).abs().max())}
    if signal_check['base_mismatches'] or signal_check['base_missingness_mismatches'] or signal_check['qqq_lead_mismatches'] or signal_check['max_signal_date_diff_days'] or signal_check['max_execution_date_diff_days']:
        raise RuntimeError(f'Independent signal implementation mismatch: {signal_check}')
    # Synthetic transition and accounting tests exercise each sizing state independently.
    synthetic=run_synthetic_transition_tests()
    (out/'synthetic_transition_tests.json').write_text(json.dumps(synthetic,indent=2))
    results=[];all_daily=[];all_trades=[];all_dist=[]
    for qqq_weight in [0.0,0.25,0.50,1.0]:
        s,d,t,e=simulate_one(px,dist,signals,qqq_weight)
        internal=f'QQQ_{qqq_weight:.0%}' if qqq_weight else 'CANDIDATE_A'
        t['strategy']=internal;e['strategy']=internal
        results.append(s);all_daily.append(d);all_trades.append(t);all_dist.append(e)
    pd.DataFrame(results).to_json(out/'second_summary.json',orient='records',indent=2)
    daily=pd.concat(all_daily,ignore_index=True);daily.to_csv(out/'second_daily_ledger.csv',index=False,float_format='%.15g')
    trades=pd.concat(all_trades,ignore_index=True);trades.to_csv(out/'second_trade_ledger.csv',index=False,float_format='%.15g')
    pd.concat(all_dist,ignore_index=True).to_csv(out/'second_distribution_ledger.csv',index=False,float_format='%.15g')
    event_rows=[]
    for d in all_daily:
        z=d.set_index('date').sort_index()
        for name,pdte,tdte in EVENTS:
            pdate=pd.Timestamp(pdte);tdate=pd.Timestamp(tdte);w=z.loc[pdate:tdate,'equity']
            event_rows.append({'strategy':d.strategy.iloc[0],'event':name,'peak_date':pdate,'trough_date':tdate,'peak_value':z.loc[pdate,'equity'],'trough_value':z.loc[tdate,'equity'],'peak_to_trough_return':z.loc[tdate,'equity']/z.loc[pdate,'equity']-1.0,'worst_drawdown_within_window':float((w/w.cummax()-1.0).min())})
    second_events=pd.DataFrame(event_rows);second_events.to_csv(out/'second_event_windows.csv',index=False,float_format='%.15g')
    (out/'second_signal_check.json').write_text(json.dumps(signal_check,indent=2))
    # Reconcile independent signals, daily holdings/NAV, transactions and entitlements.
    pday=pd.read_csv(primary/'daily_portfolio_ledger.csv',parse_dates=['date'])
    merged=daily.merge(pday,on=['date','strategy'],suffixes=('_second','_primary'))
    diff=(merged.equity_second-merged.equity_primary).abs()
    daily_fields=['equity','daily_return','overnight_pnl','intraday_pnl','dividends_accrued','dividends_paid','rebalance_fee_today','reinvestment_fee_today','fees_cumulative','dividend_receivables','cash']
    daily_numeric={col:float((merged[col+'_second']-merged[col+'_primary']).abs().max()) for col in daily_fields}
    share_diffs={a:float((merged[a+'_shares_second']-merged[a+'_shares_primary']).abs().max()) for a in ASSETS}
    weight_diffs={a:float((merged[a+'_weight_second']-merged[a+'_weight_primary']).abs().max()) for a in ASSETS}
    ptrade=pd.read_csv(primary/'trade_and_event_ledger.csv',parse_dates=['date'])
    trade_key=['strategy','date','event','ticker']
    trade_cols=trade_key+['shares_delta','price','notional','fee']
    tmerge=trades[trade_cols].merge(ptrade[trade_cols],on=trade_key,how='outer',suffixes=('_second','_primary'),indicator=True)
    trade_missing=int((tmerge._merge!='both').sum())
    trade_numeric={col:float((tmerge[col+'_second']-tmerge[col+'_primary']).abs().max()) for col in ['shares_delta','price','notional','fee']}
    pdis=pd.read_csv(primary/'distribution_entitlement_ledger.csv',parse_dates=['ex_date','pay_date','paid_session'])
    sdis=pd.read_csv(out/'second_distribution_ledger.csv',parse_dates=['ex_date','payable_date','paid_session'])
    dkey=['strategy','ticker','ex_date']
    dmerge=sdis.merge(pdis.rename(columns={'pay_date':'payable_date','entitled_shares':'shares_entitled','receivable':'cash_amount'}),on=dkey,how='outer',suffixes=('_second','_primary'),indicator=True)
    dist_missing=int((dmerge._merge!='both').sum())
    dist_numeric={col:float((dmerge[col+'_second']-dmerge[col+'_primary']).abs().max()) for col in ['amount','shares_entitled','cash_amount']}
    dist_date_mismatches=int((dmerge.paid_session_second.fillna(pd.Timestamp('1900-01-01'))!=dmerge.paid_session_primary.fillna(pd.Timestamp('1900-01-01'))).sum())
    payable_date_mismatches=int((dmerge.payable_date_second.fillna(pd.Timestamp('1900-01-01'))!=dmerge.payable_date_primary.fillna(pd.Timestamp('1900-01-01'))).sum())
    pevents=pd.read_csv(primary/'event_window_returns.csv',parse_dates=['peak_date','trough_date'])
    ekey=['strategy','event','peak_date','trough_date']
    em=second_events.merge(pevents,on=ekey,how='outer',suffixes=('_second','_primary'),indicator=True)
    event_key_mismatches=int((em._merge!='both').sum())
    event_numeric={col:float((em[col+'_second']-em[col+'_primary']).abs().max()) for col in ['peak_value','trough_value','peak_to_trough_return','worst_drawdown_within_window']}
    reconciliation={'daily_rows_compared':len(merged),'max_abs_daily_equity_difference':float(diff.max()),
                    'mean_abs_daily_equity_difference':float(diff.mean()),'daily_numeric_max_abs_differences':daily_numeric,'share_differences_max_abs':share_diffs,
                    'weight_differences_max_abs':weight_diffs,'trade_rows_compared':len(tmerge),'trade_key_mismatches':trade_missing,
                    'trade_numeric_max_abs_differences':trade_numeric,'distribution_rows_compared':len(dmerge),
                    'distribution_key_mismatches':dist_missing,'distribution_numeric_max_abs_differences':dist_numeric,'distribution_paid_session_mismatches':dist_date_mismatches,'distribution_payable_date_mismatches':payable_date_mismatches,
                    'event_window_rows_compared':len(em),'event_window_key_mismatches':event_key_mismatches,'event_window_numeric_max_abs_differences':event_numeric,
                    'strategies':{s:{'max_abs_daily_equity_difference':float(g.equity_second.sub(g.equity_primary).abs().max()),
                                     'terminal_difference':float(g.equity_second.iloc[-1]-g.equity_primary.iloc[-1])} for s,g in merged.groupby('strategy')}}
    (out/'second_reconciliation.json').write_text(json.dumps(reconciliation,indent=2))
    if reconciliation['max_abs_daily_equity_difference']>1e-6 or trade_missing or dist_missing or dist_date_mismatches or payable_date_mismatches or event_key_mismatches:
        raise RuntimeError(f'Independent ledger reconstruction diverges: {reconciliation}')
    if max(share_diffs.values())>1e-7 or max(trade_numeric.values())>1e-7 or max(dist_numeric.values())>1e-7 or max(daily_numeric.values())>1e-6 or max(event_numeric.values())>1e-6 or max(signal_check[k] for k in ['max_abs_ratio_10m_difference','max_abs_spy_rsi_difference','max_abs_qqq_rsi_difference'])>1e-10:
        raise RuntimeError(f'Independent position/transaction/cashflow ledger differs: {reconciliation}')
    print(json.dumps({'signal_check':signal_check,'synthetic_tests':synthetic,'results':results,'reconciliation':reconciliation},indent=2))
if __name__=='__main__':main()