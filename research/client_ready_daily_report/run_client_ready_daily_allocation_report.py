#!/usr/bin/env python3
from pathlib import Path
import duckdb, pandas as pd, numpy as np, json, hashlib
I=Path("input"); O=Path("output"); O.mkdir(exist_ok=True)
PRICE=I/"prices.parquet"
con=duckdb.connect()
p=str(PRICE.resolve()).replace("'","''")
tickers=["SPY","XLU","QQQ","IEF","XLP"]
sql=",".join("'"+x+"'" for x in tickers)
# ETF source inspection already established Yahoo is the only source and is current
# for all five tickers through 2026-12-14. Keep that explicit rather than mixing sources.
raw=con.execute(f"""
 SELECT CAST(date AS DATE) date,upper(ticker) ticker,
        CAST(open AS DOUBLE) open,CAST(high AS DOUBLE) high,
        CAST(low AS DOUBLE) low,CAST(close AS DOUBLE) close,
        CAST(adj_close AS DOUBLE) adj_close,
        CAST(dividends AS DOUBLE) dividends,
        CAST(stock_splits AS DOUBLE) stock_splits,
        CAST(source AS VARCHAR) source
 FROM read_parquet('{p}')
 WHERE upper(ticker) IN ({sql}) AND lower(source)='yahoo'
 ORDER BY date,ticker
""").df()
raw['date']=pd.to_datetime(raw['date'])
assert set(raw.ticker.unique())==set(tickers),raw.ticker.unique()
assert raw.groupby("ticker").date.max().nunique()==1,raw.groupby("ticker").date.max()
assert pd.Timestamp(raw.groupby("ticker").date.max().iloc[0])==pd.Timestamp("2026-12-14"),raw.groupby("ticker").date.max()
assert not raw.duplicated(["date","ticker"]).any()
assert raw[["open","high","low","close","adj_close"]].notna().all().all()
source_report=raw.groupby(["ticker","source"]).agg(rows=("date","size"),first_date=("date","min"),last_date=("date","max")).reset_index()
source_report.to_csv(O/"source_coverage.csv",index=False)
wide={c:raw.pivot(index="date",columns="ticker",values=c).sort_index() for c in ["open","high","low","close","adj_close"]}
calendar=wide["close"].dropna(subset=tickers).index
calendar=calendar[calendar>=pd.Timestamp("2007-01-03")]
rawclose=wide["close"].loc[calendar]
rawopen=wide["open"].loc[calendar]
adj=wide["adj_close"]

# Latest fully completed month-end; exclude the partial current month.
latest_daily=calendar[-1]
month_all=adj[tickers].resample("ME").last().dropna()
month_all=month_all.loc[month_all.index.to_period("M") < latest_daily.to_period("M")]
ratio=month_all.SPY/month_all.XLU
ratio_change=ratio/ratio.shift(10)-1
base_signal=ratio_change.gt(0).where(ratio_change.notna())

def wilder_rsi(series,n=14):
    s=series.dropna()
    delta=s.diff(); up=delta.clip(lower=0); down=(-delta).clip(lower=0)
    out=pd.Series(np.nan,index=s.index,dtype=float)
    if len(s)<=n:return out
    ag=float(up.iloc[1:n+1].mean()); al=float(down.iloc[1:n+1].mean())
    def val(g,l):
        if l==0:return 100.0 if g>0 else 50.0
        return 100-100/(1+g/l)
    out.iloc[n]=val(ag,al)
    for j in range(n+1,len(s)):
        ag=((n-1)*ag+float(up.iloc[j]))/n
        al=((n-1)*al+float(down.iloc[j]))/n
        out.iloc[j]=val(ag,al)
    return out
rsi_spy=wilder_rsi(month_all.SPY,14)
rsi_qqq=wilder_rsi(month_all.QQQ,14)
qqq_leads=rsi_qqq.gt(rsi_spy).fillna(False)
base_by_period={d.to_period("M"):v for d,v in base_signal.items()}
qqq_by_period={d.to_period("M"):bool(v) for d,v in qqq_leads.items()}

spy=rawclose.SPY.astype(float)
vol20=spy.pct_change().rolling(20).std(ddof=1)*np.sqrt(252)
vol_gate=(vol20<vol20.shift(3)).fillna(False)
vol_change=vol20/vol20.shift(3)-1

def weights_for(risk_on,q_lead,overlay):
    if not risk_on:return {"SPY":0.,"QQQ":0.,"IEF":.75,"XLP":.25}
    use_q=overlay and q_lead
    return {"SPY":0. if use_q else 1.,"QQQ":1. if use_q else 0.,"IEF":0.,"XLP":0.}

def build(overlay):
    state="MONTHLY_RISK_ON"; base_risk_on=True
    current={"SPY":1.,"QQQ":0.,"IEF":0.,"XLP":0.}
    saved=None; entry_fill=None; armed=True; running_low=np.inf; rearm_ref=None
    pending_entry=False; pending_exit=False; exit_signal_date=None; exit_signal_close=None
    rows=[]; events=[]
    for i,day in enumerate(calendar):
        prev=calendar[i-1] if i else None
        if i and day.to_period("M")!=prev.to_period("M"):
            period=prev.to_period("M")
            b=base_by_period.get(period,np.nan)
            if pd.notna(b):
                base_risk_on=bool(b)
                if base_risk_on:
                    current=weights_for(True,qqq_by_period.get(period,False),overlay)
                    if state in ("EARLY_ACTIVE","EARLY_ENTRY_PENDING","EXIT_PENDING"):
                        events.append({"date":day.date().isoformat(),"event":"monthly_risk_on_override"})
                    state="MONTHLY_RISK_ON"; saved=None; entry_fill=None
                    armed=True; running_low=np.inf; rearm_ref=None
                    pending_entry=False; pending_exit=False; exit_signal_date=None; exit_signal_close=None
                elif state not in ("EARLY_ACTIVE","EXIT_PENDING","EARLY_ENTRY_PENDING"):
                    current={"SPY":0.,"QQQ":0.,"IEF":.75,"XLP":.25}
                    state="DEFENSIVE"
        if pending_entry and not base_risk_on and state=="EARLY_ENTRY_PENDING":
            saved=current.copy()
            current={k:.5*v for k,v in saved.items()}; current["SPY"]+=.5
            entry_fill=float(rawopen.loc[day,"SPY"])
            state="EARLY_ACTIVE"; pending_entry=False
            events.append({"date":day.date().isoformat(),"event":"early_entry","fill":entry_fill,"signal_date":prev.date().isoformat()})
        if pending_exit and state=="EXIT_PENDING":
            current=saved.copy(); state="DEFENSIVE"
            events.append({"date":day.date().isoformat(),"event":"early_exit","fill":float(rawopen.loc[day,"SPY"]),
                           "signal_date":exit_signal_date.date().isoformat(),"signal_close":exit_signal_close})
            armed=False; rearm_ref=float(exit_signal_close); running_low=np.inf
            saved=None; entry_fill=None; pending_exit=False; exit_signal_date=None; exit_signal_close=None
        row={"date":day,"state":state,"base_risk_on":base_risk_on,**{k+"_weight":v for k,v in current.items()},
             "running_low":running_low if np.isfinite(running_low) else np.nan,
             "entry_fill":entry_fill if entry_fill is not None else np.nan,
             "vol20":float(vol20.loc[day]) if pd.notna(vol20.loc[day]) else np.nan,
             "vol20_3d_prior":float(vol20.shift(3).loc[day]) if pd.notna(vol20.shift(3).loc[day]) else np.nan,
             "vol20_declining_3d":bool(vol_gate.loc[day])}
        rows.append(row)
        if i==len(calendar)-1: continue
        close_today=float(rawclose.loc[day,"SPY"])
        if not base_risk_on and state=="DEFENSIVE" and not pending_entry and not pending_exit:
            if not armed and close_today<rearm_ref:
                running_low=close_today; armed=True
                events.append({"date":day.date().isoformat(),"event":"rearmed_new_lower_close","close":close_today})
            if armed:
                running_low=min(running_low,close_today)
                rebound=close_today>=running_low*1.04
                if rebound and bool(vol_gate.loc[day]):
                    pending_entry=True; state="EARLY_ENTRY_PENDING"
                    events.append({"date":day.date().isoformat(),"event":"entry_signal","close":close_today,"running_low":running_low})
        elif state=="EARLY_ACTIVE" and not pending_exit:
            if close_today<entry_fill*.99:
                pending_exit=True; state="EXIT_PENDING"; exit_signal_date=day; exit_signal_close=close_today
                events.append({"date":day.date().isoformat(),"event":"exit_signal","close":close_today,"threshold":entry_fill*.99})
    d=pd.DataFrame(rows); e=pd.DataFrame(events)
    # Determine next-session open target from any completed-close pending action.
    last=d.iloc[-1]
    current={k:float(last[k+"_weight"]) for k in ["SPY","QQQ","IEF","XLP"]}
    next_target=current.copy()
    pending_action="NONE"
    if pending_entry:
        next_target={k:.5*v for k,v in current.items()}; next_target["SPY"]+=.5
        pending_action="BUY_EARLY_ENTRY_50_PERCENT_SPY_PLUS_HALF_SAVED_HOLDINGS"
    elif pending_exit:
        next_target=saved.copy()
        pending_action="RESTORE_SAVED_PRE_ENTRY_ALLOCATION"
    final_state=('ENTRY_SIGNAL_PENDING_NEXT_OPEN' if pending_entry else ('REVERSAL_SIGNAL_PENDING_NEXT_OPEN' if pending_exit else state))
    final_running_low=None if not np.isfinite(running_low) else float(running_low)
    return d,e,pending_action,next_target,final_state,final_running_low,pending_entry,pending_exit

reports=[]
for model,overlay in [("A",False),("B",True)]:
    d,e,pending_action,next_target,final_state,final_running_low,pending_entry,pending_exit=build(overlay)
    d.to_csv(O/f"candidate_{model}_daily_state.csv",index=False,float_format="%.12g")
    e.to_csv(O/f"candidate_{model}_events.csv",index=False,float_format="%.12g")
    reports.append((model,d,e,pending_action,next_target,final_state,final_running_low,pending_entry,pending_exit))

month_end=month_all.index[-1]
prior_month=month_end-pd.DateOffset(months=10)
# month index lookup robustly by calendar-month offset
prior_ratio=ratio.loc[month_end-pd.offsets.MonthEnd(10)]
latest_ratio=ratio.loc[month_end]
ratio_chg=ratio_change.loc[month_end]
spy_rsi=float(rsi_spy.loc[month_end]); qqq_rsi=float(rsi_qqq.loc[month_end])
qlead=qqq_rsi>spy_rsi
next_session=calendar[-1]+pd.offsets.BDay(1)
# actual next XNYS session exists in the complete common calendar only if future data exists; report expected date.
# 2026-12-15 is next weekday session after 12/14.
summary={
 "report_date":"2026-12-15","data_through":latest_daily.date().isoformat(),
 "price_source":"Yahoo source rows in frozen upstream prices.parquet; one source per ETF, all five verified through same latest date",
 "source_snapshot_sha256":hashlib.sha256(PRICE.read_bytes()).hexdigest(),
 "common_daily_sessions_from_2007":len(calendar),
 "last_completed_month_end":month_end.date().isoformat(),
 "prior_comparison_month_end":prior_ratio if False else (month_end-pd.offsets.MonthEnd(10)).date().isoformat(),
 "spy_xlu_ratio":float(latest_ratio),"spy_xlu_ratio_10m_prior":float(prior_ratio),
 "spy_xlu_ratio_change_10m":float(ratio_chg),
 "candidate_a_risk_on":bool(ratio_chg>0),
 "rsi14_monthly_wilder_spy":spy_rsi,"rsi14_monthly_wilder_qqq":qqq_rsi,
 "qqq_rsi_leads_spy":bool(qlead),
 "vol20_latest":float(vol20.iloc[-1]),"vol20_3_sessions_prior":float(vol20.shift(3).iloc[-1]),
 "vol20_declining_3d_latest":bool(vol_gate.iloc[-1]),
 "spy_close_latest":float(rawclose.SPY.iloc[-1]),"spy_open_latest":float(rawopen.SPY.iloc[-1]),
 "next_session":"2026-12-15"
}
summary["candidates"]={}
for model,d,e,pending_action,next_target,final_state,final_running_low,pending_entry,pending_exit in reports:
 last=d.iloc[-1]
 state=str(final_state)
 current={k:float(last[k+"_weight"]) for k in ["SPY","QQQ","IEF","XLP"]}
 summary["candidates"][model]={
  "state_at_latest_close":state,"base_risk_on":bool(last.base_risk_on),
  "current_close_target":current,"pending_action":pending_action,
  "next_open_target":next_target,
  "running_low":final_running_low,
  "rebound_pct":None if final_running_low is None else float(rawclose.SPY.iloc[-1]/final_running_low-1),
  "pending_entry":bool(pending_entry),"pending_exit":bool(pending_exit),
  "entry_fill":None if pd.isna(last.entry_fill) else float(last.entry_fill),
  "recent_events":e.tail(10).to_dict(orient="records"),
  "event_counts":e.event.value_counts().to_dict() if len(e) else {}
 }
(O/"daily_allocation_summary.json").write_text(json.dumps(summary,indent=2,default=str))
(O/"source_manifest.json").write_text(json.dumps({
 "upstream_release":"Johnbrick123/sp500-data release tag data",
 "price_file_sha256":summary["source_snapshot_sha256"],
 "source_selection":"Yahoo only, explicitly verified sole source for SPY, XLU, QQQ, IEF, XLP in frozen price file",
 "ticker_source_summary":source_report.to_dict(orient="records"),
 "data_through":summary["data_through"],
 "rule_parameters":{"monthly_spy_xlu_ratio_lookback_months":10,"qqq_overlay_rsi_period_months":14,
 "early_entry_rebound_pct":4,"reversal_buffer_pct":1,"volatility_lookback_sessions":20,
 "volatility_gate_lag_sessions":3,"trading_cost_bps_per_side":5},
 "execution":"Completed-close signal; next eligible common XNYS session open",
 "account_holdings":"Not supplied; report must show UNKNOWN",
 "limitations":["No brokerage positions or fills available","This is a model-target report, not an order or personalized recommendation","Monthly Candidate A ratio initialization follows the audited implementation","No independent cashflow accounting or performance calculation is performed in this daily status run"]
},indent=2,default=str))
print(json.dumps(summary,indent=2,default=str))
