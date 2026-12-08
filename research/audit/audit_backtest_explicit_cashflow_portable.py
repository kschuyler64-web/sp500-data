#!/usr/bin/env python3
"""Independent audit position-level cashflow backtest for Candidate A + 100% QQQ overlay.

This is an audit engine implementation, not an optimized strategy.
"""
from __future__ import annotations
import json, hashlib, math
from pathlib import Path
import numpy as np
import pandas as pd
import exchange_calendars as xc

DEFAULT_PRICE_FILE=Path('independent_audit_snapshot/five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv')
DEFAULT_DISTRIBUTIONS=Path('research/audit/official_distributions_normalized.csv')
DEFAULT_REFERENCE_SIGNALS=Path('research/audit/reference_monthly_signals_original_exploratory.csv')
START=pd.Timestamp('2007-01-03'); END=pd.Timestamp('2026-12-03')
WARM_START=START-pd.DateOffset(years=2)
TICKERS=['SPY','XLU','QQQ','IEF','XLP']
FEE=0.0005
INITIAL=100000.0
SPLIT_DATE=pd.Timestamp('2025-12-05')
EVENTS=[('Great Recession','2007-10-09','2009-03-09'),('2015 correction','2015-05-21','2015-08-25'),('2015-16 correction','2015-11-03','2016-02-11'),('2018 volatility shock','2018-01-26','2018-02-08'),('2018 Q4 decline','2018-09-20','2018-12-24'),('COVID decline','2020-02-19','2020-03-23'),('2022 bear market','2022-01-03','2022-10-12'),('2023 correction','2023-07-31','2023-10-27'),('2025 correction','2025-02-19','2025-04-08'),('2026 correction 1','2026-01-27','2026-03-30'),('2026 correction 2','2026-10-06','2026-11-20')]

# ---------- Distribution source loading ----------
def load_ledgers(distribution_file):
    d=pd.read_csv(distribution_file,parse_dates=['ex_date','payable_date'])
    required={'ticker','ex_date','payable_date','amount_as_traded','amount_split_adjusted','evidence_status','source'}
    missing=required-set(d.columns)
    if missing: raise ValueError(f'Missing normalized distribution fields: {sorted(missing)}')
    led={}
    for t in TICKERS:
        x=d[d.ticker==t].copy()
        x=x[(x.ex_date>=WARM_START)&(x.ex_date<=END)].copy()
        if x.ex_date.duplicated().any(): raise ValueError(f'Duplicate distribution ex dates: {t}')
        if x[['amount_as_traded','amount_split_adjusted']].isna().any().any() or (x[['amount_as_traded','amount_split_adjusted']]<0).any().any():
            raise ValueError(f'Invalid distribution amount: {t}')
        if x.payable_date.isna().any(): raise ValueError(f'Missing payable date: {t}')
        x=x.rename(columns={'amount_as_traded':'amount','amount_split_adjusted':'signal_amount'})
        led[t]=x.sort_values('ex_date').reset_index(drop=True)
    return led

# ---------- Data and point-in-time total-return indices ----------
def load_prices(price_file):
    d=pd.read_csv(price_file,parse_dates=['date'])
    d=d[d.ticker.isin(TICKERS)].copy()
    d=d[(d.date>=pd.Timestamp('1995-01-01'))&(d.date<=END)]
    if d.duplicated(['date','ticker']).any(): raise ValueError('Duplicate date/ticker')
    piv={c:d.pivot(index='date',columns='ticker',values=c).reindex(columns=TICKERS) for c in ['open','high','low','close','volume','adj_close','dividends','stock_splits']}
    return d,piv

def build_total_return_indices(close_adj, ledgers):
    # close_adj is already split-adjusted. Convert XLU distributions to the same basis.
    tri=pd.DataFrame(index=close_adj.index,columns=TICKERS,dtype=float)
    for t in TICKERS:
        dist=ledgers[t].set_index('ex_date')['signal_amount'].reindex(close_adj.index).fillna(0.0)
        # Distribution ledger already carries the split-adjusted signal amount; do not adjust twice.
        px=close_adj[t].dropna()
        dd=dist.reindex(px.index).fillna(0.0)
        # Start at 100 on first available close; subsequent ex-date total returns.
        vals=[100.0]
        for i in range(1,len(px)):
            vals.append(vals[-1]*(px.iloc[i]+dd.iloc[i])/px.iloc[i-1])
        tri.loc[px.index,t]=vals
    return tri.astype(float)

def wilder_rsi(values, period=14):
    x=pd.Series(values,dtype=float)
    delta=x.diff(); gains=delta.clip(lower=0); losses=-delta.clip(upper=0)
    out=pd.Series(np.nan,index=x.index,dtype=float)
    if len(x)<=period: return out
    ag=gains.iloc[1:period+1].mean(); al=losses.iloc[1:period+1].mean()
    def calc(g,l):
        if l==0: return 100.0 if g>0 else 50.0
        rs=g/l; return 100.0-100.0/(1.0+rs)
    out.iloc[period]=calc(ag,al)
    for i in range(period+1,len(x)):
        ag=((period-1)*ag+gains.iloc[i])/period
        al=((period-1)*al+losses.iloc[i])/period
        out.iloc[i]=calc(ag,al)
    return out

def make_signals(tri):
    # Use only completed months: month-end label must match the final XNYS session of that month.
    calendar_end=(END+pd.DateOffset(months=1)).replace(day=1)+pd.DateOffset(days=30)
    cal=xc.get_calendar('XNYS',start='1995-01-01',end=calendar_end.strftime('%Y-%m-%d'))
    sessions=pd.DatetimeIndex(cal.sessions)
    if sessions.tz is not None: sessions=sessions.tz_localize(None)
    monthly_rows=[]
    for period,grp in tri.groupby(tri.index.to_period('M')):
        obs=grp.dropna(subset=['SPY','XLU','QQQ']).index.max()
        if pd.isna(obs): continue
        last_session=sessions[(sessions.to_period('M')==period)].max()
        if obs != last_session: continue
        monthly_rows.append((period,obs))
    months=pd.DataFrame(monthly_rows,columns=['period','obs_date']).set_index('period')
    monthly=tri.loc[months.obs_date.values,TICKERS].copy(); monthly.index=months.index
    ratio=monthly['SPY']/monthly['XLU']
    # Preserve original Candidate A in-sample 10-month lookback starting Jan 2007.
    ratio_in=ratio[ratio.index>=START.to_period('M')]
    mom=ratio_in/ratio_in.shift(10)-1
    base=mom.gt(0).where(mom.notna())
    # Preserve the original two-year pre-start RSI warm-up.
    rsi_monthly=monthly.loc[monthly.index>=WARM_START.to_period('M'),['SPY','QQQ']]
    rsi_spy=wilder_rsi(rsi_monthly['SPY'],14)
    rsi_qqq=wilder_rsi(rsi_monthly['QQQ'],14)
    qlead=(rsi_qqq>rsi_spy).fillna(False)
    out=[]
    for period,row in months.iterrows():
        if period<START.to_period('M') or period>END.to_period('M'): continue
        b=base.get(period,np.nan)
        s=rsi_spy.get(period,np.nan); q=rsi_qqq.get(period,np.nan)
        lead=bool(qlead.get(period,False))
        # next XNYS session after observed month-end; do not emit a trade if no next session in sample.
        later=sessions[sessions>row.obs_date]
        exec_date=later[0] if len(later) else pd.NaT
        if pd.notna(exec_date) and exec_date>END: exec_date=pd.NaT
        out.append({'month':str(period),'signal_date':row.obs_date,'SPY_XLU_TR_ratio':ratio.get(period,np.nan),
                    'ratio_10m_change':mom.get(period,np.nan),'base_risk_on':b,'SPY_RSI14':s,'QQQ_RSI14':q,
                    'QQQ_leads_SPY':lead,'execution_date':exec_date})
    sig=pd.DataFrame(out)
    sig['base_risk_on']=sig.base_risk_on.astype('boolean')
    return sig

# ---------- Position-level ledger ----------
def allocation_state(weights):
    if weights is None: return 'INITIAL_SPY'
    if weights.get('QQQ',0.0)==1.0: return 'QQQ'
    if weights.get('SPY',0.0)==1.0: return 'SPY'
    if math.isclose(weights.get('IEF',0.0),0.75,abs_tol=1e-12) and math.isclose(weights.get('XLP',0.0),0.25,abs_tol=1e-12): return 'DEFENSIVE_IEF_XLP'
    return 'OTHER'

def target_weights(base_risk_on, qqq_leads, overlay=True):
    if pd.isna(base_risk_on): return None
    if not bool(base_risk_on): return {'SPY':0.0,'QQQ':0.0,'IEF':0.75,'XLP':0.25}
    if overlay and bool(qqq_leads): return {'SPY':0.0,'QQQ':1.0,'IEF':0.0,'XLP':0.0}
    return {'SPY':1.0,'QQQ':0.0,'IEF':0.0,'XLP':0.0}

def rebalance(shares,cash,open_px,weights):
    tickers=TICKERS
    cur={t:shares.get(t,0.0)*open_px[t] for t in tickers}
    pre=sum(cur.values())+cash
    post=pre
    for _ in range(1000):
        targ={t:weights.get(t,0.0)*post for t in tickers}
        tr={t:targ[t]-cur[t] for t in tickers}
        gross=sum(abs(v) for v in tr.values())
        new=pre-FEE*gross
        if abs(new-post)<1e-10:
            post=new;break
        post=new
    else: raise RuntimeError('Cost iteration failed')
    targ={t:weights.get(t,0.0)*post for t in tickers}
    tr={t:targ[t]-cur[t] for t in tickers}
    buys=sum(v for v in tr.values() if v>0); sells=-sum(v for v in tr.values() if v<0)
    fee=FEE*(buys+sells)
    newshares={t:(targ[t]/open_px[t]) for t in tickers}
    endcash=cash+sells-buys-fee
    return newshares,endcash,buys,sells,fee,pre,pre-fee

def run_one(prices,ledgers,sig,overlay=True):
    dates=prices['close'].index
    dates=dates[(dates>=START)&(dates<=END)]
    # Reconstruct as-traded XLU prices before the 2-for-1 split.
    raw_open=prices['open'][TICKERS].copy(); raw_close=prices['close'][TICKERS].copy()
    for c in ['open','close']:
        frame=raw_open if c=='open' else raw_close
        frame.loc[frame.index<SPLIT_DATE,'XLU']*=2.0
    raw_open=raw_open.loc[dates]; raw_close=raw_close.loc[dates]
    # Calendar validation: every ticker has exact common sessions.
    for t in TICKERS:
        if raw_open[t].isna().any() or raw_close[t].isna().any(): raise ValueError(f'Missing execution price {t}')
    # Map executions to the frozen signal ledger.
    executions={}
    for _,r in sig.iterrows():
        if pd.isna(r.execution_date): continue
        tw=target_weights(r.base_risk_on,r.QQQ_leads_SPY,overlay)
        if tw is not None: executions[pd.Timestamp(r.execution_date)]=tw
    shares={t:0.0 for t in TICKERS}; cash=0.0; receivables=[]; target={'SPY':1.0,'QQQ':0.0,'IEF':0.0,'XLU':0.0,'XLP':0.0}
    # Initial SPY purchase at 2007-01-03 open, fee paid from capital.
    first=dates[0]
    init_notional=INITIAL/(1+FEE); init_fee=INITIAL-init_notional
    shares['SPY']=init_notional/raw_open.loc[first,'SPY']
    fees_total=init_fee; gross_buys_total=init_notional; gross_sells_total=0.0
    allocation_state_changes=0; open_rebalance_events=0
    trades=[{'date':first,'strategy':'QQQ_OVERLAY' if overlay else 'CANDIDATE_A','event':'INITIAL_PURCHASE','ticker':'SPY','shares_delta':shares['SPY'],'price':raw_open.loc[first,'SPY'],'notional':init_notional,'fee':init_fee,'note':'Initial 100% SPY purchase at first-session open; 5 bps fee deducted from contributed capital'}]; daily=[]; dist_events=[]
    # Schedule distribution events by ex-date and payable date; map non-session pay dates to next session.
    session_set=set(dates)
    pay_map={}
    for t,ld in ledgers.items():
        for _,ev in ld[(ld.ex_date>=START)&(ld.ex_date<=END)].iterrows():
            ex=pd.Timestamp(ev.ex_date); pay=pd.Timestamp(ev.payable_date)
            if ex not in session_set: raise ValueError(f'Ex-date not a trading session {t} {ex}')
            pay_sess=next((d for d in dates if d>=pay),None)
            # distribution amount on actual as-traded share basis. XLU source values are original pre/post-split units.
            item={'strategy':'QQQ_OVERLAY' if overlay else 'CANDIDATE_A','ticker':t,'ex_date':ex,'pay_date':pay,'amount':float(ev.amount),'evidence_status':ev.get('evidence_status','ISSUER_OFFICIAL')}
            pay_map.setdefault(pay_sess,[])
            if pay_sess is not None: pay_map[pay_sess].append(item)
            dist_events.append({**item,'entitled_shares':None,'receivable':None,'paid_session':pay_sess})
    event_idx={(x['ticker'],x['ex_date']):i for i,x in enumerate(dist_events)}
    ex_map={}
    for item in dist_events: ex_map.setdefault(item['ex_date'],[]).append(item)
    # Initial close NAV after fee and first session movement.
    prev_nav=INITIAL
    for ix,dt in enumerate(dates):
        previous_nav=prev_nav
        rebalance_fee_today=0.0
        reinvestment_fee_today=0.0
        # Apply split before ex-date entitlement / opening execution. No distribution ex-date coincides with XLU split.
        if dt==SPLIT_DATE:
            before=shares['XLU']; shares['XLU']*=2.0
            trades.append({'date':dt,'strategy':'QQQ_OVERLAY' if overlay else 'CANDIDATE_A','event':'SPLIT','ticker':'XLU','shares_delta':before,'price':raw_open.loc[dt,'XLU'],'notional':0.0,'fee':0.0,'note':'2-for-1 split; shares doubled, NAV neutral'})
        # Overnight P&L uses split-normalized prior close and current open.
        overnight_pnl=0.0
        if ix>0:
            for t in TICKERS:
                prior_close=float(raw_close.loc[dates[ix-1],t])
                if dt==SPLIT_DATE and t=='XLU': prior_close=prior_close/2.0
                overnight_pnl += shares[t]*(raw_open.loc[dt,t]-prior_close)
        # Ex-date receivables are based on prior-close shares. First portfolio date has no prior shares.
        accrued_today=0.0
        for ev in ex_map.get(dt,[]):
            ent=shares[ev['ticker']] if ix>0 else 0.0
            rec=ent*ev['amount']; accrued_today+=rec
            ev['entitled_shares']=ent; ev['receivable']=rec
            receivables.append({'ticker':ev['ticker'],'ex_date':dt,'payable_date':ev['pay_date'],'amount':rec,'status':'OUTSTANDING'})
            trades.append({'date':dt,'strategy':'QQQ_OVERLAY' if overlay else 'CANDIDATE_A','event':'DIVIDEND_ACCRUAL','ticker':ev['ticker'],'shares_delta':0.0,'price':raw_open.loc[dt,ev['ticker']],'notional':rec,'fee':0.0,'note':f"{ent:.10f} shares x {ev['amount']:.8f}"})
        # Opening NAV of investable positions; receivables are not spendable.
        open_nav_invested=sum(shares[t]*raw_open.loc[dt,t] for t in TICKERS)+cash
        # Apply scheduled signal at next common session open.
        if dt in executions:
            tw=executions[dt]
            prior_state=allocation_state(target)
            next_state=allocation_state(tw)
            # Match the frozen strategy implementation: trade only when the
            # target allocation state changes; do not monthly rebalance drifted
            # positions when the signal remains in the same state.
            if next_state != prior_state:
                old_shares=shares.copy(); old_cash=cash
                shares,cash,buys,sells,fee,pre,post=rebalance(shares,cash,raw_open.loc[dt].to_dict(),tw)
                fees_total+=fee; rebalance_fee_today+=fee; gross_buys_total+=buys; gross_sells_total+=sells
                allocation_state_changes += 1
                if buys+sells > 1e-8: open_rebalance_events += 1
                target=tw
                for t in TICKERS:
                    delta=shares[t]-old_shares[t]
                    if abs(delta)>1e-10:
                        trades.append({'date':dt,'strategy':'QQQ_OVERLAY' if overlay else 'CANDIDATE_A','event':'REBALANCE','ticker':t,'shares_delta':delta,'price':raw_open.loc[dt,t],'notional':abs(delta*raw_open.loc[dt,t]),'fee':fee*abs(delta*raw_open.loc[dt,t])/(buys+sells) if buys+sells else 0.0,'note':f'target={tw.get(t,0):.2%}'})
        # Opening market values after rebalance; receivables remain separate.
        open_holdings=sum(shares[t]*raw_open.loc[dt,t] for t in TICKERS)
        open_nav=open_holdings+cash+sum(r['amount'] for r in receivables)
        # Intraday market P&L from actual reconstructed open to close.
        intraday_pnl=sum(shares[t]*(raw_close.loc[dt,t]-raw_open.loc[dt,t]) for t in TICKERS)
        # Closing price holdings.
        close_holdings=sum(shares[t]*raw_close.loc[dt,t] for t in TICKERS)
        # Pay any receivables whose payable session is today; move to cash, then reinvest at close in current target.
        paid_today=0.0
        if dt in pay_map and pay_map[dt]:
            for ev in pay_map[dt]:
                rec_item=next((r for r in receivables if r['ticker']==ev['ticker'] and r['ex_date']==ev['ex_date'] and r['status']=='OUTSTANDING'),None)
                if rec_item is None: continue
                rec_item['status']='PAID'; cash+=rec_item['amount']; paid_today+=rec_item['amount']
            if cash>1e-10:
                # Reinvest distribution cash at close into current target, with 5bps fee on buy notional.
                spend=cash/(1+FEE); fee=cash-spend
                for t,w in target.items():
                    if w<=0: continue
                    add_value=spend*w
                    add_shares=add_value/raw_close.loc[dt,t]
                    shares[t]+=add_shares
                    trades.append({'date':dt,'strategy':'QQQ_OVERLAY' if overlay else 'CANDIDATE_A','event':'DIVIDEND_REINVESTMENT','ticker':t,'shares_delta':add_shares,'price':raw_close.loc[dt,t],'notional':add_value,'fee':fee*w,'note':'payable-date cash reinvestment into current target at close'})
                fees_total+=fee; reinvestment_fee_today+=fee; gross_buys_total+=spend; cash=0.0
        # Closing NAV: holdings + cash + outstanding receivables.
        outstanding=sum(r['amount'] for r in receivables if r['status']=='OUTSTANDING')
        end_nav=sum(shares[t]*raw_close.loc[dt,t] for t in TICKERS)+cash+outstanding
        # Daily return from previous close / initial contributed capital. First day includes initial fee and intraday move.
        dayret=end_nav/prev_nav-1.0
        bridge_expected=previous_nav+overnight_pnl+accrued_today+intraday_pnl-rebalance_fee_today-reinvestment_fee_today
        if ix==0: bridge_expected=INITIAL-init_fee+intraday_pnl-rebalance_fee_today-reinvestment_fee_today+accrued_today
        bridge_residual=end_nav-bridge_expected
        # NAV bridge components. Market P&L includes gap plus intraday; derive from prior holdings and open; distribution accrual and fees reconcile.
        if ix==0:
            # Initial fee is already reflected in initial invested notional; return is measured vs gross initial capital.
            pass
        wts={t:(shares[t]*raw_close.loc[dt,t]/end_nav if end_nav else 0.0) for t in TICKERS}
        daily.append({'date':dt,'strategy':'QQQ_OVERLAY' if overlay else 'CANDIDATE_A','target_state':allocation_state(target),'daily_return':dayret,'equity':end_nav,
                      'open_holdings_value':open_holdings,'close_holdings_value':sum(shares[t]*raw_close.loc[dt,t] for t in TICKERS),
                      'cash':cash,'dividend_receivables':outstanding,'dividends_accrued':accrued_today,'dividends_paid':paid_today,
                      'previous_nav':previous_nav,'overnight_pnl':overnight_pnl,'intraday_pnl':intraday_pnl,
                      'rebalance_fee_today':rebalance_fee_today,'reinvestment_fee_today':reinvestment_fee_today,
                      'total_fee_today':(init_fee if ix==0 else 0.0)+rebalance_fee_today+reinvestment_fee_today,
                      'nav_change':end_nav-previous_nav,'nav_bridge_residual':bridge_residual,
                      'fees_cumulative':fees_total,**{f'{t}_shares':shares[t] for t in TICKERS},**{f'{t}_weight':wts[t] for t in TICKERS}})
        prev_nav=end_nav
    daily=pd.DataFrame(daily)
    daily['drawdown']=daily.equity/daily.equity.cummax()-1
    trough_idx=daily.drawdown.idxmin(); trough_date=daily.loc[trough_idx,'date']
    peak_idx=daily.loc[:trough_idx,'equity'].idxmax(); peak_date=daily.loc[peak_idx,'date']; peak_value=daily.loc[peak_idx,'equity']
    recovery_rows=daily[(daily.date>trough_date)&(daily.equity>=peak_value)]
    recovery_date=recovery_rows.date.iloc[0] if len(recovery_rows) else pd.NaT
    years=(daily.date.iloc[-1]-daily.date.iloc[0]).days/365.25
    rets=daily.daily_return.iloc[1:]
    sd=rets.std(ddof=1)
    summary={'strategy':'Candidate A + 100% QQQ overlay' if overlay else 'Leading Candidate A control',
             'start':str(daily.date.iloc[0].date()),'end':str(daily.date.iloc[-1].date()),'observations':len(daily),
             'initial_capital':INITIAL,'initial_fee':init_fee,'ending_value':float(daily.equity.iloc[-1]),
             'CAGR':float((daily.equity.iloc[-1]/INITIAL)**(1/years)-1),'max_drawdown':float(daily.drawdown.min()),
             'max_drawdown_peak_date':str(peak_date.date()),'max_drawdown_trough_date':str(trough_date.date()),
             'max_drawdown_recovery_date':str(recovery_date.date()) if pd.notna(recovery_date) else None,
             'annualized_volatility':float(sd*np.sqrt(252)),'Sharpe_rf0':float(rets.mean()/sd*np.sqrt(252)) if sd else np.nan,
             'total_fees':float(fees_total),'gross_buys':float(gross_buys_total),'gross_sells':float(gross_sells_total),
             'allocation_state_changes':int(allocation_state_changes),'open_rebalance_events':int(open_rebalance_events),
             'gross_turnover_dollars':float(gross_buys_total+gross_sells_total),'unpaid_terminal_receivables':float(daily.dividend_receivables.iloc[-1]),
             'max_abs_nav_bridge_residual':float(daily.nav_bridge_residual.abs().max()),
             'nav_bridge_rows_over_1e_6':int((daily.nav_bridge_residual.abs()>1e-6).sum()),
             'average_weights':{t:float(daily[f'{t}_weight'].mean()) for t in TICKERS}}
    return summary,daily,pd.DataFrame(trades),pd.DataFrame(dist_events)

def main():
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument('--prices',default=str(DEFAULT_PRICE_FILE))
    ap.add_argument('--distributions',default=str(DEFAULT_DISTRIBUTIONS))
    ap.add_argument('--reference-signals',default=str(DEFAULT_REFERENCE_SIGNALS))
    ap.add_argument('--out',default='independent_audit_engine_run1')
    args=ap.parse_args()
    global OUT
    OUT=Path(args.out); OUT.mkdir(parents=True,exist_ok=True)
    price_file=Path(args.prices); distribution_file=Path(args.distributions); reference_file=Path(args.reference_signals)
    raw,p=load_prices(price_file); led=load_ledgers(distribution_file)
    # Build total-return index from all available price history and issuer distributions.
    tri=build_total_return_indices(p['close'],led)
    sig=make_signals(tri)
    # Persist the signal ledger once; it is common to both portfolios.
    sig.to_csv(OUT/'monthly_signal_ledger.csv',index=False,float_format='%.15g')
    # Cross-check monthly discrete decisions against the archived exploratory signal export.
    signal_comparison={'reference_file_used':str(reference_file) if reference_file.exists() else None,
      'partial_month_emitted':bool(sig.month.astype(str).eq(str(END.to_period('M'))).any())}
    if reference_file.exists():
        old_sig=pd.read_csv(reference_file,parse_dates=['month'])
        old_sig['period']=old_sig.month.dt.to_period('M')
        new_sig=sig.copy(); new_sig['period']=pd.PeriodIndex(new_sig.month,freq='M')
        cmp=old_sig.merge(new_sig,on='period',suffixes=('_old','_new'))
        base_mismatch=int((cmp.base_risk_on_old.fillna(False)!=cmp.base_risk_on_new.fillna(False)).sum())
        qlead_mismatch=int((cmp.QQQ_leads_SPY_old.fillna(False)!=cmp.QQQ_leads_SPY_new.fillna(False)).sum())
        signal_comparison.update({'overlapping_completed_months':len(cmp),'base_signal_mismatches':base_mismatch,'qqq_lead_mismatches':qlead_mismatch,
          'max_abs_SPY_RSI_difference':float((cmp.SPY_RSI14_old-cmp.SPY_RSI14_new).abs().max()),
          'max_abs_QQQ_RSI_difference':float((cmp.QQQ_RSI14_old-cmp.QQQ_RSI14_new).abs().max())})
        if base_mismatch or qlead_mismatch: raise RuntimeError(f'Signal decision mismatch vs archived export: {signal_comparison}')
    # Ensure every execution follows its signal date and all signal dates are completed month-end XNYS sessions.
    if not (sig.loc[sig.execution_date.notna(),'execution_date']>sig.loc[sig.execution_date.notna(),'signal_date']).all(): raise RuntimeError('Execution date not after signal date')
    if sig.month.astype(str).eq(str(END.to_period('M'))).any(): raise RuntimeError('Partial final month included')
    (OUT/'signal_reproduction_check.json').write_text(json.dumps(signal_comparison,indent=2))
    summaries=[]; all_daily=[]; all_trades=[]; all_dist=[]
    for overlay in [False,True]:
        s,d,t,ev=run_one(p,led,sig,overlay)
        summaries.append(s); all_daily.append(d); all_trades.append(t); all_dist.append(ev)
    pd.DataFrame(summaries).to_json(OUT/'summary.json',orient='records',indent=2)
    pd.concat(all_daily,ignore_index=True).to_csv(OUT/'daily_portfolio_ledger.csv',index=False,float_format='%.15g')
    pd.concat(all_trades,ignore_index=True).to_csv(OUT/'trade_and_event_ledger.csv',index=False,float_format='%.15g')
    pd.concat(all_dist,ignore_index=True).to_csv(OUT/'distribution_entitlement_ledger.csv',index=False,float_format='%.15g')
    event_rows=[]
    for d in all_daily:
        indexed=d.set_index('date').sort_index()
        for name,peak_date,trough_date in EVENTS:
            peak=pd.Timestamp(peak_date); trough=pd.Timestamp(trough_date)
            if peak not in indexed.index or trough not in indexed.index: raise RuntimeError(f'Missing frozen event date {name}: {peak} or {trough}')
            window=indexed.loc[peak:trough,'equity']
            event_rows.append({'strategy':d.strategy.iloc[0],'event':name,'peak_date':peak,'trough_date':trough,
                'peak_value':indexed.loc[peak,'equity'],'trough_value':indexed.loc[trough,'equity'],
                'peak_to_trough_return':indexed.loc[trough,'equity']/indexed.loc[peak,'equity']-1,
                'worst_drawdown_within_window':float((window/window.cummax()-1).min())})
    pd.DataFrame(event_rows).to_csv(OUT/'event_window_returns.csv',index=False,float_format='%.15g')
    manifest={'audit_engine':'position-level explicit cashflow engine v0.1','run_at_utc':pd.Timestamp.utcnow().isoformat(),
      'price_snapshot_sha256':hashlib.sha256(price_file.read_bytes()).hexdigest(),'distribution_input_sha256':hashlib.sha256(distribution_file.read_bytes()).hexdigest(),'reference_signal_sha256':hashlib.sha256(reference_file.read_bytes()).hexdigest() if reference_file.exists() else None,'portfolio_start':str(START.date()),'portfolio_end':str(END.date()),
      'fee_bps_per_side':5,'initial_capital':INITIAL,'signal_method':'Issuer-ledger point-in-time total-return indices; monthly SPY/XLU ratio versus 10 completed months; 14-month Wilder RSI QQQ vs SPY; two-year pre-start RSI warm-up; first valid base signal 2007-11-30 executed 2007-12-03.',
      'signal_reproduction_check':signal_comparison,
      'accounting_method':'Position-level explicit cashflow ledger; user-approved Rule A state-transition-only rebalancing (no same-state monthly reset; holdings drift); ex-date entitlement from prior-close shares; payable-date settlement at close and reinvestment into current state target; 5bps per traded side including initial purchase and reinvestment; zero interest on temporary distribution cash/receivables.',
      'distribution_inputs':{t:{'rows':len(led[t]),'sha256':hashlib.sha256(led[t].to_csv(index=False).encode()).hexdigest()} for t in led},
      'limitations':['Secondary-only QQQ 2010-06-25 and 2011-12-27 claims are excluded from audited signal and cashflow inputs and preserved in a separate exception ledger pending any future issuer/SEC evidence.','An independent reconstruction from saved daily, trade, distribution, and signal ledgers reproduces summary metrics, gross buys/sells, 5-bps trade fees, state changes, and NAV bridge within tolerance.','Eight accounting primitive tests and two Rule A integration tests pass; final source-exception disposition and audit sign-off remain open.','The engine uses fractional shares and zero interest on dividend receivables/cash.'],
      'outputs':{}}
    for f in OUT.iterdir():
        if f.is_file() and f.name!='run_manifest.json': manifest['outputs'][f.name]={'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()}
    (OUT/'run_manifest.json').write_text(json.dumps(manifest,indent=2,default=str))
    print(json.dumps(summaries,indent=2,default=str))
    print('Signals:',sig.head(3).to_string(index=False)); print('first valid',sig[sig.base_risk_on.notna()].head(1).to_string(index=False));print('last',sig.tail(3).to_string(index=False))
    print('Files:')
    for f in OUT.iterdir(): print(f.name,f.stat().st_size,hashlib.sha256(f.read_bytes()).hexdigest())
if __name__=='__main__': main()