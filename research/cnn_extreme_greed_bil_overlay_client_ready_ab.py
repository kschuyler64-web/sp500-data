#!/usr/bin/env python3
"""CNN Extreme Greed 10% leading-position trim / Neutral re-entry overlay
on the current client-ready Candidate A and B, including their frozen 4%/1%
early-entry state machine. Preliminary mixed-source total-return proxy.
"""
import argparse, hashlib, json, os
import duckdb
import numpy as np
import pandas as pd
import exchange_calendars as xc

CORE=["SPY","XLU","QQQ","IEF","XLP"]
ALL=CORE+["BIL"]
START=pd.Timestamp("2011-01-03")
END=pd.Timestamp("2026-12-14")
COST_BPS=5.0
INITIAL=100000.0
TRIM=0.10
EXTREME_GREED=75.0
NEUTRAL_LOW=45.0
NEUTRAL_HIGH=55.0
CNN_COMMIT="2e6bcba4cb7f7fd7d57c1f47738c68c1b80b67f2"

EVENTS=[
("2011 correction","2011-04-29","2011-10-03"),
("2015 correction","2015-05-21","2015-08-25"),
("2018 Q4 decline","2018-09-20","2018-12-24"),
("COVID decline","2020-02-19","2020-03-23"),
("2022 bear market","2022-01-03","2022-10-12"),
("2023 correction","2023-07-31","2023-10-27"),
("2025 correction","2025-02-19","2025-04-08"),
("2026 correction 1","2026-01-27","2026-03-30"),
("2026 correction 2","2026-10-06","2026-11-20")]

def wilder_rsi(values,period=14):
    x=pd.Series(values,dtype=float); d=x.diff()
    gains=d.clip(lower=0); losses=(-d).clip(lower=0)
    out=pd.Series(np.nan,index=x.index,dtype=float)
    if len(x)<=period:return out
    ag=float(gains.iloc[1:period+1].mean()); al=float(losses.iloc[1:period+1].mean())
    def calc(g,l):
        if l==0:return 100.0 if g>0 else 50.0
        return 100.0-100.0/(1.0+g/l)
    out.iloc[period]=calc(ag,al)
    for i in range(period+1,len(x)):
        ag=((period-1)*ag+float(gains.iloc[i]))/period
        al=((period-1)*al+float(losses.iloc[i]))/period
        out.iloc[i]=calc(ag,al)
    return out

def load_inputs(parquet,cnn_csv,bil_csv,bil_dist_csv,start,end):
    con=duckdb.connect()
    p=str(parquet).replace("'","''")
    raw=con.execute(f"""
      SELECT CAST(date AS DATE) date, upper(ticker) ticker,
             CAST(open AS DOUBLE) open, CAST(close AS DOUBLE) close,
             CAST(adj_close AS DOUBLE) adj_close, CAST(source AS VARCHAR) source
      FROM read_parquet('{p}')
      WHERE upper(ticker) IN ('SPY','XLU','QQQ','IEF','XLP')
        AND lower(source)='yahoo' AND date <= DATE '{end}'
      ORDER BY date,ticker
    """).df()
    raw["date"]=pd.to_datetime(raw.date)
    if raw.duplicated(["date","ticker"]).any():raise ValueError("Duplicate core date/ticker rows")
    if set(raw.ticker.unique())!=set(CORE):raise ValueError("Core ETF ticker set mismatch")
    if raw[["open","close","adj_close"]].isna().any().any() or (raw[["open","close","adj_close"]]<=0).any().any():
        raise ValueError("Invalid core OHLC/adjusted close")
    wide={c:raw.pivot(index="date",columns="ticker",values=c).sort_index() for c in ["open","close","adj_close"]}
    common=wide["close"].dropna(subset=CORE).index
    common=common[(common>=pd.Timestamp(start))&(common<=pd.Timestamp(end))]
    expected=pd.DatetimeIndex(xc.get_calendar("XNYS").sessions_in_range(start,end)).tz_localize(None)
    if not common.equals(expected):raise ValueError(f"Core calendar mismatch: {len(common)} vs {len(expected)}")
    adj_open=wide["open"]*wide["adj_close"]/wide["close"]
    core_close=wide["adj_close"].loc[common,CORE].astype(float)
    core_open=adj_open.loc[common,CORE].astype(float)
    rawclose=wide["close"].loc[common,CORE].astype(float)
    rawopen=wide["open"].loc[common,CORE].astype(float)
    close_all=wide["adj_close"][CORE].dropna(how="all").astype(float)

    bil=pd.read_csv(bil_csv)
    if "date" not in bil.columns:raise ValueError("BIL CSV requires date column")
    bil["date"]=pd.to_datetime(bil.date)
    bil=bil.loc[(bil.date>=pd.Timestamp(start))&(bil.date<=pd.Timestamp(end))].copy()
    if bil.date.duplicated().any():raise ValueError("Duplicate BIL dates")
    bil=bil.set_index("date").sort_index()
    bil_open=pd.to_numeric(bil.open,errors="coerce").reindex(common)
    bil_close=pd.to_numeric(bil.close,errors="coerce").reindex(common)
    if bil_open.isna().any() or bil_close.isna().any() or (bil_open<=0).any() or (bil_close<=0).any():
        raise ValueError("Missing or invalid BIL OHLC; no forward fill permitted")
    if not bil.index.equals(common):raise ValueError("BIL XNYS calendar mismatch")

    dist=pd.read_csv(bil_dist_csv)
    dist["date"]=pd.to_datetime(dist.date)
    dist["ssga_distribution_split_adjusted"]=pd.to_numeric(dist["ssga_distribution_split_adjusted"],errors="coerce").fillna(0.0)
    bil_dist=dist.groupby("date")["ssga_distribution_split_adjusted"].sum().reindex(common).fillna(0.0)

    cnn=pd.read_csv(cnn_csv)
    required={"Date","Fear Greed","Rating"}
    if not required.issubset(cnn.columns):raise ValueError(f"CNN schema mismatch: {cnn.columns.tolist()}")
    cnn["Date"]=pd.to_datetime(cnn["Date"],errors="coerce")
    cnn["Fear Greed"]=pd.to_numeric(cnn["Fear Greed"],errors="coerce")
    cnn=cnn.dropna(subset=["Date","Fear Greed"]).sort_values("Date")
    cnn=cnn.loc[(cnn.Date>=pd.Timestamp(start))&(cnn.Date<=pd.Timestamp(end))]
    if cnn.Date.duplicated().any():raise ValueError("Duplicate CNN dates")
    cnn=cnn.set_index("Date")
    if cnn.empty or cnn.index.min()>pd.Timestamp(start):raise ValueError("CNN series does not cover start")
    if cnn["Fear Greed"].min()<0 or cnn["Fear Greed"].max()>100:raise ValueError("CNN score outside 0..100")
    cnn_score=cnn["Fear Greed"].reindex(common).ffill()
    cnn_rating=cnn["Rating"].reindex(common).ffill()
    if cnn_score.isna().any():raise ValueError("CNN score unavailable; no initial forward fill permitted")

    return raw,common,core_open,core_close,rawopen,rawclose,close_all,bil_open,bil_close,bil_dist,cnn,cnn_score,cnn_rating

def monthly_signals(close_all):
    latest=close_all.index.max()
    monthly=close_all[CORE].resample("ME").last().dropna()
    monthly=monthly.loc[monthly.index.to_period("M")<latest.to_period("M")]
    # Use the established 10-month relative-strength ratio, with full pre-test warmup.
    ratio=monthly.SPY/monthly.XLU
    change=ratio/ratio.shift(10)-1
    base=change.gt(0).where(change.notna())
    rsi_spy=wilder_rsi(monthly.SPY,14)
    rsi_qqq=wilder_rsi(monthly.QQQ,14)
    lead=rsi_qqq.gt(rsi_spy).fillna(False)
    base_map={d.to_period("M"):bool(v) for d,v in base.dropna().items()}
    qqq_map={d.to_period("M"):bool(v) for d,v in lead.items()}
    return base_map,qqq_map,monthly,change,rsi_spy,rsi_qqq

def build_base_weights(dates,rawopen,rawclose,base_map,qqq_map,model):
    vol20=rawclose.SPY.pct_change().rolling(20).std(ddof=1)*np.sqrt(252)
    vol_gate=(vol20<vol20.shift(3)).fillna(False)
    current={"SPY":1.0,"XLU":0.0,"QQQ":0.0,"IEF":0.0,"XLP":0.0}
    state="MONTHLY_RISK_ON"; base_risk_on=True
    saved=None; entry_fill=None; armed=True; running_low=np.inf; rearm_ref=None
    pending_entry=False; pending_exit=False; exit_signal_close=None
    rows=[];events=[]
    for i,day in enumerate(dates):
        prev=dates[i-1] if i else None
        desired=None
        if i and day.to_period("M")!=prev.to_period("M"):
            period=prev.to_period("M")
            if period in base_map:
                base_risk_on=base_map[period]
                if base_risk_on:
                    qlead=qqq_map.get(period,False)
                    desired=({"SPY":0.0,"XLU":0.0,"QQQ":1.0,"IEF":0.0,"XLP":0.0}
                             if model=="B" and qlead else
                             {"SPY":1.0,"XLU":0.0,"QQQ":0.0,"IEF":0.0,"XLP":0.0})
                    state="MONTHLY_RISK_ON"; saved=None; entry_fill=None
                    armed=True; running_low=np.inf; rearm_ref=None
                    pending_entry=False; pending_exit=False; exit_signal_close=None
                elif state not in ("EARLY_ACTIVE","EARLY_ENTRY_PENDING","EXIT_PENDING"):
                    desired={"SPY":0.0,"XLU":0.0,"QQQ":0.0,"IEF":0.75,"XLP":0.25}
                    state="DEFENSIVE"
        if pending_entry and state=="EARLY_ENTRY_PENDING":
            saved=current.copy()
            desired={k:0.5*saved.get(k,0.0) for k in CORE}
            desired["SPY"]=desired.get("SPY",0.0)+0.5
            entry_fill=float(rawopen.loc[day,"SPY"])
            state="EARLY_ACTIVE"; pending_entry=False
            events.append({"date":day.date().isoformat(),"event":"EARLY_ENTRY","model":model,
                           "entry_fill":entry_fill,"saved_weights":json.dumps(saved,sort_keys=True)})
        if pending_exit and state=="EXIT_PENDING":
            desired=saved.copy()
            state="DEFENSIVE"; armed=False; rearm_ref=exit_signal_close
            running_low=np.inf; saved=None; entry_fill=None
            pending_exit=False; exit_signal_close=None
            events.append({"date":day.date().isoformat(),"event":"BUFFERED_REVERSAL","model":model,
                           "exit_signal_close":rearm_ref})
        if desired is not None:current=desired.copy()
        row={"date":day,"state":state,"base_risk_on":base_risk_on,
             "vol20":float(vol20.loc[day]) if pd.notna(vol20.loc[day]) else np.nan,
             "vol20_declining_3d":bool(vol_gate.loc[day]),
             "entry_fill":entry_fill if entry_fill is not None else np.nan,
             "running_low":running_low if np.isfinite(running_low) else np.nan}
        row.update({f"{k}_weight":current.get(k,0.0) for k in CORE})
        rows.append(row)
        if i==len(dates)-1:continue
        close_spy=float(rawclose.loc[day,"SPY"])
        if not base_risk_on and state=="DEFENSIVE" and not pending_entry and not pending_exit:
            if not armed and close_spy<rearm_ref:
                running_low=close_spy; armed=True
            if armed:
                running_low=min(running_low,close_spy)
                rebound=close_spy>=running_low*1.04
                if rebound and bool(vol_gate.loc[day]):
                    pending_entry=True; state="EARLY_ENTRY_PENDING"
        elif state=="EARLY_ACTIVE" and not pending_exit:
            if close_spy<entry_fill*0.99:
                pending_exit=True; state="EXIT_PENDING"; exit_signal_close=close_spy
    base=pd.DataFrame(rows).set_index("date")
    return base,pd.DataFrame(events)

def metrics(r,e,turnover,changes,exits,reentries,bil_days,model,overlay):
    rr=r.iloc[1:]; years=(e.index[-1]-e.index[0]).days/365.25
    sd=rr.std(ddof=1); dd=e/e.cummax()-1
    ov=r.loc[r.index>=pd.Timestamp("2021-02-01")]
    og=(1+ov).cumprod(); oy=(ov.index[-1]-pd.Timestamp("2021-02-01")).days/365.25
    osd=ov.std(ddof=1); odd=(og/og.cummax()-1).min()
    return {
      "model":model,"overlay":overlay,"start":str(e.index[0].date()),"end":str(e.index[-1].date()),
      "sessions":len(e),"ending_value":float(e.iloc[-1]),
      "CAGR":float((e.iloc[-1]/INITIAL)**(1/years)-1),"max_drawdown":float(dd.min()),
      "annualized_volatility":float(sd*np.sqrt(252)),"Sharpe_rf0":float(rr.mean()/sd*np.sqrt(252)),
      "CNN_overlap_start":"2021-02-01","CNN_overlap_sessions":len(ov),
      "CNN_overlap_ending_multiple":float(og.iloc[-1]),
      "CNN_overlap_CAGR":float(og.iloc[-1]**(1/oy)-1),
      "CNN_overlap_max_drawdown":float(odd),
      "CNN_overlap_annualized_volatility":float(osd*np.sqrt(252)),
      "CNN_overlap_Sharpe_rf0":float(ov.mean()/osd*np.sqrt(252)),
      "one_way_turnover":float(turnover),"allocation_changes":int(changes),
      "extreme_greed_exits":int(exits),"neutral_reentries":int(reentries),
      "BIL_sessions":int(bil_days),"BIL_session_share":float(bil_days/max(1,len(rr)))
    }

def simulate(model,overlay,base,core_open,core_close,bil_open,bil_close,bil_dist,cnn_score):
    dates=base.index
    eff={k:float(base.iloc[0][f"{k}_weight"]) for k in CORE}
    eff["BIL"]=0.0
    active=False; wealth=INITIAL
    equity=[wealth]; rets=[0.0]; ret_dates=[dates[0]]
    daily=[{"date":dates[0],"model":model,"overlay":overlay,"equity":wealth,
            "daily_return":0.0,"CNN_score":float(cnn_score.loc[dates[0]]),
            "BIL_active":False,**{f"{k}_weight":eff[k] for k in ALL}}]
    events=[]; turnover_total=0.0; changes=0; exits=0; reentries=0; bil_days=0
    for i in range(1,len(dates)):
        prev,day=dates[i-1],dates[i]
        base_prev={k:float(base.loc[prev,f"{k}_weight"]) for k in CORE}
        base_target={k:float(base.loc[day,f"{k}_weight"]) for k in CORE}
        score=float(cnn_score.loc[prev]) if pd.notna(cnn_score.loc[prev]) else np.nan
        leader=("SPY" if base_prev["SPY"]>0.999999 else
                "QQQ" if base_prev["QQQ"]>0.999999 else None)
        event=None
        new_active=active
        if overlay and np.isfinite(score):
            if (not active) and score>=EXTREME_GREED and leader is not None:
                new_active=True; event="EXTREME_GREED_TRIM"; exits+=1
            elif active and NEUTRAL_LOW<=score<=NEUTRAL_HIGH:
                new_active=False; event="NEUTRAL_REENTRY"; reentries+=1
        desired={k:(base_target[k]*(1-TRIM) if overlay and new_active else base_target[k]) for k in CORE}
        desired["BIL"]=TRIM if overlay and new_active else 0.0
        previous_desired={k:(base_prev[k]*(1-TRIM) if overlay and active else base_prev[k]) for k in CORE}
        previous_desired["BIL"]=TRIM if overlay and active else 0.0

        gap_factors={}
        for k in ALL:
            if k=="BIL":
                gap_factors[k]=(bil_open.loc[day]+bil_dist.loc[day])/bil_close.loc[prev]
            else:
                gap_factors[k]=core_open.loc[day,k]/core_close.loc[prev,k]
        gap_factor=sum(eff[k]*gap_factors[k] for k in ALL)
        pre_open={k:eff[k]*gap_factors[k]/gap_factor for k in ALL}
        # Rebalance only when the model target or overlay state changes. Otherwise
        # allow holdings to drift naturally; do not create artificial daily turnover.
        changed=any(abs(desired[k]-previous_desired[k])>1e-10 for k in ALL)
        target=desired if changed else pre_open
        turnover=sum(abs(target[k]-pre_open[k]) for k in ALL) if changed else 0.0
        cost=turnover*COST_BPS/10000.0
        intra_factors={}
        for k in ALL:
            if k=="BIL":intra_factors[k]=bil_close.loc[day]/bil_open.loc[day]
            else:intra_factors[k]=core_close.loc[day,k]/core_open.loc[day,k]
        intraday_factor=sum(target[k]*intra_factors[k] for k in ALL)
        dayret=gap_factor*(1-cost)*intraday_factor-1
        wealth*=1+dayret
        equity.append(wealth);rets.append(dayret);ret_dates.append(day)
        if turnover>1e-12:changes+=1
        turnover_total+=turnover
        if new_active:bil_days+=1
        # Actual close weights after overnight gap, any open rebalance, and intraday return.
        eff={k:target[k]*intra_factors[k]/intraday_factor for k in ALL}
        if event:
            events.append({"model":model,"event":event,"signal_date":str(prev.date()),
              "execution_date":str(day.date()),"CNN_score_at_signal":score,
              "leader_at_signal":leader,"BIL_weight_after_execution":target["BIL"],
              "base_target_after_execution":json.dumps(base_target,sort_keys=True)})
        daily.append({"date":day,"model":model,"overlay":overlay,"equity":wealth,
          "daily_return":dayret,"CNN_score":score,"BIL_active":bool(new_active),
          **{f"{k}_weight":eff[k] for k in ALL}})
        eff=target;active=new_active
    idx=pd.DatetimeIndex(ret_dates);r=pd.Series(rets,index=idx);e=pd.Series(equity,index=idx)
    return metrics(r,e,turnover_total,changes,exits,reentries,bil_days,model,overlay),pd.DataFrame(daily),pd.DataFrame(events),r,e

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--parquet",required=True);ap.add_argument("--cnn-csv",required=True)
    ap.add_argument("--bil-csv",required=True);ap.add_argument("--bil-distributions",required=True)
    ap.add_argument("--out",default="cnn_current_ab_bil_overlay")
    a=ap.parse_args();os.makedirs(a.out,exist_ok=True)
    raw,dates,core_open,core_close,rawopen,rawclose,close_all,bil_open,bil_close,bil_dist,cnn,cnn_score,cnn_rating=load_inputs(
        a.parquet,a.cnn_csv,a.bil_csv,a.bil_distributions,str(START.date()),str(END.date()))
    base_map,qqq_map,monthly,ratio_change,rs_spy,rs_qqq=monthly_signals(close_all)
    summaries=[];dailies=[];events=[];bases=[]
    for model in ["A","B"]:
        base,base_events=build_base_weights(dates,rawopen,rawclose,base_map,qqq_map,model)
        bases.append(base.reset_index().assign(model=model))
        summaries_base,daily_base,event_base,r_base,e_base=simulate(model,False,base,core_open,core_close,bil_open,bil_close,bil_dist,cnn_score)
        summaries_overlay,daily_overlay,event_overlay,r_overlay,e_overlay=simulate(model,True,base,core_open,core_close,bil_open,bil_close,bil_dist,cnn_score)
        summaries.extend([summaries_base,summaries_overlay])
        dailies.extend([daily_base,daily_overlay])
        if not event_overlay.empty:events.append(event_overlay)
    summary=pd.DataFrame(summaries)
    paired=[]
    for model in ["A","B"]:
        b=summary[(summary.model==model)&(~summary.overlay)].iloc[0]
        o=summary[(summary.model==model)&(summary.overlay)].iloc[0]
        paired.append({"model":model,"base_ending_value":b.ending_value,"overlay_ending_value":o.ending_value,
          "ending_value_change":o.ending_value-b.ending_value,"ending_value_change_pct":o.ending_value/b.ending_value-1,
          "base_CAGR":b.CAGR,"overlay_CAGR":o.CAGR,"CAGR_change_pp":100*(o.CAGR-b.CAGR),
          "base_max_drawdown":b.max_drawdown,"overlay_max_drawdown":o.max_drawdown,
          "max_drawdown_change_pp":100*(o.max_drawdown-b.max_drawdown),
          "base_Sharpe":b.Sharpe_rf0,"overlay_Sharpe":o.Sharpe_rf0,
          "CNN_overlap_base_CAGR":b.CNN_overlap_CAGR,"CNN_overlap_overlay_CAGR":o.CNN_overlap_CAGR,
          "CNN_overlap_CAGR_change_pp":100*(o.CNN_overlap_CAGR-b.CNN_overlap_CAGR),
          "CNN_overlap_base_maxDD":b.CNN_overlap_max_drawdown,"CNN_overlap_overlay_maxDD":o.CNN_overlap_max_drawdown,
          "CNN_overlap_maxDD_change_pp":100*(o.CNN_overlap_max_drawdown-b.CNN_overlap_max_drawdown),
          "extreme_greed_exits":o.extreme_greed_exits,"neutral_reentries":o.neutral_reentries,
          "BIL_sessions":o.BIL_sessions})
    summary.to_csv(os.path.join(a.out,"summary.csv"),index=False)
    pd.DataFrame(paired).to_csv(os.path.join(a.out,"paired_comparison.csv"),index=False)
    pd.concat(dailies,ignore_index=True).to_csv(os.path.join(a.out,"daily_equity_and_weights.csv"),index=False)
    pd.concat(bases,ignore_index=True).to_csv(os.path.join(a.out,"base_candidate_A_B_states.csv"),index=False)
    pd.concat(events,ignore_index=True).to_csv(os.path.join(a.out,"overlay_events.csv"),index=False)
    pd.DataFrame({"date":dates,"CNN_score":cnn_score.values,"CNN_rating":cnn_rating.values}).to_csv(os.path.join(a.out,"cnn_aligned_daily.csv"),index=False)
    pd.DataFrame({"month":monthly.index.astype(str),"SPY_XLU_ratio":(monthly.SPY/monthly.XLU).values,
      "ratio_10m_change":ratio_change.values,"SPY_RSI14":rs_spy.values,"QQQ_RSI14":rs_qqq.values,
      "QQQ_leads_SPY":rs_qqq.gt(rs_spy).fillna(False).values}).to_csv(os.path.join(a.out,"monthly_signal_inputs.csv"),index=False)
    ledger_sha=hashlib.sha256(open(a.bil_distributions,"rb").read()).hexdigest()
    meta={"hypothesis":"When CNN Fear & Greed >=75, move 10% of a fully invested risk-on leading position (SPY in A; SPY or QQQ in B) to BIL at next XNYS open. Hold that single BIL sleeve until CNN score is 45..55 inclusive; restore the 10% to the model's then-current base allocation. Do not trigger while base model is defensive or in the 50% early-entry sleeve.",
      "models":"Current client-ready Candidate A/B including frozen 4%/1% early-entry state machine. A=SPY/XLU 10-month monthly relative strength. B adds QQQ 14-month monthly Wilder RSI leadership in risk-on.",
      "early_entry":"4% rebound from running low; 50% SPY plus 50% saved pre-entry target allocation; 20-session realized volatility lower than 3 sessions earlier; stop if raw SPY close falls below 99% of actual raw entry-session open; restore saved allocation next open; rearm only after fresh lower close.",
      "overlay":"Trim 10% of the current single risk-on leader only; one sleeve; remain in BIL until Neutral 45..55; on reentry, return to the model's then-current base allocation. The 90% remainder continues to follow base model targets while sleeve is active.",
      "cnn_source_commit":CNN_COMMIT,"cnn_first_date":str(cnn.index.min().date()),"cnn_last_date":str(cnn.index.max().date()),
      "cnn_pre2021_note":"2011-01-03 to 2021-01-29 frozen third-party archive; 2021-02-01 onward refreshed from CNN endpoint. This run uses the supplied history as available; direct CNN provenance applies only from 2021-02-01.",
      "cnn_exit_trigger":"score >=75, signal at prior close, execute next XNYS open",
      "cnn_reentry_trigger":"score 45 through 55 inclusive, signal at prior close, execute next XNYS open",
      "execution":"Core ETFs use adjusted-open/adjusted-close total-return proxy. BIL uses Yahoo split-adjusted dividend-excluded OHLC plus SSGA reconciled distributions credited to prior-close BIL holders in the overnight gap. Signal close, execute next session open.",
      "transaction_cost":"5 bps per traded side; turnover is sum of absolute weight changes (buys plus sells).",
      "data_period":{"start":str(dates[0].date()),"end":str(dates[-1].date()),"sessions":len(dates)},
      "inputs":{"price_sha256":hashlib.sha256(open(a.parquet,"rb").read()).hexdigest(),
        "cnn_sha256":hashlib.sha256(open(a.cnn_csv,"rb").read()).hexdigest(),
        "bil_ohlc_sha256":hashlib.sha256(open(a.bil_csv,"rb").read()).hexdigest(),
        "bil_distribution_sha256":ledger_sha},
      "known_limitations":["This is a matched preliminary mixed-source return proxy, not a fully reconciled explicit-cashflow audit of every asset.",
        "Pre-2021 CNN Fear & Greed values are third-party archive values; 2021-02-01 onward is the CNN-era history.",
        "The overlay is triggered only when the base model is fully invested in one risk-on leader; it is not triggered during the defensive allocation or 50% early-entry sleeve.",
        "If the base model changes allocation while BIL sleeve is active, the remaining 90% follows the new base target; the 10% BIL sleeve remains until Neutral.",
        "No candidate model rule is changed; no threshold sweep performed."] }
    with open(os.path.join(a.out,"methodology.json"),"w") as f:json.dump(meta,f,indent=2)
    print(summary.to_string(index=False))
    print(pd.DataFrame(paired).to_string(index=False))
if __name__=="__main__":main()
