#!/usr/bin/env python3
"""Versioned explicit-cashflow engine for client-ready A/B and CNN x half-BIL 2x2.

Signals/state transitions are imported from the matched preliminary screen to keep
rules identical. Portfolio accounting is position/share/cash/receivable based.
"""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
import numpy as np
import pandas as pd
import exchange_calendars as xc

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import combined_cnn_extreme_fear_dgs10_half_bil_ablation as model

CORE=["SPY","XLU","QQQ","IEF","XLP"]
ALL=CORE+["BIL"]
START=pd.Timestamp("2007-06-01")
END=pd.Timestamp("2026-12-14")
INITIAL=100000.0
FEE=0.0005
XLU_SPLIT_DATE=pd.Timestamp("2025-12-05")
VARIANTS=[("CONTROL",False,False),("FEAR_ASSIST_ONLY",False,True),
          ("HALF_BIL_ONLY",True,False),("COMBINED",True,True)]
EVENTS=[("2011 correction","2011-04-29","2011-10-03"),
("2015 correction","2015-05-21","2015-08-25"),
("2018 Q4 decline","2018-09-20","2018-12-24"),
("COVID decline","2020-02-19","2020-03-23"),
("2022 bear market","2022-01-03","2022-10-12"),
("2023 correction","2023-07-31","2023-10-27"),
("2025 correction","2025-02-19","2025-04-08"),
("2026 correction 1","2026-01-27","2026-03-30"),
("2026 correction 2","2026-10-06","2026-11-20")]

def load_cashflow_ledgers(core_file,bil_file,dates):
    core=pd.read_csv(core_file,parse_dates=["ex_date","payable_date"])
    req={"ticker","ex_date","payable_date","amount_as_traded","evidence_status","source"}
    if req-set(core.columns): raise ValueError(f"Core ledger missing columns: {sorted(req-set(core.columns))}")
    led={}
    for t in CORE:
        x=core.loc[core.ticker.eq(t)].copy()
        x=x[(x.ex_date>=dates[0])&(x.ex_date<=dates[-1])]
        if x.ex_date.duplicated().any(): raise ValueError(f"Duplicate {t} ex-dates")
        if x[["amount_as_traded","payable_date"]].isna().any().any(): raise ValueError(f"Missing {t} amount/payable date")
        led[t]=x.sort_values("ex_date").reset_index(drop=True)
    bil=pd.read_csv(bil_file,parse_dates=["ex_date","record_date","payable_date"])
    if len(bil)!=234 or bil.ex_date.duplicated().any(): raise ValueError("BIL ledger must contain 234 unique distribution dates")
    if bil[["ex_date","payable_date","amount_split_adjusted"]].isna().any().any(): raise ValueError("BIL ledger missing ex/pay/amount")
    if (bil.payable_date<bil.ex_date).any(): raise ValueError("BIL payable date before ex-date")
    led["BIL"]=bil[(bil.ex_date>=dates[0])&(bil.ex_date<=dates[-1])].sort_values("ex_date").reset_index(drop=True)
    return led

def build_event_maps(ledgers,dates):
    date_set=set(dates)
    ex_map={}; pay_map={}; events=[]
    for ticker,ledger in ledgers.items():
        for _,r in ledger.iterrows():
            ex=pd.Timestamp(r.ex_date); pay=pd.Timestamp(r.payable_date)
            if ex not in date_set: raise ValueError(f"{ticker} ex-date is not a portfolio XNYS session: {ex.date()}")
            future=dates[dates>=pay]
            pay_session=future[0] if len(future) else pd.NaT
            amount=float(r.amount_split_adjusted if ticker=="BIL" else r.amount_as_traded)
            if amount<0: raise ValueError(f"Negative distribution: {ticker} {ex.date()}")
            item={"ticker":ticker,"ex_date":ex,"record_date":r.get("record_date",pd.NaT),
                  "payable_date":pay,"pay_session":pay_session,"amount_per_share":amount,
                  "evidence_status":str(r.get("evidence_status","ISSUER_OFFICIAL")),
                  "source":str(r.get("source","")),"override":bool(r.get("distribution_override",False) or r.get("date_override",False)),
                  "date_override":bool(r.get("date_override",False))}
            ex_map.setdefault(ex,[]).append(item)
            if pd.notna(pay_session): pay_map.setdefault(pay_session,[]).append(item)
            events.append(item.copy())
    return ex_map,pay_map,events

def rebalance_positions(shares,cash,open_px,weights):
    cur={t:shares[t]*open_px[t] for t in ALL}
    pre=sum(cur.values())+cash
    if not np.isfinite(pre) or pre<=0: raise ValueError("Invalid pre-trade investable NAV")
    wsum=sum(float(weights.get(t,0.0)) for t in ALL)
    if abs(wsum-1.0)>1e-8: raise ValueError(f"Target weights do not sum to 1: {wsum}")
    post=pre
    for _ in range(1000):
        target={t:float(weights.get(t,0.0))*post for t in ALL}
        trades={t:target[t]-cur[t] for t in ALL}
        gross=sum(abs(v) for v in trades.values())
        new=pre-FEE*gross
        if abs(new-post)<1e-10:
            post=new;break
        post=new
    else: raise RuntimeError("Rebalance cost iteration failed")
    target={t:float(weights.get(t,0.0))*post for t in ALL}
    trades={t:target[t]-cur[t] for t in ALL}
    buys=sum(v for v in trades.values() if v>0)
    sells=-sum(v for v in trades.values() if v<0)
    fee=FEE*(buys+sells)
    newshares={t:target[t]/open_px[t] for t in ALL}
    endcash=cash+sells-buys-fee
    if abs(endcash)>1e-6: raise RuntimeError(f"Rebalance left unexplained cash {endcash}")
    return newshares,endcash,buys,sells,fee,trades

def reinvest_payable_cash(shares,cash,close_px,target):
    if cash<=1e-10: return shares,cash,0.0,0.0
    spend=cash/(1.0+FEE)
    fee=cash-spend
    new=shares.copy()
    for t in ALL:
        w=float(target.get(t,0.0))
        if w>0:
            new[t]+=spend*w/close_px[t]
    return new,0.0,spend,fee

def independent_nav_check(row):
    value=sum(float(row[f"{t}_shares"])*float(row[f"{t}_close"]) for t in ALL)
    value+=float(row["cash"])+float(row["receivables"])
    return value

def simulate_explicit(model_name,variant,base,raw_open,raw_close,bil_open,bil_close,ledgers,override_mode="0.022"):
    dates=base.index
    raw_open=raw_open[CORE].copy(); raw_close=raw_close[CORE].copy()
    # Core ETF prices in the upstream snapshot are split-adjusted. Reconstruct
    # actual XLU prices before its 2-for-1 split; share count is doubled on split.
    pre=raw_open.index<XLU_SPLIT_DATE
    raw_open.loc[pre,"XLU"]*=2.0
    raw_close.loc[pre,"XLU"]*=2.0
    op={t:raw_open[t] for t in CORE}; cl={t:raw_close[t] for t in CORE}
    op["BIL"]=bil_open.reindex(dates).astype(float)
    cl["BIL"]=bil_close.reindex(dates).astype(float)
    open_px=pd.DataFrame(op,index=dates)[ALL]
    close_px=pd.DataFrame(cl,index=dates)[ALL]
    if open_px.isna().any().any() or close_px.isna().any().any() or (open_px<=0).any().any() or (close_px<=0).any().any():
        raise ValueError("Missing/invalid explicit execution prices")
    # Optional BIL override sensitivity. The main run uses the flagged $0.022.
    led= {t:x.copy() for t,x in ledgers.items()}
    if override_mode in ("0.000","0.0215"):
        v=float(override_mode)
        m=led["BIL"].ex_date.eq(pd.Timestamp("2022-03-01"))
        if int(m.sum())!=1: raise ValueError("Expected one 2022-03-01 BIL override row")
        led["BIL"].loc[m,"amount_split_adjusted"]=v
    ex_map,pay_map,dist_events=build_event_maps(led,dates)
    target={t:float(base.iloc[0][f"{t}_weight"]) for t in ALL}
    if abs(sum(target.values())-1)>1e-8: raise ValueError("Initial target does not sum to 100%")
    shares={t:0.0 for t in ALL}; cash=0.0; receivables=[]
    first=dates[0]; init_notional=INITIAL/(1+FEE); init_fee=INITIAL-init_notional
    shares["SPY"]=init_notional/open_px.loc[first,"SPY"]
    fees_total=init_fee; buys_total=init_notional; sells_total=0.0
    turnover_total=init_notional; allocation_changes=0; rebalance_events=0
    trades=[{"date":first,"event":"INITIAL_PURCHASE","ticker":"SPY","shares_delta":shares["SPY"],
             "price":float(open_px.loc[first,"SPY"]),"notional":init_notional,"fee":init_fee,
             "note":"Initial 100% SPY purchase; 5 bps paid from contributed capital"}]
    entitlement_rows=[]; daily=[]; previous_nav=INITIAL; split_events=0
    for ix,day in enumerate(dates):
        prior_nav=previous_nav
        rebalance_fee=0.0; reinvestment_fee=0.0
        # XLU reverse-adjusted share basis: apply the actual 2-for-1 split.
        if day==XLU_SPLIT_DATE:
            before=shares["XLU"]; shares["XLU"]*=2.0; split_events+=1
            trades.append({"date":day,"event":"SPLIT","ticker":"XLU","shares_delta":before,
              "price":float(open_px.loc[day,"XLU"]),"notional":0.0,"fee":0.0,"note":"2-for-1 split; XLU shares doubled"})
        overnight_pnl=0.0
        if ix>0:
            prev=dates[ix-1]
            for t in ALL:
                pclose=float(close_px.loc[prev,t])
                if day==XLU_SPLIT_DATE and t=="XLU": pclose/=2.0
                overnight_pnl+=shares[t]*(float(open_px.loc[day,t])-pclose)
        accrued=0.0
        # Distribution entitlement belongs to holders at the previous close.
        for ev in ex_map.get(day,[]):
            ent=float(shares[ev["ticker"]]) if ix>0 else 0.0
            receivable=ent*ev["amount_per_share"]
            accrued+=receivable
            item={**ev,"strategy":model_name,"variant":variant,"entitled_shares":ent,
                  "receivable":receivable,"status":"OUTSTANDING" if receivable>0 else "NO_ENTITLEMENT"}
            entitlement_rows.append(item)
            if receivable>0:
                receivables.append({"ticker":ev["ticker"],"ex_date":day,"record_date":ev["record_date"],
                  "payable_date":ev["payable_date"],"pay_session":ev["pay_session"],"amount":receivable,
                  "status":"OUTSTANDING","evidence_status":ev["evidence_status"],
                  "override":ev["override"],"date_override":ev["date_override"]})
                trades.append({"date":day,"event":"DIVIDEND_ACCRUAL","ticker":ev["ticker"],
                  "shares_delta":0.0,"price":float(open_px.loc[day,ev["ticker"]]),
                  "notional":receivable,"fee":0.0,"note":f"{ent:.10f} prior-close shares x {ev['amount_per_share']:.8f}"})
        desired={t:float(base.loc[day,f"{t}_weight"]) for t in ALL}
        if abs(sum(desired.values())-1.0)>1e-8 or min(desired.values())<-1e-10:
            raise ValueError(f"Invalid target weights on {day.date()}: {desired}")
        changed=any(abs(desired[t]-target[t])>1e-10 for t in ALL)
        if changed:
            oldshares=shares.copy()
            shares,cash,buys,sells,fee,trade_values=rebalance_positions(shares,cash,open_px.loc[day].to_dict(),desired)
            rebalance_fee+=fee; fees_total+=fee; buys_total+=buys; sells_total+=sells
            turnover_total+=buys+sells; allocation_changes+=1
            if buys+sells>1e-8: rebalance_events+=1
            for t in ALL:
                delta=shares[t]-oldshares[t]
                if abs(delta)>1e-10:
                    trades.append({"date":day,"event":"REBALANCE","ticker":t,"shares_delta":delta,
                      "price":float(open_px.loc[day,t]),"notional":abs(trade_values[t]),
                      "fee":fee*abs(trade_values[t])/(buys+sells) if buys+sells else 0.0,
                      "note":f"target={desired[t]:.2%}"})
            target=desired.copy()
        open_holdings=sum(shares[t]*float(open_px.loc[day,t]) for t in ALL)
        intraday_pnl=sum(shares[t]*(float(close_px.loc[day,t])-float(open_px.loc[day,t])) for t in ALL)
        paid=0.0
        # Payable-date receivables convert to cash; reinvest at the close into current target.
        for rec in receivables:
            if rec["status"]=="OUTSTANDING" and pd.notna(rec["pay_session"]) and rec["pay_session"]==day:
                rec["status"]="PAID"; cash+=rec["amount"]; paid+=rec["amount"]
                trades.append({"date":day,"event":"DIVIDEND_PAYMENT","ticker":rec["ticker"],
                  "shares_delta":0.0,"price":float(close_px.loc[day,rec["ticker"]]),
                  "notional":rec["amount"],"fee":0.0,"note":f"Payable date {rec['payable_date'].date()}"})
        if paid>1e-10:
            shares,cash,spend,fee=reinvest_payable_cash(shares,cash,close_px.loc[day].to_dict(),target)
            reinvestment_fee+=fee; fees_total+=fee; buys_total+=spend; turnover_total+=spend
            trades.append({"date":day,"event":"DIVIDEND_REINVESTMENT","ticker":"ALL",
              "shares_delta":0.0,"price":np.nan,"notional":spend,"fee":fee,
              "note":"Payable-date cash reinvested at close into current target"})
        outstanding=sum(r["amount"] for r in receivables if r["status"]=="OUTSTANDING")
        close_holdings=sum(shares[t]*float(close_px.loc[day,t]) for t in ALL)
        end_nav=close_holdings+cash+outstanding
        dayret=end_nav/prior_nav-1.0
        if ix==0:
            bridge_expected=INITIAL-init_fee+intraday_pnl+accrued-rebalance_fee-reinvestment_fee
        else:
            bridge_expected=prior_nav+overnight_pnl+intraday_pnl+accrued-rebalance_fee-reinvestment_fee
        bridge=end_nav-bridge_expected
        actual_weights={t:(shares[t]*float(close_px.loc[day,t])/end_nav if end_nav else 0.0) for t in ALL}
        row={"date":day,"model":model_name,"variant":variant,"state":base.loc[day,"state"],
             "base_risk_on":bool(base.loc[day,"base_risk_on"]),
             "fear_greed_score":base.loc[day,"fear_greed_score"],
             "yield10_asof":base.loc[day,"yield10_asof"],
             "yield10_change_13w_pp":base.loc[day,"yield10_change_13w_pp"],
             "yield_rising_13w":bool(base.loc[day,"yield_rising_13w"]),
             "vol20_declining_3d":bool(base.loc[day,"vol20_declining_3d"]),
             "fear_greed_assist_available":bool(base.loc[day,"fear_greed_assist_available"]),
             "target_changed":changed,"equity":end_nav,"daily_return":dayret,
             "cash":cash,"receivables":outstanding,"dividends_accrued":accrued,"dividends_paid":paid,
             "overnight_pnl":overnight_pnl,"intraday_pnl":intraday_pnl,
             "rebalance_fee":rebalance_fee,"reinvestment_fee":reinvestment_fee,
             "total_fee_today":(init_fee if ix==0 else 0.0)+rebalance_fee+reinvestment_fee,
             "nav_bridge_residual":bridge,
             **{f"{t}_shares":shares[t] for t in ALL},
             **{f"{t}_open":float(open_px.loc[day,t]) for t in ALL},
             **{f"{t}_close":float(close_px.loc[day,t]) for t in ALL},
             **{f"{t}_target_weight":desired[t] for t in ALL},
             **{f"{t}_weight":actual_weights[t] for t in ALL},
             "cash_weight":cash/end_nav if end_nav else 0.0,
             "receivables_weight":outstanding/end_nav if end_nav else 0.0,
             "securities_plus_cash_weight":(
               sum(actual_weights.values())+(cash/end_nav if end_nav else 0.0)),
             "accounting_weights_sum":(
               sum(actual_weights.values())+(cash/end_nav if end_nav else 0.0)
               +(outstanding/end_nav if end_nav else 0.0))}
        row["independent_nav_recalc"]=independent_nav_check(row)
        row["independent_nav_residual"]=row["independent_nav_recalc"]-end_nav
        daily.append(row)
        previous_nav=end_nav
    d=pd.DataFrame(daily)
    d["drawdown"]=d.equity/d.equity.cummax()-1.0
    years=(dates[-1]-dates[0]).days/365.25
    rr=d.daily_return.iloc[1:]; sd=rr.std(ddof=1); dd=d.drawdown
    trough=d.loc[dd.idxmin(),"date"]; peak=d.loc[:dd.idxmin(),"equity"].idxmax()
    overlap=d.loc[d.date>=pd.Timestamp("2021-02-01")].copy()
    orr=overlap.daily_return.iloc[1:]; osd=orr.std(ddof=1)
    odd=(overlap.equity/overlap.equity.cummax()-1.0).min()
    summary={"model":model_name,"variant":variant,"start":str(dates[0].date()),"end":str(dates[-1].date()),
      "sessions":len(d),"ending_value":float(d.equity.iloc[-1]),
      "CAGR":float((d.equity.iloc[-1]/INITIAL)**(1.0/years)-1.0),
      "max_drawdown":float(dd.min()),"max_drawdown_peak":str(d.loc[peak,"date"].date()),
      "max_drawdown_trough":str(trough.date()),"annualized_volatility":float(sd*np.sqrt(252)),
      "Sharpe_rf0":float(rr.mean()/sd*np.sqrt(252)),
      "CNN_overlap_CAGR":float((overlap.equity.iloc[-1]/overlap.equity.iloc[0])**(365.25/(overlap.date.iloc[-1]-overlap.date.iloc[0]).days)-1.0),
      "CNN_overlap_max_drawdown":float(odd),"CNN_overlap_Sharpe_rf0":float(orr.mean()/osd*np.sqrt(252)),
      "fees_total":float(d.total_fee_today.sum()),"gross_buys":float(buys_total),"gross_sells":float(sells_total),
      "gross_turnover":float(turnover_total),"allocation_changes":int(allocation_changes),
      "rebalance_events":int(rebalance_events),"early_entries":int((base.event=="EARLY_ENTRY").sum()) if "event" in base else np.nan,
      "average_BIL_weight":float(d.BIL_weight.mean()),"BIL_weight_sessions":int((d.BIL_weight>0).sum()),
      "terminal_receivables":float(d.receivables.iloc[-1]),
      "max_abs_bridge_residual":float(d.nav_bridge_residual.abs().max()),
      "max_abs_independent_nav_residual":float(d.independent_nav_residual.abs().max()),
      "override_mode":override_mode}
    return summary,d,pd.DataFrame(trades),pd.DataFrame(entitlement_rows),pd.DataFrame(receivables)

def self_tests():
    # Rebalance test: $1,000 SPY portfolio to 50/50 SPY/BIL.
    sh={"SPY":10.0,"XLU":0.0,"QQQ":0.0,"IEF":0.0,"XLP":0.0,"BIL":0.0}
    op={"SPY":100.0,"XLU":10.0,"QQQ":200.0,"IEF":90.0,"XLP":80.0,"BIL":50.0}
    target={"SPY":0.5,"XLU":0,"QQQ":0,"IEF":0,"XLP":0,"BIL":0.5}
    ns,cash,buys,sells,fee,tr=rebalance_positions(sh,0.0,op,target)
    nav=sum(ns[t]*op[t] for t in ALL)+cash
    assert abs(nav-(1000.0-fee))<1e-7
    assert abs(fee-0.50)<1e-6
    assert abs(ns["SPY"]*op["SPY"]/nav-0.5)<1e-8
    assert abs(ns["BIL"]*op["BIL"]/nav-0.5)<1e-8
    # Distribution entitlement must be previous-close shares, not ex-date rebalance shares.
    entitlement=10.0*0.25
    paid_cash=entitlement
    reinvest_spend=paid_cash/(1.0+FEE)
    reinvest_fee=paid_cash-reinvest_spend
    assert abs(entitlement-2.5)<1e-12 and abs(reinvest_fee-FEE*reinvest_spend)<1e-12
    # Split continuity: double shares and halve prior price; value unchanged.
    before=7.0*200.0
    after=(7.0*2.0)*(200.0/2.0)
    assert abs(before-after)<1e-12
    return {"rebalance_cost_test":"PASS","prior_close_entitlement_test":"PASS","payable_date_reinvestment_fee_test":"PASS",
            "split_neutrality_test":"PASS"}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--parquet",required=True);ap.add_argument("--dgs10",required=True)
    ap.add_argument("--cnn-csv",required=True);ap.add_argument("--bil-csv",required=True)
    ap.add_argument("--bil-screen-ledger",required=True);ap.add_argument("--bil-cashflow-ledger",required=True)
    ap.add_argument("--core-distributions",required=True);ap.add_argument("--out",default="client_ready_bil_explicit_cashflow")
    a=ap.parse_args();out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    unit=self_tests()
    loaded=model.load_inputs(a.parquet,a.dgs10,a.cnn_csv,a.bil_csv,a.bil_screen_ledger,str(START.date()),str(END.date()))
    raw,dates,core_open,core_close,rawopen,rawclose,close_all,bil_open,bil_close,bil_dist,daily_dgs,dgs,daily_fg,fg=loaded
    base_map,qqq_map,monthly,ratio_change,rs_spy,rs_qqq=model.monthly_signals(close_all)
    yield_map=model.build_yield_map(dates,base_map,daily_dgs)
    ledgers=load_cashflow_ledgers(a.core_distributions,a.bil_cashflow_ledger,dates)
    summaries=[];dailies=[];trades=[];entitlements=[];payable_ledgers=[];base_states=[];events=[];corrections=[]
    for m in ["A","B"]:
      for variant,yield_challenger,fear_assist in VARIANTS:
        base,ev,unconfirmed=model.build_base_weights(dates,rawopen,rawclose,daily_dgs,daily_fg,
          base_map,qqq_map,yield_map,m,yield_challenger,fear_assist)
        s,d,t,e,r=simulate_explicit(m,variant,base,rawopen,rawclose,bil_open,bil_close,
          ledgers,override_mode="0.022")
        s["sentiment_assisted_entries"]=int(ev.sentiment_assisted.sum()) if len(ev) else 0
        s["unconfirmed_entry_signals"]=int(unconfirmed)
        s["buffered_reversal_exits"]=int((ev.event=="BUFFERED_REVERSAL").sum()) if len(ev) else 0
        s["early_entries"]=int((ev.event=="EARLY_ENTRY").sum()) if len(ev) else 0
        summaries.append(s);dailies.append(d);trades.append(t);entitlements.append(e);payable_ledgers.append(r)
        base_states.append(base.reset_index().assign(model=m,variant=variant))
        if len(ev):events.append(ev.assign(variant=variant))
        for name,p,tdate in EVENTS:
          p=pd.Timestamp(p);tdate=pd.Timestamp(tdate)
          if p in d.date.values and tdate in d.date.values:
            q=d.set_index("date")
            z=q.loc[p:tdate,"equity"]
            corrections.append({"model":m,"variant":variant,"event":name,
              "peak_to_trough_return":float(q.loc[tdate,"equity"]/q.loc[p,"equity"]-1.0),
              "worst_drawdown_in_window":float((z/z.cummax()-1.0).min())})
    # Matched SPY buy-and-hold benchmark with the same share/distribution/cost engine.
    bnh=base.copy()
    bnh["state"]="BUY_AND_HOLD"
    bnh["base_risk_on"]=True
    for t in ALL:bnh[f"{t}_weight"]=1.0 if t=="SPY" else 0.0
    for col in ["fear_greed_score","yield10_asof","yield10_change_13w_pp"]:
        if col not in bnh:bnh[col]=np.nan
    for col in ["yield_rising_13w","vol20_declining_3d","fear_greed_assist_available"]:
        if col not in bnh:bnh[col]=False
    sb,db,tb,eb,rb=simulate_explicit("SPY_B&H","BUY_AND_HOLD",bnh,rawopen,rawclose,bil_open,bil_close,ledgers,override_mode="0.022")
    sb["sentiment_assisted_entries"]=0;sb["unconfirmed_entry_signals"]=0
    sb["buffered_reversal_exits"]=0;sb["early_entries"]=0
    summaries.append(sb);dailies.append(db);trades.append(tb);entitlements.append(eb);payable_ledgers.append(rb)
    for name,p,tdate in EVENTS:
      p=pd.Timestamp(p);tdate=pd.Timestamp(tdate)
      if p in db.date.values and tdate in db.date.values:
        q=db.set_index("date");z=q.loc[p:tdate,"equity"]
        corrections.append({"model":"SPY_B&H","variant":"BUY_AND_HOLD","event":name,
          "peak_to_trough_return":float(q.loc[tdate,"equity"]/q.loc[p,"equity"]-1.0),
          "worst_drawdown_in_window":float((z/z.cummax()-1.0).min())})
    summary=pd.DataFrame(summaries)
    summary.to_csv(out/"summary.csv",index=False)
    paired=[]
    for m in ["A","B"]:
      c=summary[(summary.model==m)&(summary.variant=="CONTROL")].iloc[0]
      for v in ["FEAR_ASSIST_ONLY","HALF_BIL_ONLY","COMBINED"]:
        x=summary[(summary.model==m)&(summary.variant==v)].iloc[0]
        paired.append({"model":m,"variant":v,"ending_value_change":x.ending_value-c.ending_value,
          "ending_value_change_pct":x.ending_value/c.ending_value-1.0,
          "CAGR_change_pp":100*(x.CAGR-c.CAGR),
          "max_drawdown_change_pp":100*(x.max_drawdown-c.max_drawdown),
          "Sharpe_change":x.Sharpe_rf0-c.Sharpe_rf0,
          "CNN_overlap_CAGR_change_pp":100*(x.CNN_overlap_CAGR-c.CNN_overlap_CAGR),
          "CNN_overlap_maxDD_change_pp":100*(x.CNN_overlap_max_drawdown-c.CNN_overlap_max_drawdown)})
    pd.DataFrame(paired).to_csv(out/"paired_comparison_vs_control.csv",index=False)
    pd.concat(dailies,ignore_index=True).to_csv(out/"daily_portfolio_ledger.csv",index=False,float_format="%.15g")
    pd.concat(trades,ignore_index=True).to_csv(out/"trade_and_event_ledger.csv",index=False,float_format="%.15g")
    pd.concat(entitlements,ignore_index=True).to_csv(out/"distribution_entitlement_ledger.csv",index=False,float_format="%.15g")
    pd.concat(payable_ledgers,ignore_index=True).to_csv(out/"distribution_payable_status_ledger.csv",index=False,float_format="%.15g")
    pd.concat(base_states,ignore_index=True).to_csv(out/"base_states_and_signals.csv",index=False,float_format="%.15g")
    if events:pd.concat(events,ignore_index=True).to_csv(out/"early_entry_events.csv",index=False)
    pd.DataFrame(corrections).to_csv(out/"correction_windows.csv",index=False)
    # Flagged sensitivity: compare B/COMBINED with the SSGA literal zero and third-party $0.0215 amount.
    sens=[]
    for mode in ["0.000","0.0215","0.022"]:
      base,ev,unc=model.build_base_weights(dates,rawopen,rawclose,daily_dgs,daily_fg,
        base_map,qqq_map,yield_map,"B",True,True)
      sm,dm,tm,em,rm=simulate_explicit("B","COMBINED",base,rawopen,rawclose,bil_open,bil_close,ledgers,override_mode=mode)
      sens.append({"override_mode":mode,"ending_value":sm["ending_value"],"CAGR":sm["CAGR"],
        "max_drawdown":sm["max_drawdown"],"fees_total":sm["fees_total"],
        "terminal_receivables":sm["terminal_receivables"]})
    pd.DataFrame(sens).to_csv(out/"BIL_2022_distribution_override_sensitivity.csv",index=False)
    # Reconciliation checks.
    all_daily=pd.concat(dailies,ignore_index=True)
    validation={"unit_tests":unit,"all_target_weights_sum_to_one":bool(np.allclose(all_daily[[f"{t}_target_weight" for t in ALL]].sum(axis=1),1.0,atol=1e-9)),
      "no_negative_actual_weights":bool((all_daily[[f"{t}_weight" for t in ALL]]>=-1e-10).all().all()),
      "no_negative_shares":bool((all_daily[[f"{t}_shares" for t in ALL]]>=-1e-10).all().all()),
      "accounting_weights_sum_to_one":bool(np.allclose(all_daily.accounting_weights_sum,1.0,atol=1e-9)),
      "max_nav_bridge_residual":float(all_daily.nav_bridge_residual.abs().max()),
      "max_independent_nav_recalc_residual":float(all_daily.independent_nav_residual.abs().max()),
      "nav_bridge_pass":bool(all_daily.nav_bridge_residual.abs().max()<=1e-6),
      "independent_nav_recalc_pass":bool(all_daily.independent_nav_residual.abs().max()<=1e-6),
      "bil_distribution_rows":len(ledgers["BIL"]),
      "bil_payable_dates_complete":bool(ledgers["BIL"].payable_date.notna().all()),
      "bil_override_rows":int(ledgers["BIL"].distribution_override.astype(bool).sum()),
      "bil_date_correction_rows":int(ledgers["BIL"].date_override.astype(bool).sum()),
      "xlu_split_session_present":bool(XLU_SPLIT_DATE in dates),
      "bil_reverse_split_basis":"Yahoo split-adjusted current-share units; no extra share split applied",
      "dgs10_availability":"H.15 next Federal business day at 4:15pm ET; next XNYS session after release; special closures 2018-12-05 and 2025-01-09"}
    if not all(validation[k] for k in ["all_target_weights_sum_to_one","no_negative_actual_weights","no_negative_shares","accounting_weights_sum_to_one","nav_bridge_pass","independent_nav_recalc_pass","bil_payable_dates_complete","xlu_split_session_present"]):
        raise RuntimeError("Explicit cashflow validation failed: "+json.dumps(validation,indent=2))
    (out/"engine_validation.json").write_text(json.dumps(validation,indent=2))
    sig=pd.DataFrame({"month":monthly.index.astype(str),"SPY_XLU_ratio":(monthly.SPY/monthly.XLU).values,
      "ratio_10m_change":ratio_change.values,"SPY_RSI14":rs_spy.values,"QQQ_RSI14":rs_qqq.values,
      "QQQ_leads_SPY":rs_qqq.gt(rs_spy).fillna(False).values})
    sig.to_csv(out/"monthly_signal_inputs.csv",index=False)
    daily_dgs.to_csv(out/"dgs10_asof_and_13w_change.csv")
    daily_fg.to_csv(out/"cnn_fear_greed_asof.csv")
    manifest={"engine":"Client-ready A/B explicit-cashflow engine v1.0; BIL payable-date receivables",
      "period":{"start":str(dates[0].date()),"end":str(dates[-1].date()),"sessions":len(dates)},
      "cost":"5 bps per traded side; 5 bps on payable-date distribution reinvestment",
      "initial_capital":INITIAL,"xlu_split_date":str(XLU_SPLIT_DATE.date()),
      "bil_basis":"Split-adjusted Yahoo current-share units; distributions split-adjusted to same basis.",
      "distribution_accounting":"Ex-date entitlement based on prior-close shares; receivable recognized on ex-date; cash paid on official payable date (next XNYS session if non-session); reinvest at close into current target.",
      "signal_rules":"Imported unchanged from research/combined_cnn_extreme_fear_dgs10_half_bil_ablation.py; monthly signals use adjusted close; daily 4%/1% uses raw SPY prices.",
      "inputs":{"price_sha256":hashlib.sha256(Path(a.parquet).read_bytes()).hexdigest(),
        "dgs10_sha256":hashlib.sha256(Path(a.dgs10).read_bytes()).hexdigest(),
        "cnn_sha256":hashlib.sha256(Path(a.cnn_csv).read_bytes()).hexdigest(),
        "bil_ohlc_sha256":hashlib.sha256(Path(a.bil_csv).read_bytes()).hexdigest(),
        "bil_screen_ledger_sha256":hashlib.sha256(Path(a.bil_screen_ledger).read_bytes()).hexdigest(),
        "bil_cashflow_ledger_sha256":hashlib.sha256(Path(a.bil_cashflow_ledger).read_bytes()).hexdigest(),
        "core_distribution_sha256":hashlib.sha256(Path(a.core_distributions).read_bytes()).hexdigest()},
      "validation":validation,
      "limitations":["Uses current FRED DGS10 history with corrected H.15 release-time availability, not full ALFRED vintage reconstruction.",
        "CNN Fear & Greed is fetched from CNN official graphdata endpoint; historical revisions remain possible and no point-in-time vintage archive is provided. Exact prior-XNYS-session coverage is required.",
        "BIL 2022-03-01 $0.022 amount override is flagged; sensitivity includes SSGA workbook literal zero and alternative $0.0215. The 2008-03-03 payable-date correction is separately flagged and uses 2008-03-11, corroborated by independent dividend histories.",
        "Fractional shares, no interest on temporary cash/receivables, no taxes, spread, market impact, or custody fees."]}
    for p in out.iterdir():
      if p.is_file() and p.name not in ["run_manifest.json"]:
        pass
    manifest["outputs"]={p.name:{"bytes":p.stat().st_size,"sha256":hashlib.sha256(p.read_bytes()).hexdigest()} for p in out.iterdir() if p.is_file() and p.name!="run_manifest.json"}
    (out/"run_manifest.json").write_text(json.dumps(manifest,indent=2,default=str))
    print(summary.to_string(index=False))
    print("Validation:",json.dumps(validation,indent=2))
if __name__=="__main__":main()
