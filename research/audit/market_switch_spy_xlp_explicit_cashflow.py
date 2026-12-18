#!/usr/bin/env python3
"""Explicit-cashflow Market Switch adapter for SPY/XLP.

Uses the same pinned OHLC snapshot, issuer distribution ledger, dates, and 5 bps
per-side accounting conventions as the frozen Candidate A/B audit. Signals are
daily SPY/XLP total-return ratio momentum with a fixed two-close confirmation.
No BIL is included. Candidate A/B definitions and engines are not modified.
"""
from __future__ import annotations
import argparse, json, math, hashlib, sys
from pathlib import Path
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit_backtest_explicit_cashflow_portable as core

START=core.START
END=core.END
FEE=core.FEE
INITIAL=core.INITIAL
ASSETS=["SPY","XLP"]

def confirmed_state(raw: pd.Series, confirmations: int=2) -> pd.Series:
    """Retain current state until N consecutive completed closes confirm opposite."""
    state=False  # start defensive, matching the original SPY/XLP pair screen
    count=0
    out=[]
    for value in raw.fillna(False).astype(bool):
        if value == state:
            count=0
        else:
            count += 1
            if count >= confirmations:
                state=bool(value)
                count=0
        out.append(state)
    return pd.Series(out,index=raw.index,dtype=bool)

def rebalance_two(shares, cash, open_px, weights):
    current={a:shares[a]*float(open_px[a]) for a in ASSETS}
    pre=sum(current.values())+cash
    post=pre
    for _ in range(1000):
        targets={a:float(weights[a])*post for a in ASSETS}
        changes={a:targets[a]-current[a] for a in ASSETS}
        gross=sum(abs(v) for v in changes.values())
        new=pre-FEE*gross
        if abs(new-post)<1e-10:
            post=new
            break
        post=new
    else:
        raise RuntimeError("Trade-cost iteration did not converge")
    targets={a:float(weights[a])*post for a in ASSETS}
    changes={a:targets[a]-current[a] for a in ASSETS}
    buys=sum(v for v in changes.values() if v>0)
    sells=-sum(v for v in changes.values() if v<0)
    fee=FEE*(buys+sells)
    new_shares={a:targets[a]/float(open_px[a]) for a in ASSETS}
    end_cash=cash+sells-buys-fee
    if abs(end_cash)>1e-6:
        raise RuntimeError(f"Unexplained rebalance cash: {end_cash}")
    return new_shares,end_cash,buys,sells,fee,changes

def run(prices, ledgers, outdir, signal_mode='MOM12'):
    dates=prices["close"].index
    dates=dates[(dates>=START)&(dates<=END)]
    op=prices["open"][ASSETS].reindex(dates).astype(float)
    cl=prices["close"][ASSETS].reindex(dates).astype(float)
    if op.isna().any().any() or cl.isna().any().any() or (op<=0).any().any() or (cl<=0).any().any():
        raise ValueError("Missing or invalid common-session execution prices")
    if len(dates)!=len(pd.bdate_range(dates[0],dates[-1])) and len(dates)<4000:
        raise ValueError("Unexpectedly short portfolio calendar")
    tri=core.build_total_return_indices(prices["close"], ledgers)
    ratio=tri.SPY/tri.XLP
    if signal_mode == "MOM12":
        raw_signal=(ratio/ratio.shift(252)>1.0)
        state=confirmed_state(raw_signal,2)
        signal_label="daily 12-month SPY/XLP total-return relative momentum; two-close persistence"
    elif signal_mode == "MACD":
        macd_line=ratio.ewm(span=12,adjust=False,min_periods=26).mean()-ratio.ewm(span=26,adjust=False,min_periods=26).mean()
        signal_line=macd_line.ewm(span=9,adjust=False,min_periods=9).mean()
        raw_signal=macd_line>signal_line
        state=confirmed_state(raw_signal,2)
        signal_label="daily MACD(12,26,9) line above signal on SPY/XLP total-return ratio; two-close persistence"
    elif signal_mode == "MOM12_MONTHLY":
        daily_mom=ratio/ratio.shift(252)>1.0
        periods=pd.Series(ratio.index.to_period("M"),index=ratio.index)
        month_end=periods.ne(periods.shift(-1))
        # Do not treat the final partial month in the frozen sample as completed.
        last_period=ratio.index[-1].to_period("M")
        cal=core.xc.get_calendar("XNYS",start=str(ratio.index.min().date()),end=str(last_period.end_time.date()))
        sessions=pd.DatetimeIndex(cal.sessions)
        if sessions.tz is not None: sessions=sessions.tz_localize(None)
        month_sessions=sessions[sessions.to_period("M")==last_period]
        if len(month_sessions) and ratio.index[-1] != month_sessions.max():
            month_end.loc[periods.eq(last_period)]=False
        raw_signal=daily_mom.where(month_end).ffill().fillna(False).astype(bool)
        state=raw_signal.copy()
        signal_label="12-month SPY/XLP total-return relative momentum observed only at completed month-end; next-session execution; no extra persistence"
    else:
        raise ValueError(f"Unknown signal_mode: {signal_mode}")
    next_open_state=state.shift(1)
    # First portfolio session target is determined by the prior completed close.
    first=dates[0]
    first_pos=tri.index.get_indexer([first])[0]
    if first_pos<=0:
        raise ValueError("No prior close available for first execution")
    initial_risk=bool(state.iloc[first_pos-1])
    target={"SPY":1.0 if initial_risk else 0.0,"XLP":0.0 if initial_risk else 1.0}
    shares={a:0.0 for a in ASSETS}
    initial_notional=INITIAL/(1.0+FEE)
    initial_fee=INITIAL-initial_notional
    initial_asset="SPY" if initial_risk else "XLP"
    shares[initial_asset]=initial_notional/float(op.loc[first,initial_asset])
    cash=0.0
    fees_total=initial_fee
    buys_total=initial_notional
    sells_total=0.0
    turnover=initial_notional
    changes_count=0
    receivables=[]
    ex_map={}
    pay_map={}
    dist_events=[]
    session_set=set(dates)
    for a in ASSETS:
        ld=ledgers[a]
        for _,ev in ld[(ld.ex_date>=START)&(ld.ex_date<=END)].iterrows():
            ex=pd.Timestamp(ev.ex_date); pay=pd.Timestamp(ev.payable_date)
            if ex not in session_set:
                raise ValueError(f"{a} ex-date is not a portfolio session: {ex.date()}")
            pay_session=next((d for d in dates if d>=pay),None)
            item={"ticker":a,"ex_date":ex,"payable_date":pay,"pay_session":pay_session,
                  "amount":float(ev.amount),"evidence_status":str(ev.evidence_status),
                  "source":str(ev.source)}
            ex_map.setdefault(ex,[]).append(item)
            if pay_session is not None:
                pay_map.setdefault(pay_session,[]).append(item)
            dist_events.append({**item,"entitled_shares":None,"receivable":None})
    trades=[{"date":first,"event":"INITIAL_PURCHASE","ticker":initial_asset,
             "notional":initial_notional,"fee":initial_fee,"price":float(op.loc[first,initial_asset])}]
    daily=[]
    previous_nav=INITIAL
    for i,day in enumerate(dates):
        prior_nav=previous_nav
        overnight=0.0
        if i>0:
            prev=dates[i-1]
            for a in ASSETS:
                overnight += shares[a]*(float(op.loc[day,a])-float(cl.loc[prev,a]))
        accrued=0.0
        for ev in ex_map.get(day,[]):
            entitled=shares[ev["ticker"]] if i>0 else 0.0
            amount=entitled*ev["amount"]
            accrued += amount
            receivables.append({"ticker":ev["ticker"],"ex_date":day,"payable_date":ev["payable_date"],
                                "pay_session":ev["pay_session"],"amount":amount,"status":"OUTSTANDING"})
            trades.append({"date":day,"event":"DIVIDEND_ACCRUAL","ticker":ev["ticker"],
                           "notional":amount,"fee":0.0})
            for item in dist_events:
                if item["ticker"]==ev["ticker"] and item["ex_date"]==day:
                    item["entitled_shares"]=entitled; item["receivable"]=amount
        # Execute yesterday's confirmed close signal at today's open.
        desired_risk=bool(next_open_state.loc[day]) if day in next_open_state.index and pd.notna(next_open_state.loc[day]) else initial_risk
        desired={"SPY":1.0 if desired_risk else 0.0,"XLP":0.0 if desired_risk else 1.0}
        fee_today=0.0
        if desired_risk != bool(target["SPY"]):
            old=shares.copy()
            shares,cash,buys,sells,fee,changes=rebalance_two(shares,cash,op.loc[day].to_dict(),desired)
            target=desired.copy()
            fees_total+=fee; fee_today+=fee
            buys_total+=buys; sells_total+=sells; turnover+=buys+sells
            changes_count+=1
            for a in ASSETS:
                if abs(changes[a])>1e-9:
                    trades.append({"date":day,"event":"REBALANCE","ticker":a,
                                   "notional":abs(changes[a]),"fee":fee*abs(changes[a])/(buys+sells),
                                   "shares_delta":shares[a]-old[a],"price":float(op.loc[day,a])})
        intraday=sum(shares[a]*(float(cl.loc[day,a])-float(op.loc[day,a])) for a in ASSETS)
        paid=0.0
        for ev in pay_map.get(day,[]):
            rec=next((r for r in receivables if r["ticker"]==ev["ticker"] and r["ex_date"]==ev["ex_date"] and r["status"]=="OUTSTANDING"),None)
            if rec is not None:
                rec["status"]="PAID"; cash+=rec["amount"]; paid+=rec["amount"]
                trades.append({"date":day,"event":"DIVIDEND_PAYMENT","ticker":ev["ticker"],"notional":rec["amount"],"fee":0.0})
        reinvest_fee=0.0
        if cash>1e-10:
            spend=cash/(1.0+FEE)
            reinvest_fee=cash-spend
            for a in ASSETS:
                w=target[a]
                if w>0:
                    add=spend*w
                    add_shares=add/float(cl.loc[day,a])
                    shares[a]+=add_shares
                    trades.append({"date":day,"event":"DIVIDEND_REINVESTMENT","ticker":a,
                                   "notional":add,"fee":reinvest_fee*w,"shares_delta":add_shares,
                                   "price":float(cl.loc[day,a])})
            fees_total+=reinvest_fee; fee_today+=reinvest_fee; buys_total+=spend; turnover+=spend
            cash=0.0
        outstanding=sum(r["amount"] for r in receivables if r["status"]=="OUTSTANDING")
        nav=sum(shares[a]*float(cl.loc[day,a]) for a in ASSETS)+cash+outstanding
        bridge=prior_nav+overnight+intraday+accrued-fee_today
        if i==0:
            bridge=INITIAL-initial_fee+intraday+accrued-fee_today
        residual=nav-bridge
        weights={a:(shares[a]*float(cl.loc[day,a])/nav if nav else 0.0) for a in ASSETS}
        daily.append({"date":day,"equity":nav,"daily_return":nav/prior_nav-1.0,
                      "target_state":"SPY" if target["SPY"] else "XLP",
                      "raw_signal":bool(raw_signal.loc[day]) if pd.notna(raw_signal.loc[day]) else False,
                      "confirmed_state":bool(state.loc[day]),
                      "SPY_weight":weights["SPY"],"XLP_weight":weights["XLP"],
                      "cash":cash,"receivables":outstanding,"dividends_accrued":accrued,
                      "dividends_paid":paid,"overnight_pnl":overnight,"intraday_pnl":intraday,
                      "fees_today":fee_today,"nav_bridge_residual":residual})
        previous_nav=nav
    d=pd.DataFrame(daily)
    d["drawdown"]=d.equity/d.equity.cummax()-1.0
    rets=d.daily_return.iloc[1:]
    sd=rets.std(ddof=1)
    years=(d.date.iloc[-1]-d.date.iloc[0]).days/365.25
    trough=d.drawdown.idxmin()
    peak=d.loc[:trough,"equity"].idxmax()
    peak_value=d.loc[peak,"equity"]
    recovery=d[(d.index>trough)&(d.equity>=peak_value)]
    summary={"strategy":(f"SPY/XLP {signal_mode} with two-close persistence" if signal_mode in ("MOM12","MACD") else "SPY/XLP month-end 12-month relative momentum, no extra persistence"),
             "start":str(d.date.iloc[0].date()),"end":str(d.date.iloc[-1].date()),"sessions":len(d),
             "initial_capital":INITIAL,"initial_asset":initial_asset,"initial_fee":initial_fee,
             "ending_value":float(d.equity.iloc[-1]),
             "CAGR":float((d.equity.iloc[-1]/INITIAL)**(1.0/years)-1.0),
             "max_drawdown":float(d.drawdown.min()),
             "max_drawdown_peak":str(d.loc[peak,"date"].date()),
             "max_drawdown_trough":str(d.loc[trough,"date"].date()),
             "max_drawdown_recovery":str(recovery.date.iloc[0].date()) if len(recovery) else None,
             "annualized_volatility":float(sd*np.sqrt(252)),
             "Sharpe_rf0":float(rets.mean()/sd*np.sqrt(252)) if sd>0 else None,
             "switches":int(changes_count),"SPY_session_share":float(d.SPY_weight.mean()),
             "XLP_session_share":float(d.XLP_weight.mean()),
             "total_fees":float(fees_total),"gross_buys":float(buys_total),
             "gross_sells":float(sells_total),"gross_turnover":float(turnover),
             "max_abs_nav_bridge_residual":float(d.nav_bridge_residual.abs().max()),
             "nav_bridge_rows_over_1e_6":int((d.nav_bridge_residual.abs()>1e-6).sum()),
             "terminal_receivables":float(d.receivables.iloc[-1]),"signal_mode":signal_mode,"signal_definition":signal_label}
    outdir.mkdir(parents=True,exist_ok=True)
    d.to_csv(outdir/"daily_portfolio_ledger.csv",index=False,float_format="%.15g")
    pd.DataFrame(trades).to_csv(outdir/"trade_ledger.csv",index=False,float_format="%.15g")
    pd.DataFrame(dist_events).to_csv(outdir/"distribution_entitlements.csv",index=False,float_format="%.15g")
    signal=pd.DataFrame({"date":ratio.index,"SPY_XLP_total_return_ratio":ratio.values,
                         "raw_signal":raw_signal.values,"confirmed_state":state.values,
                         "next_open_state":next_open_state.values})
    signal.to_csv(outdir/"daily_signal_ledger.csv",index=False,float_format="%.15g")
    (outdir/"summary.json").write_text(json.dumps(summary,indent=2,default=str))
    (outdir/"run_manifest.json").write_text(json.dumps({
        "price_snapshot_sha256":hashlib.sha256(Path(args.prices).read_bytes()).hexdigest(),
        "distribution_input_sha256":hashlib.sha256(Path(args.distributions).read_bytes()).hexdigest(),
        "start":str(START.date()),"end":str(END.date()),"fee_bps_per_side":5,
        "signal":signal_label,
        "persistence":("retain state until two consecutive completed closes confirm the opposite state" if signal_mode in ("MOM12","MACD") else "month-end only; no additional persistence"),
        "execution":"next XNYS session open; no scheduled rebalance within a state",
        "cashflows":"ex-date entitlement from prior-close shares; payable-date reinvestment at close into current target",
        "universe":ASSETS,"BIL_included":False,
        "limitations":["Exploratory pair screen used Yahoo auto_adjust; this adapter uses split-adjusted canonical OHLC and issuer distributions.",
                      "Candidate A/B comparison must use same snapshot, date range, distribution ledger, and accounting assumptions.",
                      "No independent second implementation of this challenger yet."]
    },indent=2))
    # Frozen event windows use the same dates as the Candidate A/B audit.
    event_rows=[]
    for name,peak_date,trough_date in core.EVENTS:
        peak_date=pd.Timestamp(peak_date); trough_date=pd.Timestamp(trough_date)
        if peak_date not in d.date.values or trough_date not in d.date.values: continue
        w=d.set_index("date").loc[peak_date:trough_date]
        event_rows.append({"event":name,"peak_date":peak_date,"trough_date":trough_date,
                           "peak_to_trough_return":float(w.equity.iloc[-1]/w.equity.iloc[0]-1),
                           "worst_drawdown_in_window":float((w.equity/w.equity.cummax()-1).min())})
    pd.DataFrame(event_rows).to_csv(outdir/"event_window_returns.csv",index=False,float_format="%.15g")
    print(json.dumps(summary,indent=2,default=str))
    return summary

def run_fixed(prices, ledgers, asset):
    """Buy-and-hold benchmark with the same issuer cashflows and 5 bps costs."""
    dates=prices["close"].index
    dates=dates[(dates>=START)&(dates<=END)]
    op=prices["open"][asset].reindex(dates).astype(float)
    cl=prices["close"][asset].reindex(dates).astype(float)
    if op.isna().any() or cl.isna().any() or (op<=0).any() or (cl<=0).any():
        raise ValueError(f"Missing or invalid {asset} benchmark prices")
    shares=INITIAL/(1.0+FEE)/float(op.iloc[0])
    initial_fee=INITIAL-shares*float(op.iloc[0])
    fees=initial_fee
    turnover=shares*float(op.iloc[0])
    cash=0.0
    receivables=[]
    ex_map={}; pay_map={}
    for _,ev in ledgers[asset][(ledgers[asset].ex_date>=START)&(ledgers[asset].ex_date<=END)].iterrows():
        ex=pd.Timestamp(ev.ex_date); pay=pd.Timestamp(ev.payable_date)
        if ex not in set(dates): raise ValueError(f"{asset} ex-date missing from benchmark calendar: {ex}")
        pay_session=next((d for d in dates if d>=pay),None)
        item={"ex_date":ex,"payable_date":pay,"pay_session":pay_session,"amount":float(ev.amount)}
        ex_map.setdefault(ex,[]).append(item)
        if pay_session is not None: pay_map.setdefault(pay_session,[]).append(item)
    daily=[]; previous_nav=INITIAL
    for i,day in enumerate(dates):
        overnight=shares*(float(op.loc[day])-float(cl.loc[dates[i-1]])) if i else 0.0
        accrued=0.0
        for ev in ex_map.get(day,[]):
            entitlement=shares if i>0 else 0.0
            amount=entitlement*ev["amount"]; accrued+=amount
            receivables.append({"ex_date":day,"pay_session":ev["pay_session"],"amount":amount,"status":"OUTSTANDING"})
        intraday=shares*(float(cl.loc[day])-float(op.loc[day]))
        paid=0.0
        for ev in pay_map.get(day,[]):
            rec=next((x for x in receivables if x["ex_date"]==ev["ex_date"] and x["status"]=="OUTSTANDING"),None)
            if rec is not None:
                rec["status"]="PAID"; cash+=rec["amount"]; paid+=rec["amount"]
        reinvest_fee=0.0
        if cash>1e-10:
            spend=cash/(1.0+FEE); reinvest_fee=cash-spend
            add_shares=spend/float(cl.loc[day]); shares+=add_shares
            fees+=reinvest_fee; turnover+=spend; cash=0.0
        outstanding=sum(x["amount"] for x in receivables if x["status"]=="OUTSTANDING")
        nav=shares*float(cl.loc[day])+cash+outstanding
        bridge=previous_nav+overnight+intraday+accrued-reinvest_fee
        if i==0: bridge=INITIAL-initial_fee+intraday
        residual=nav-bridge
        daily.append({"date":day,"equity":nav,"daily_return":nav/previous_nav-1.0,
                      "dividends_accrued":accrued,"dividends_paid":paid,
                      "fees_today":(initial_fee if i==0 else 0.0)+reinvest_fee,
                      "nav_bridge_residual":residual})
        previous_nav=nav
    d=pd.DataFrame(daily); d["drawdown"]=d.equity/d.equity.cummax()-1.0
    rr=d.daily_return.iloc[1:]; sd=rr.std(ddof=1)
    years=(d.date.iloc[-1]-d.date.iloc[0]).days/365.25
    summary={"asset":asset,"start":str(d.date.iloc[0].date()),"end":str(d.date.iloc[-1].date()),
             "sessions":len(d),"ending_value":float(d.equity.iloc[-1]),
             "CAGR":float((d.equity.iloc[-1]/INITIAL)**(1.0/years)-1.0),
             "max_drawdown":float(d.drawdown.min()),
             "annualized_volatility":float(sd*np.sqrt(252)),
             "Sharpe_rf0":float(rr.mean()/sd*np.sqrt(252)) if sd>0 else None,
             "total_fees":float(fees),"gross_turnover":float(turnover),
             "max_abs_nav_bridge_residual":float(d.nav_bridge_residual.abs().max()),
             "nav_bridge_rows_over_1e_6":int((d.nav_bridge_residual.abs()>1e-6).sum())}
    return summary

def rebalance_multi(shares, cash, open_px, weights):
    assets=list(weights)
    current={a:shares[a]*float(open_px[a]) for a in assets}
    pre=sum(current.values())+cash
    post=pre
    for _ in range(1000):
        targets={a:float(weights[a])*post for a in assets}
        changes={a:targets[a]-current[a] for a in assets}
        gross=sum(abs(v) for v in changes.values())
        new=pre-FEE*gross
        if abs(new-post)<1e-10:
            post=new
            break
        post=new
    else:
        raise RuntimeError("Multi-asset trade-cost iteration did not converge")
    targets={a:float(weights[a])*post for a in assets}
    changes={a:targets[a]-current[a] for a in assets}
    buys=sum(v for v in changes.values() if v>0)
    sells=-sum(v for v in changes.values() if v<0)
    fee=FEE*(buys+sells)
    new_shares={a:targets[a]/float(open_px[a]) for a in assets}
    end_cash=cash+sells-buys-fee
    if abs(end_cash)>1e-6:
        raise RuntimeError(f"Unexplained multi-asset rebalance cash: {end_cash}")
    return new_shares,end_cash,buys,sells,fee,changes

def run_defensive_blend(prices, ledgers, outdir, signal_mode="DAILY_COMPOSITE"):
    """SPY risk-on vs 75% IEF / 25% XLP defensive portfolio.

    Signal proxy is a daily-rebalanced 75/25 IEF/XLP total-return blend. Actual
    holdings are only changed at state transitions and allowed to drift between.
    """
    assets=["SPY","IEF","XLP"]
    dates=prices["close"].index
    dates=dates[(dates>=START)&(dates<=END)]
    op=prices["open"][assets].reindex(dates).astype(float)
    cl=prices["close"][assets].reindex(dates).astype(float)
    if op.isna().any().any() or cl.isna().any().any() or (op<=0).any().any() or (cl<=0).any().any():
        raise ValueError("Missing or invalid SPY/IEF/XLP execution prices")
    tri=core.build_total_return_indices(prices["close"],ledgers)
    trend_guard=pd.Series(True,index=cl.index,dtype=bool)
    sma50=pd.Series(np.nan,index=cl.index,dtype=float)
    if signal_mode=="DAILY_COMPOSITE":
        defensive_daily_return=0.75*tri.IEF.pct_change().fillna(0.0)+0.25*tri.XLP.pct_change().fillna(0.0)
        defensive_index=100.0*(1.0+defensive_daily_return).cumprod()
        ratio=tri.SPY/defensive_index
        raw_mom=ratio/ratio.shift(252)>1.0
        state=confirmed_state(raw_mom,2)
        strategy_label="SPY vs 75% IEF / 25% XLP daily composite momentum, two-close persistence"
        signal_label="daily SPY total-return index vs daily-rebalanced 75/25 IEF/XLP total-return blend; 252-session momentum; two-close persistence"
    elif signal_mode in ("MONTHLY_SPY_XLP","MONTHLY_SPY_XLP_SMA50_GUARD","MONTHLY_SPY_XLP_IEF100"):
        ratio=tri.SPY/tri.XLP
        daily_mom=ratio/ratio.shift(252)>1.0
        periods=pd.Series(ratio.index.to_period("M"),index=ratio.index)
        month_end=periods.ne(periods.shift(-1))
        last_period=ratio.index[-1].to_period("M")
        cal=core.xc.get_calendar("XNYS",start=str(ratio.index.min().date()),end=str(last_period.end_time.date()))
        sessions=pd.DatetimeIndex(cal.sessions)
        if sessions.tz is not None: sessions=sessions.tz_localize(None)
        month_sessions=sessions[sessions.to_period("M")==last_period]
        if len(month_sessions) and ratio.index[-1] != month_sessions.max():
            month_end.loc[periods.eq(last_period)]=False
        base_state=daily_mom.where(month_end).ffill().fillna(False).astype(bool)
        trend_guard=pd.Series(True,index=cl.index,dtype=bool)
        sma50=cl.SPY.rolling(50,min_periods=50).mean()
        if signal_mode in ("MONTHLY_SPY_XLP","MONTHLY_SPY_XLP_IEF100"):
            raw_mom=base_state.copy()
            state=base_state.copy()
            if signal_mode=="MONTHLY_SPY_XLP":
                strategy_label="SPY vs 75% IEF / 25% XLP defensive target using month-end SPY/XLP 12-month relative momentum"
                signal_label="month-end SPY/XLP total-return ratio 12-month momentum; next-session execution; defensive target 75% IEF/25% XLP"
            else:
                strategy_label="SPY vs 100% IEF defensive target using month-end SPY/XLP 12-month relative momentum"
                signal_label="month-end SPY/XLP total-return ratio 12-month momentum; next-session execution; defensive target 100% IEF"
        else:
            trend=True; below_count=0; above_count=0; guard=[]
            for dt in cl.index:
                px=float(cl.loc[dt,"SPY"]); avg=sma50.loc[dt]
                if pd.isna(avg):
                    below_count=0; above_count=0
                elif px<float(avg):
                    below_count+=1; above_count=0
                    if below_count>=2: trend=False
                elif px>float(avg):
                    above_count+=1; below_count=0
                    if above_count>=2: trend=True
                else:
                    below_count=0; above_count=0
                guard.append(trend)
            trend_guard=pd.Series(guard,index=cl.index,dtype=bool)
            raw_mom=base_state.copy()
            state=base_state & trend_guard
            strategy_label="SPY vs 75% IEF / 25% XLP defensive target; month-end SPY/XLP 12m signal with 50-day SMA two-close risk override"
            signal_label="month-end SPY/XLP 12m relative momentum; override defensive after 2 SPY closes below SMA50; re-enter only after 2 closes above SMA50 and monthly base state risk-on"
    else:
        raise ValueError(f"Unknown defensive blend signal mode: {signal_mode}")
    next_open_state=state.shift(1)
    first=dates[0]
    pos=tri.index.get_indexer([first])[0]
    if pos<=0: raise ValueError("No prior close available for defensive blend first execution")
    initial_risk=bool(state.iloc[pos-1])
    defensive_weights=({"SPY":0.0,"IEF":1.0,"XLP":0.0} if signal_mode=="MONTHLY_SPY_XLP_IEF100"
                        else {"SPY":0.0,"IEF":0.75,"XLP":0.25})
    risk_weights={"SPY":1.0,"IEF":0.0,"XLP":0.0}
    target=risk_weights.copy() if initial_risk else defensive_weights.copy()
    initial_notional=INITIAL/(1.0+FEE)
    initial_fee=INITIAL-initial_notional
    shares={a:initial_notional*target[a]/float(op.loc[first,a]) for a in assets}
    cash=0.0; fees_total=initial_fee; buys_total=initial_notional; sells_total=0.0; turnover=initial_notional
    switches=0; receivables=[]; ex_map={}; pay_map={}; dist_events=[]
    session_set=set(dates)
    for a in assets:
        for _,ev in ledgers[a][(ledgers[a].ex_date>=START)&(ledgers[a].ex_date<=END)].iterrows():
            ex=pd.Timestamp(ev.ex_date); pay=pd.Timestamp(ev.payable_date)
            if ex not in session_set: raise ValueError(f"{a} ex-date missing from defensive blend calendar: {ex}")
            pay_session=next((d for d in dates if d>=pay),None)
            item={"ticker":a,"ex_date":ex,"payable_date":pay,"pay_session":pay_session,
                  "amount":float(ev.amount),"evidence_status":str(ev.evidence_status),"source":str(ev.source)}
            ex_map.setdefault(ex,[]).append(item)
            if pay_session is not None: pay_map.setdefault(pay_session,[]).append(item)
            dist_events.append({**item,"entitled_shares":None,"receivable":None})
    trades=[]
    for a in assets:
        if target[a]>0:
            trades.append({"date":first,"event":"INITIAL_PURCHASE","ticker":a,
                           "notional":initial_notional*target[a],"fee":initial_fee*target[a],
                           "price":float(op.loc[first,a]),"shares_delta":shares[a]})
    daily=[]; previous_nav=INITIAL
    for i,day in enumerate(dates):
        overnight=0.0
        if i>0:
            prev=dates[i-1]
            for a in assets: overnight+=shares[a]*(float(op.loc[day,a])-float(cl.loc[prev,a]))
        accrued=0.0
        for ev in ex_map.get(day,[]):
            ent=shares[ev["ticker"]] if i>0 else 0.0
            amount=ent*ev["amount"]; accrued+=amount
            receivables.append({"ticker":ev["ticker"],"ex_date":day,"payable_date":ev["payable_date"],
                                "pay_session":ev["pay_session"],"amount":amount,"status":"OUTSTANDING"})
            trades.append({"date":day,"event":"DIVIDEND_ACCRUAL","ticker":ev["ticker"],"notional":amount,"fee":0.0})
            for item in dist_events:
                if item["ticker"]==ev["ticker"] and item["ex_date"]==day:
                    item["entitled_shares"]=ent; item["receivable"]=amount
        desired_risk=bool(next_open_state.loc[day]) if day in next_open_state.index and pd.notna(next_open_state.loc[day]) else initial_risk
        desired=risk_weights.copy() if desired_risk else defensive_weights.copy()
        fee_today=0.0
        if desired_risk != bool(target["SPY"]):
            old=shares.copy()
            shares,cash,buys,sells,fee,changes=rebalance_multi(shares,cash,op.loc[day].to_dict(),desired)
            target=desired.copy()
            fees_total+=fee; fee_today+=fee; buys_total+=buys; sells_total+=sells; turnover+=buys+sells
            switches+=1
            for a in assets:
                if abs(changes[a])>1e-9:
                    trades.append({"date":day,"event":"REBALANCE","ticker":a,"notional":abs(changes[a]),
                                   "fee":fee*abs(changes[a])/(buys+sells) if buys+sells else 0.0,
                                   "shares_delta":shares[a]-old[a],"price":float(op.loc[day,a])})
        intraday=sum(shares[a]*(float(cl.loc[day,a])-float(op.loc[day,a])) for a in assets)
        paid=0.0
        for ev in pay_map.get(day,[]):
            rec=next((x for x in receivables if x["ticker"]==ev["ticker"] and x["ex_date"]==ev["ex_date"] and x["status"]=="OUTSTANDING"),None)
            if rec is not None:
                rec["status"]="PAID"; cash+=rec["amount"]; paid+=rec["amount"]
        reinvest_fee=0.0
        if cash>1e-10:
            spend=cash/(1.0+FEE); reinvest_fee=cash-spend
            for a in assets:
                if target[a]>0:
                    add=spend*target[a]; add_shares=add/float(cl.loc[day,a]); shares[a]+=add_shares
                    trades.append({"date":day,"event":"DIVIDEND_REINVESTMENT","ticker":a,
                                   "notional":add,"fee":reinvest_fee*target[a],
                                   "shares_delta":add_shares,"price":float(cl.loc[day,a])})
            fees_total+=reinvest_fee; fee_today+=reinvest_fee; buys_total+=spend; turnover+=spend; cash=0.0
        outstanding=sum(x["amount"] for x in receivables if x["status"]=="OUTSTANDING")
        nav=sum(shares[a]*float(cl.loc[day,a]) for a in assets)+cash+outstanding
        bridge=previous_nav+overnight+intraday+accrued-fee_today
        if i==0: bridge=INITIAL-initial_fee+intraday
        residual=nav-bridge
        weights={a:(shares[a]*float(cl.loc[day,a])/nav if nav else 0.0) for a in assets}
        daily.append({"date":day,"equity":nav,"daily_return":nav/previous_nav-1.0,
                      "target_state":"SPY" if target["SPY"] else "IEF75_XLP25",
                      "raw_mom12":bool(raw_mom.loc[day]) if pd.notna(raw_mom.loc[day]) else False,
                      "trend_guard_active":bool(trend_guard.loc[day]) if day in trend_guard.index else True,
                      "sma50":float(sma50.loc[day]) if "sma50" in locals() and day in sma50.index and pd.notna(sma50.loc[day]) else np.nan,
                      "confirmed_state":bool(state.loc[day]),"SPY_weight":weights["SPY"],
                      "IEF_weight":weights["IEF"],"XLP_weight":weights["XLP"],
                      "cash":cash,"receivables":outstanding,"dividends_accrued":accrued,
                      "dividends_paid":paid,"overnight_pnl":overnight,"intraday_pnl":intraday,
                      "fees_today":fee_today,"nav_bridge_residual":residual})
        previous_nav=nav
    d=pd.DataFrame(daily); d["drawdown"]=d.equity/d.equity.cummax()-1.0
    rr=d.daily_return.iloc[1:]; sd=rr.std(ddof=1)
    years=(d.date.iloc[-1]-d.date.iloc[0]).days/365.25
    trough=d.drawdown.idxmin(); peak=d.loc[:trough,"equity"].idxmax(); peak_value=d.loc[peak,"equity"]
    recovery=d[(d.index>trough)&(d.equity>=peak_value)]
    summary={"strategy":strategy_label,
             "start":str(d.date.iloc[0].date()),"end":str(d.date.iloc[-1].date()),"sessions":len(d),
             "initial_capital":INITIAL,"initial_target":"SPY" if initial_risk else "IEF75_XLP25",
             "initial_fee":initial_fee,"ending_value":float(d.equity.iloc[-1]),
             "CAGR":float((d.equity.iloc[-1]/INITIAL)**(1.0/years)-1.0),
             "max_drawdown":float(d.drawdown.min()),
             "max_drawdown_peak":str(d.loc[peak,"date"].date()),
             "max_drawdown_trough":str(d.loc[trough,"date"].date()),
             "max_drawdown_recovery":str(recovery.date.iloc[0].date()) if len(recovery) else None,
             "annualized_volatility":float(sd*np.sqrt(252)),
             "Sharpe_rf0":float(rr.mean()/sd*np.sqrt(252)) if sd>0 else None,
             "switches":int(switches),"SPY_session_share":float(d.SPY_weight.mean()),
             "IEF_session_share":float(d.IEF_weight.mean()),"XLP_session_share":float(d.XLP_weight.mean()),
             "total_fees":float(fees_total),"gross_buys":float(buys_total),"gross_sells":float(sells_total),
             "gross_turnover":float(turnover),
             "max_abs_nav_bridge_residual":float(d.nav_bridge_residual.abs().max()),
             "nav_bridge_rows_over_1e_6":int((d.nav_bridge_residual.abs()>1e-6).sum()),
             "terminal_receivables":float(d.receivables.iloc[-1]),
             "signal_mode":signal_mode,"signal_definition":signal_label}
    outdir.mkdir(parents=True,exist_ok=True)
    d.to_csv(outdir/"daily_portfolio_ledger.csv",index=False,float_format="%.15g")
    pd.DataFrame(trades).to_csv(outdir/"trade_ledger.csv",index=False,float_format="%.15g")
    pd.DataFrame(dist_events).to_csv(outdir/"distribution_entitlements.csv",index=False,float_format="%.15g")
    pd.DataFrame({"date":ratio.index,"signal_ratio":ratio.values,
                  "raw_monthly_state":raw_mom.values,"trend_guard_active":trend_guard.reindex(ratio.index).fillna(True).values,
                  "sma50":sma50.reindex(ratio.index).values if "sma50" in locals() else np.nan,
                  "final_state":state.values,"next_open_state":next_open_state.values}).to_csv(outdir/"daily_signal_ledger.csv",index=False,float_format="%.15g")
    (outdir/"summary.json").write_text(json.dumps(summary,indent=2,default=str))
    print(json.dumps(summary,indent=2,default=str))
    return summary

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--prices",required=True)
    ap.add_argument("--distributions",required=True)
    ap.add_argument("--out",default="market_switch_explicit_cashflow_run")
    global args
    args=ap.parse_args()
    raw,prices=core.load_prices(args.prices)
    ledgers=core.load_ledgers(args.distributions)
    outdir=Path(args.out)
    momentum=run(prices,ledgers,outdir,signal_mode="MOM12")
    macd=run(prices,ledgers,outdir/"macd_2close",signal_mode="MACD")
    monthly=run(prices,ledgers,outdir/"mom12_monthly",signal_mode="MOM12_MONTHLY")
    benchmarks={a:run_fixed(prices,ledgers,a) for a in ASSETS}
    (outdir/"buy_hold_benchmarks.json").write_text(json.dumps(benchmarks,indent=2,default=str))
    blend=run_defensive_blend(prices,ledgers,outdir/"defensive_blend_75_25",signal_mode="DAILY_COMPOSITE")
    monthly_blend=run_defensive_blend(prices,ledgers,outdir/"monthly_defensive_blend_75_25",signal_mode="MONTHLY_SPY_XLP")
    monthly_sma_guard=run_defensive_blend(prices,ledgers,outdir/"monthly_sma50_guard_75_25",signal_mode="MONTHLY_SPY_XLP_SMA50_GUARD")
    monthly_ief100=run_defensive_blend(prices,ledgers,outdir/"monthly_ief100_defensive",signal_mode="MONTHLY_SPY_XLP_IEF100")
    (outdir/"defensive_blend_75_25_summary.json").write_text(json.dumps(blend,indent=2,default=str))
    (outdir/"monthly_defensive_blend_75_25_summary.json").write_text(json.dumps(monthly_blend,indent=2,default=str))
    (outdir/"monthly_sma50_guard_75_25_summary.json").write_text(json.dumps(monthly_sma_guard,indent=2,default=str))
    (outdir/"monthly_ief100_summary.json").write_text(json.dumps(monthly_ief100,indent=2,default=str))
    (outdir/"macd_2close_summary.json").write_text(json.dumps(macd,indent=2,default=str))
    (outdir/"mom12_monthly_summary.json").write_text(json.dumps(monthly,indent=2,default=str))
    print(json.dumps({"buy_hold_benchmarks":benchmarks,"defensive_blend":blend,"monthly_defensive_blend":monthly_blend,"monthly_sma50_guard":monthly_sma_guard,"monthly_ief100":monthly_ief100,"macd":macd,"monthly":monthly},indent=2,default=str))

if __name__=="__main__":
    main()
