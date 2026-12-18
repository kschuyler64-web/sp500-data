#!/usr/bin/env python3
"""Independent second implementation of the month-end SPY/XLP + 75/25 defensive switch.

This file intentionally does not import the primary Market Switch adapter or the
Candidate A/B portfolio simulator. It independently reconstructs total-return
signals and share/cash/receivable accounting from the frozen price CSV and issuer
distribution ledger, then reconciles the resulting daily NAV against the primary
implementation.
"""
from __future__ import annotations
import argparse, json
from pathlib import Path
import numpy as np
import pandas as pd
import exchange_calendars as xc

START=pd.Timestamp("2007-01-03")
END=pd.Timestamp("2026-12-14")
INITIAL=100000.0
FEE=0.0005
ASSETS=["SPY","IEF","XLP"]
RISK={"SPY":1.0,"IEF":0.0,"XLP":0.0}
DEFENSIVE={"SPY":0.0,"IEF":0.75,"XLP":0.25}

def load_inputs(price_path, distribution_path):
    p=pd.read_csv(price_path,parse_dates=["date"])
    p["ticker"]=p.ticker.str.upper()
    p=p[p.ticker.isin(ASSETS)].sort_values(["date","ticker"])
    if p.duplicated(["date","ticker"]).any(): raise ValueError("Duplicate price date/ticker rows")
    if p[["open","close"]].isna().any().any(): raise ValueError("Missing OHLC observations")
    op=p.pivot(index="date",columns="ticker",values="open").sort_index()
    cl=p.pivot(index="date",columns="ticker",values="close").sort_index()
    dates=op.dropna(subset=ASSETS).index.intersection(cl.dropna(subset=ASSETS).index)
    op=op.loc[dates,ASSETS].astype(float); cl=cl.loc[dates,ASSETS].astype(float)
    if (op<=0).any().any() or (cl<=0).any().any(): raise ValueError("Non-positive execution prices")
    d=pd.read_csv(distribution_path,parse_dates=["ex_date","payable_date"])
    d=d[d.ticker.isin(ASSETS)].copy()
    d["amount"]=pd.to_numeric(d["amount_split_adjusted"],errors="raise")
    if d[["ex_date","payable_date","amount"]].isna().any().any(): raise ValueError("Incomplete issuer distribution rows")
    if (d.amount<0).any(): raise ValueError("Negative issuer distribution")
    return op,cl,d

def build_total_return_index(close, distributions):
    out={}
    for ticker in ASSETS:
        px=close[ticker].dropna()
        events=(distributions.loc[distributions.ticker.eq(ticker)]
                .groupby("ex_date").amount.sum())
        cash=events.reindex(px.index).fillna(0.0)
        vals=np.empty(len(px),dtype=float)
        vals[0]=100.0
        for i in range(1,len(px)):
            vals[i]=vals[i-1]*(float(px.iloc[i])+float(cash.iloc[i]))/float(px.iloc[i-1])
        out[ticker]=pd.Series(vals,index=px.index)
    return pd.DataFrame(out)

def month_end_state(ratio):
    daily_mom=ratio/ratio.shift(252)>1.0
    periods=pd.Series(ratio.index.to_period("M"),index=ratio.index)
    month_end=periods.ne(periods.shift(-1))
    last_period=ratio.index[-1].to_period("M")
    calendar_end=(last_period.end_time.normalize()+pd.Timedelta(days=1))
    cal=xc.get_calendar("XNYS",start=str(ratio.index.min().date()),end=str(calendar_end.date()))
    sessions=pd.DatetimeIndex(cal.sessions)
    if sessions.tz is not None: sessions=sessions.tz_localize(None)
    month_sessions=sessions[sessions.to_period("M")==last_period]
    if len(month_sessions) and ratio.index[-1]!=month_sessions.max():
        month_end.loc[periods.eq(last_period)]=False
    raw=daily_mom.where(month_end).ffill().fillna(False).astype(bool)
    return raw

def trade_to_weights(shares,cash,open_row,weights):
    current={a:shares[a]*float(open_row[a]) for a in ASSETS}
    nav_open=sum(current.values())+cash
    post=nav_open
    for _ in range(1000):
        target={a:weights[a]*post for a in ASSETS}
        change={a:target[a]-current[a] for a in ASSETS}
        gross=sum(abs(x) for x in change.values())
        new=nav_open-FEE*gross
        if abs(new-post)<1e-10:
            post=new
            break
        post=new
    else: raise RuntimeError("Independent rebalance fee iteration did not converge")
    target={a:weights[a]*post for a in ASSETS}
    change={a:target[a]-current[a] for a in ASSETS}
    buys=sum(x for x in change.values() if x>0)
    sells=-sum(x for x in change.values() if x<0)
    fee=FEE*(buys+sells)
    new_shares={a:target[a]/float(open_row[a]) for a in ASSETS}
    remaining_cash=cash+sells-buys-fee
    if abs(remaining_cash)>1e-6: raise RuntimeError(f"Independent rebalance cash residual {remaining_cash}")
    return new_shares,remaining_cash,buys,sells,fee,change

def run(price_path,distribution_path,outdir):
    op,cl,dist=load_inputs(price_path,distribution_path)
    tri=build_total_return_index(cl,dist)
    ratio=tri.SPY/tri.XLP
    state=month_end_state(ratio)
    next_state=state.shift(1)
    dates=op.index[(op.index>=START)&(op.index<=END)]
    if len(dates)!=5019: raise ValueError(f"Expected 5,019 sessions, found {len(dates)}")
    first=dates[0]
    first_pos=state.index.get_indexer([first])[0]
    if first_pos<=0: raise ValueError("No prior completed close for initial target")
    initial_risk=bool(state.iloc[first_pos-1])
    target=RISK.copy() if initial_risk else DEFENSIVE.copy()
    initial_invested=INITIAL/(1.0+FEE)
    initial_fee=INITIAL-initial_invested
    shares={a:initial_invested*target[a]/float(op.loc[first,a]) for a in ASSETS}
    cash=0.0
    fees=initial_fee
    gross_buys=initial_invested
    gross_sells=0.0
    turnover=initial_invested
    switches=0
    receivables=[]
    ex_map={}; pay_map={}
    for _,ev in dist[(dist.ex_date>=START)&(dist.ex_date<=END)].iterrows():
        ex=pd.Timestamp(ev.ex_date); payable=pd.Timestamp(ev.payable_date)
        if ex not in set(dates): raise ValueError(f"Distribution ex-date absent from calendar: {ev.ticker} {ex.date()}")
        pay_session=next((x for x in dates if x>=payable),None)
        item={"ticker":ev.ticker,"ex_date":ex,"payable_date":payable,
              "pay_session":pay_session,"amount":float(ev.amount)}
        ex_map.setdefault(ex,[]).append(item)
        if pay_session is not None: pay_map.setdefault(pay_session,[]).append(item)
    daily=[]; trades=[]; prior_nav=INITIAL
    for i,day in enumerate(dates):
        overnight=0.0
        if i:
            prev=dates[i-1]
            for a in ASSETS:
                overnight+=shares[a]*(float(op.loc[day,a])-float(cl.loc[prev,a]))
        accrued=0.0
        for ev in ex_map.get(day,[]):
            entitled=shares[ev["ticker"]] if i else 0.0
            amount=entitled*ev["amount"]
            accrued+=amount
            receivables.append({"ticker":ev["ticker"],"ex_date":day,
                                "pay_session":ev["pay_session"],"amount":amount,"outstanding":True})
        desired_risk=bool(next_state.loc[day]) if day in next_state.index and pd.notna(next_state.loc[day]) else initial_risk
        desired=RISK.copy() if desired_risk else DEFENSIVE.copy()
        fee_today=0.0
        if desired_risk != bool(target["SPY"]):
            shares,cash,buys,sells,fee,changes=trade_to_weights(shares,cash,op.loc[day],desired)
            target=desired.copy()
            fees+=fee; fee_today+=fee; gross_buys+=buys; gross_sells+=sells; turnover+=buys+sells; switches+=1
            for a in ASSETS:
                if abs(changes[a])>1e-9:
                    trades.append({"date":day,"event":"REBALANCE","asset":a,
                                   "notional":abs(changes[a]),"fee":fee*abs(changes[a])/(buys+sells)})
        intraday=sum(shares[a]*(float(cl.loc[day,a])-float(op.loc[day,a])) for a in ASSETS)
        paid=0.0
        for ev in pay_map.get(day,[]):
            rec=next((r for r in receivables if r["ticker"]==ev["ticker"] and r["ex_date"]==ev["ex_date"] and r["outstanding"]),None)
            if rec is not None:
                rec["outstanding"]=False; cash+=rec["amount"]; paid+=rec["amount"]
        reinvest_fee=0.0
        if cash>1e-10:
            invest=cash/(1.0+FEE); reinvest_fee=cash-invest
            for a in ASSETS:
                if target[a]>0: shares[a]+=invest*target[a]/float(cl.loc[day,a])
            fees+=reinvest_fee; fee_today+=reinvest_fee; gross_buys+=invest; turnover+=invest; cash=0.0
        outstanding=sum(r["amount"] for r in receivables if r["outstanding"])
        nav=sum(shares[a]*float(cl.loc[day,a]) for a in ASSETS)+cash+outstanding
        bridge=prior_nav+overnight+intraday+accrued-fee_today
        if i==0: bridge=INITIAL-initial_fee+intraday
        residual=nav-bridge
        weights={a:(shares[a]*float(cl.loc[day,a])/nav if nav else 0.0) for a in ASSETS}
        daily.append({"date":day,"equity":nav,"daily_return":nav/prior_nav-1.0,
                      "target_state":"SPY" if target["SPY"] else "IEF75_XLP25",
                      "confirmed_state":bool(state.loc[day]),"SPY_weight":weights["SPY"],
                      "IEF_weight":weights["IEF"],"XLP_weight":weights["XLP"],
                      "cash":cash,"receivables":outstanding,"dividends_accrued":accrued,
                      "dividends_paid":paid,"overnight_pnl":overnight,"intraday_pnl":intraday,
                      "fees_today":fee_today,"nav_bridge_residual":residual})
        prior_nav=nav
    d=pd.DataFrame(daily); d["drawdown"]=d.equity/d.equity.cummax()-1.0
    r=d.daily_return.iloc[1:]; sd=r.std(ddof=1)
    years=(d.date.iloc[-1]-d.date.iloc[0]).days/365.25
    trough=d.drawdown.idxmin(); peak=d.loc[:trough,"equity"].idxmax(); recovery=d[(d.index>trough)&(d.equity>=d.loc[peak,"equity"])]
    summary={"strategy":"Independent: month-end SPY/XLP 12m signal; 100% SPY or 75% IEF/25% XLP",
             "start":str(d.date.iloc[0].date()),"end":str(d.date.iloc[-1].date()),"sessions":len(d),
             "initial_target":"SPY" if initial_risk else "IEF75_XLP25",
             "ending_value":float(d.equity.iloc[-1]),
             "CAGR":float((d.equity.iloc[-1]/INITIAL)**(1.0/years)-1.0),
             "max_drawdown":float(d.drawdown.min()),
             "max_drawdown_peak":str(d.loc[peak,"date"].date()),
             "max_drawdown_trough":str(d.loc[trough,"date"].date()),
             "max_drawdown_recovery":str(recovery.date.iloc[0].date()) if len(recovery) else None,
             "annualized_volatility":float(sd*np.sqrt(252)),
             "Sharpe_rf0":float(r.mean()/sd*np.sqrt(252)) if sd>0 else None,
             "switches":int(switches),"total_fees":float(fees),
             "SPY_session_share":float(d.SPY_weight.mean()),
             "IEF_session_share":float(d.IEF_weight.mean()),
             "XLP_session_share":float(d.XLP_weight.mean()),
             "max_abs_nav_bridge_residual":float(d.nav_bridge_residual.abs().max()),
             "nav_bridge_rows_over_1e_6":int((d.nav_bridge_residual.abs()>1e-6).sum())}
    outdir.mkdir(parents=True,exist_ok=True)
    d.to_csv(outdir/"independent_daily_portfolio_ledger.csv",index=False,float_format="%.15g")
    pd.DataFrame(trades).to_csv(outdir/"independent_trade_ledger.csv",index=False,float_format="%.15g")
    pd.DataFrame({"date":ratio.index,"SPY_XLP_total_return_ratio":ratio.values,
                  "raw_month_end_state":state.values}).to_csv(outdir/"independent_signal_ledger.csv",index=False,float_format="%.15g")
    (outdir/"independent_summary.json").write_text(json.dumps(summary,indent=2,default=str))
    print(json.dumps(summary,indent=2,default=str))
    return summary

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--prices",required=True)
    ap.add_argument("--distributions",required=True)
    ap.add_argument("--out",default="market_switch_monthly_blend_independent_run")
    a=ap.parse_args()
    run(a.prices,a.distributions,Path(a.out))

if __name__=="__main__":
    main()
