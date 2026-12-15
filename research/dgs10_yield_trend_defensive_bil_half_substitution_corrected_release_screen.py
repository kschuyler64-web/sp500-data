#!/usr/bin/env python3
"""10-year yield trend defensive sleeve challenger for client-ready Candidates A/B.
When the 10-year Treasury yield is higher than 13 XNYS weeks earlier, use BIL
instead of IEF for the 75% defensive sleeve; keep 25% XLP. All other A/B
monthly and 4%/1% early-entry rules remain frozen.
"""
import argparse, hashlib, json, os
import duckdb
import numpy as np
import pandas as pd
import exchange_calendars as xc
from pandas.tseries.holiday import USFederalHolidayCalendar

CORE=["SPY","XLU","QQQ","IEF","XLP"]
ALL=CORE+["BIL"]
START="2007-06-01"
END="2026-12-14"
COST_BPS=5.0
INITIAL=100000.0

EVENTS=[
("2007-08 credit stress","2007-10-09","2009-03-09"),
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

def load_inputs(parquet,dgs_csv,bil_csv,bil_dist_csv,start,end):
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

    dgs=pd.read_csv(dgs_csv)
    date_col=next((c for c in dgs.columns if c.lower() in ("observation_date","date")),None)
    val_col=next((c for c in dgs.columns if c.upper()=="DGS10"),None)
    if date_col is None or val_col is None:raise ValueError(f"Unexpected DGS10 columns: {dgs.columns.tolist()}")
    dgs["obs_date"]=pd.to_datetime(dgs[date_col],errors="coerce").astype("datetime64[ns]")
    dgs["yield10"]=pd.to_numeric(dgs[val_col],errors="coerce")
    dgs=dgs.dropna(subset=["obs_date","yield10"]).sort_values("obs_date")
    if dgs.obs_date.duplicated().any():raise ValueError("Duplicate DGS10 observations")
    # H.15 is published on the next Federal business day at 4:15 p.m. ET,
    # after the 4:00 p.m. ET equity-market close. The observation is first usable
    # at the close of the next XNYS session after that H.15 release.
    fed_special_closures=pd.to_datetime(["2018-12-05","2025-01-09"])
    standard_fed_holidays=USFederalHolidayCalendar().holidays(start="2006-12-15",end=end)
    all_fed_holidays=standard_fed_holidays.union(pd.DatetimeIndex(fed_special_closures))
    fed_business_day=pd.offsets.CustomBusinessDay(holidays=all_fed_holidays)
    dgs["release_date"]=(dgs.obs_date+fed_business_day).astype("datetime64[ns]")
    all_xnys=pd.DatetimeIndex(xc.get_calendar("XNYS").sessions_in_range("2006-12-15",end)).tz_localize(None)
    release_idx=all_xnys.searchsorted(pd.DatetimeIndex(dgs.release_date),side="right")
    dgs["available_date"]=[all_xnys[i] if i<len(all_xnys) else pd.NaT for i in release_idx]
    warm_dates=pd.DatetimeIndex(xc.get_calendar("XNYS").sessions_in_range("2007-01-03",end)).tz_localize(None)
    daily_dgs=pd.merge_asof(pd.DataFrame({"date":warm_dates}).sort_values("date"),
        dgs[["available_date","release_date","obs_date","yield10"]].dropna(subset=["available_date"]).sort_values("available_date"),
        left_on="date",right_on="available_date",direction="backward")
    if daily_dgs.yield10.isna().any():raise ValueError("DGS10 history does not cover warmup/test period")
    daily_dgs=daily_dgs.set_index("date")
    # 13-week trend: current as-of yield minus its value 65 XNYS sessions earlier.
    daily_dgs["change_13w_pp"]=daily_dgs.yield10-daily_dgs.yield10.shift(65)
    daily_dgs["yield_rising_13w"]=daily_dgs.change_13w_pp>0
    daily_dgs=daily_dgs.loc[common]
    return raw,common,core_open,core_close,rawopen,rawclose,close_all,bil_open,bil_close,bil_dist,daily_dgs,dgs

def monthly_signals(close_all):
    latest=close_all.index.max()
    monthly=close_all[CORE].resample("ME").last().dropna()
    monthly=monthly.loc[monthly.index.to_period("M")<latest.to_period("M")]
    ratio=monthly.SPY/monthly.XLU
    change=ratio/ratio.shift(10)-1
    base=change.gt(0).where(change.notna())
    rsi_spy=wilder_rsi(monthly.SPY,14)
    rsi_qqq=wilder_rsi(monthly.QQQ,14)
    lead=rsi_qqq.gt(rsi_spy).fillna(False)
    base_map={d.to_period("M"):bool(v) for d,v in base.dropna().items()}
    qqq_map={d.to_period("M"):bool(v) for d,v in lead.items()}
    return base_map,qqq_map,monthly,change,rsi_spy,rsi_qqq

def build_yield_map(dates,base_map,daily_dgs):
    ymap={}
    for period in base_map:
        month_dates=dates[dates.to_period("M")==period]
        if len(month_dates):
            d=month_dates[-1]
            val=daily_dgs.loc[d,"yield_rising_13w"]
            ymap[period]=bool(val) if pd.notna(val) else False
    return ymap

def build_base_weights(dates,rawopen,rawclose,daily_dgs,base_map,qqq_map,yield_map,model,challenger):
    vol20=rawclose.SPY.pct_change().rolling(20).std(ddof=1)*np.sqrt(252)
    vol_gate=(vol20<vol20.shift(3)).fillna(False)
    current={"SPY":1.0,"XLU":0.0,"QQQ":0.0,"IEF":0.0,"XLP":0.0,"BIL":0.0}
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
                    desired=({"SPY":0.0,"XLU":0.0,"QQQ":1.0,"IEF":0.0,"XLP":0.0,"BIL":0.0}
                             if model=="B" and qlead else
                             {"SPY":1.0,"XLU":0.0,"QQQ":0.0,"IEF":0.0,"XLP":0.0,"BIL":0.0})
                    state="MONTHLY_RISK_ON"; saved=None; entry_fill=None
                    armed=True; running_low=np.inf; rearm_ref=None
                    pending_entry=False; pending_exit=False; exit_signal_close=None
                elif state not in ("EARLY_ACTIVE","EARLY_ENTRY_PENDING","EXIT_PENDING"):
                    use_bil=bool(yield_map.get(period,False)) if challenger else False
                    desired={"SPY":0.0,"XLU":0.0,"QQQ":0.0,
                             "IEF":0.375 if use_bil else 0.75,
                             "XLP":0.25,"BIL":0.375 if use_bil else 0.0}
                    state="DEFENSIVE"
        if pending_entry and state=="EARLY_ENTRY_PENDING":
            saved=current.copy()
            desired={k:0.5*saved.get(k,0.0) for k in ALL}
            desired["SPY"]=desired.get("SPY",0.0)+0.5
            entry_fill=float(rawopen.loc[day,"SPY"])
            state="EARLY_ACTIVE"; pending_entry=False
            events.append({"date":day.date().isoformat(),"event":"EARLY_ENTRY","model":model,
                           "challenger":challenger,"entry_fill":entry_fill,"saved_weights":json.dumps(saved,sort_keys=True)})
        if pending_exit and state=="EXIT_PENDING":
            desired=saved.copy()
            state="DEFENSIVE"; armed=False; rearm_ref=exit_signal_close
            running_low=np.inf; saved=None; entry_fill=None
            pending_exit=False; exit_signal_close=None
            events.append({"date":day.date().isoformat(),"event":"BUFFERED_REVERSAL","model":model,
                           "challenger":challenger,"exit_signal_close":rearm_ref})
        if desired is not None:current=desired.copy()
        row={"date":day,"state":state,"base_risk_on":base_risk_on,
             "vol20":float(vol20.loc[day]) if pd.notna(vol20.loc[day]) else np.nan,
             "vol20_declining_3d":bool(vol_gate.loc[day]),
             "entry_fill":entry_fill if entry_fill is not None else np.nan,
             "running_low":running_low if np.isfinite(running_low) else np.nan,
             "yield10_asof":float(daily_dgs.loc[day,"yield10"]),
             "yield10_change_13w_pp":float(daily_dgs.loc[day,"change_13w_pp"]) if pd.notna(daily_dgs.loc[day,"change_13w_pp"]) else np.nan,
             "yield_rising_13w":bool(daily_dgs.loc[day,"yield_rising_13w"]) if pd.notna(daily_dgs.loc[day,"yield_rising_13w"]) else False}
        row.update({f"{k}_weight":current.get(k,0.0) for k in ALL})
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
    return pd.DataFrame(rows).set_index("date"),pd.DataFrame(events)

def simulate(model,challenger,base,core_open,core_close,bil_open,bil_close,bil_dist):
    dates=base.index
    eff={k:float(base.iloc[0][f"{k}_weight"]) for k in ALL}
    wealth=INITIAL; equity=[wealth]; rets=[0.0]; turnover_total=0.0; changes=0
    daily=[{"date":dates[0],"model":model,"challenger":challenger,"equity":wealth,
            "daily_return":0.0,**{f"{k}_weight":eff[k] for k in ALL}}]
    for i in range(1,len(dates)):
        prev,day=dates[i-1],dates[i]
        desired={k:float(base.loc[day,f"{k}_weight"]) for k in ALL}
        previous_desired={k:float(base.loc[prev,f"{k}_weight"]) for k in ALL}
        changed=any(abs(desired[k]-previous_desired[k])>1e-10 for k in ALL)
        gap_factors={}
        for k in ALL:
            if k=="BIL":gap_factors[k]=(bil_open.loc[day]+bil_dist.loc[day])/bil_close.loc[prev]
            else:gap_factors[k]=core_open.loc[day,k]/core_close.loc[prev,k]
        gap_factor=sum(eff[k]*gap_factors[k] for k in ALL)
        pre_open={k:eff[k]*gap_factors[k]/gap_factor for k in ALL}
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
        equity.append(wealth);rets.append(dayret)
        if turnover>1e-12:changes+=1
        turnover_total+=turnover
        eff={k:target[k]*intra_factors[k]/intraday_factor for k in ALL}
        daily.append({"date":day,"model":model,"challenger":challenger,"equity":wealth,
          "daily_return":dayret,**{f"{k}_weight":eff[k] for k in ALL}})
    idx=pd.DatetimeIndex(dates);r=pd.Series(rets,index=idx);e=pd.Series(equity,index=idx)
    return r,e,pd.DataFrame(daily),turnover_total,changes

def metric_row(model,challenger,r,e,turnover,changes,base):
    rr=r.iloc[1:];years=(e.index[-1]-e.index[0]).days/365.25
    sd=rr.std(ddof=1);dd=e/e.cummax()-1
    ov=r.loc[r.index>=pd.Timestamp("2021-02-01")]
    og=(1+ov).cumprod();oy=(ov.index[-1]-pd.Timestamp("2021-02-01")).days/365.25
    osd=ov.std(ddof=1);odd=(og/og.cummax()-1).min()
    return {"model":model,"yield_defensive_challenger":challenger,
      "start":str(e.index[0].date()),"end":str(e.index[-1].date()),"sessions":len(e),
      "ending_value":float(e.iloc[-1]),"CAGR":float((e.iloc[-1]/INITIAL)**(1/years)-1),
      "max_drawdown":float(dd.min()),"annualized_volatility":float(sd*np.sqrt(252)),
      "Sharpe_rf0":float(rr.mean()/sd*np.sqrt(252)),
      "CNN_overlap_start":"2021-02-01","CNN_overlap_sessions":len(ov),
      "CNN_overlap_ending_multiple":float(og.iloc[-1]),"CNN_overlap_CAGR":float(og.iloc[-1]**(1/oy)-1),
      "CNN_overlap_max_drawdown":float(odd),"CNN_overlap_annualized_volatility":float(osd*np.sqrt(252)),
      "CNN_overlap_Sharpe_rf0":float(ov.mean()/osd*np.sqrt(252)),
      "one_way_turnover":float(turnover),"allocation_changes":int(changes),
      "average_BIL_weight":float(base.BIL_weight.mean()),"average_IEF_weight":float(base.IEF_weight.mean()),
      "average_XLP_weight":float(base.XLP_weight.mean()),
      "BIL_defensive_sessions":int((base.BIL_weight>0).sum())}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--parquet",required=True);ap.add_argument("--dgs10",required=True)
    ap.add_argument("--bil-csv",required=True);ap.add_argument("--bil-distributions",required=True)
    ap.add_argument("--out",default="yield_trend_defensive_bil_half_substitution_screen")
    a=ap.parse_args();os.makedirs(a.out,exist_ok=True)
    raw,dates,core_open,core_close,rawopen,rawclose,close_all,bil_open,bil_close,bil_dist,daily_dgs,dgs=load_inputs(
      a.parquet,a.dgs10,a.bil_csv,a.bil_distributions,START,END)
    base_map,qqq_map,monthly,ratio_change,rs_spy,rs_qqq=monthly_signals(close_all)
    yield_map=build_yield_map(dates,base_map,daily_dgs)
    summaries=[];dailies=[];states=[];events=[];corrections=[]
    for model in ["A","B"]:
        for challenger in [False,True]:
            base,ev=build_base_weights(dates,rawopen,rawclose,daily_dgs,base_map,qqq_map,yield_map,model,challenger)
            r,e,d,turn,changes=simulate(model,challenger,base,core_open,core_close,bil_open,bil_close,bil_dist)
            summaries.append(metric_row(model,challenger,r,e,turn,changes,base))
            dailies.append(d);states.append(base.reset_index().assign(model=model,yield_defensive_challenger=challenger))
            if not ev.empty:events.append(ev)
            for name,p,t in EVENTS:
                p=pd.Timestamp(p);t=pd.Timestamp(t)
                if p in e.index and t in e.index:
                    z=e.loc[p:t]
                    corrections.append({"model":model,"yield_defensive_challenger":challenger,"event":name,
                      "peak_to_trough_return":float(e.loc[t]/e.loc[p]-1),
                      "worst_drawdown_in_window":float((z/z.cummax()-1).min())})
    summary=pd.DataFrame(summaries)
    summary.to_csv(os.path.join(a.out,"summary.csv"),index=False)
    pd.concat(dailies,ignore_index=True).to_csv(os.path.join(a.out,"daily_equity_and_weights.csv"),index=False)
    pd.concat(states,ignore_index=True).to_csv(os.path.join(a.out,"base_states_and_yield_signals.csv"),index=False)
    pd.concat(events,ignore_index=True).to_csv(os.path.join(a.out,"base_state_events.csv"),index=False)
    pd.DataFrame(corrections).to_csv(os.path.join(a.out,"correction_windows.csv"),index=False)
    daily_dgs.to_csv(os.path.join(a.out,"dgs10_asof_and_13w_change.csv"))
    dgs[["obs_date","yield10","release_date","available_date"]].to_csv(os.path.join(a.out,"dgs10_release_calendar.csv"),index=False)
    pd.DataFrame({"month":monthly.index.astype(str),"SPY_XLU_ratio":(monthly.SPY/monthly.XLU).values,
      "ratio_10m_change":ratio_change.values,"SPY_RSI14":rs_spy.values,"QQQ_RSI14":rs_qqq.values,
      "QQQ_leads_SPY":rs_qqq.gt(rs_spy).fillna(False).values}).to_csv(os.path.join(a.out,"monthly_signal_inputs.csv"),index=False)
    meta={"hypothesis":"At each completed month-end risk-off signal, if the latest available DGS10 is above its value 65 XNYS sessions earlier (approximately 13 weeks), use 37.5% IEF / 37.5% BIL / 25% XLP instead of 75% IEF / 25% XLP. If the 13-week yield change is zero or negative, retain 75% IEF / 25% XLP.",
      "models":"Current client-ready Candidate A/B including frozen 4%/1% early-entry state machine. A=SPY/XLU 10-month monthly relative strength. B adds QQQ 14-month monthly Wilder RSI leadership in risk-on.",
      "early_entry":"4% rebound from running low; 50% SPY plus 50% saved pre-entry target allocation; 20-session realized volatility lower than 3 sessions earlier; stop if raw SPY close falls below 99% of actual raw entry-session open; restore saved allocation next open; rearm only after fresh lower close.",
      "signal_timing":"H.15 release is on the next Federal business day at 4:15 p.m. ET, after the 4:00 p.m. ET equity close; special Board closures on 2018-12-05 and 2025-01-09 are included. A DGS10 observation becomes usable at the close of the next XNYS session after its H.15 release; monthly signals use only values available by the month-end close.",
      "execution":"Completed monthly signals execute next XNYS open. Core ETFs use adjusted-open/adjusted-close total-return proxy. BIL uses Yahoo split-adjusted dividend-excluded OHLC plus SSGA reconciled distributions credited to prior-close BIL holders in the overnight gap.",
      "transaction_cost":"5 bps per traded side; cost applied to gross absolute weight changes at actual rebalance opens.",
      "inputs":{"price_sha256":hashlib.sha256(open(a.parquet,"rb").read()).hexdigest(),
        "dgs10_sha256":hashlib.sha256(open(a.dgs10,"rb").read()).hexdigest(),
        "bil_ohlc_sha256":hashlib.sha256(open(a.bil_csv,"rb").read()).hexdigest(),
        "bil_distribution_sha256":hashlib.sha256(open(a.bil_distributions,"rb").read()).hexdigest(),
        "data_start":str(dates[0].date()),"data_end":str(dates[-1].date()),"sessions":len(dates),
        "dgs10_latest_obs":str(dgs.obs_date.max().date()),"dgs10_latest_value":float(dgs.sort_values("obs_date").yield10.iloc[-1]),"dgs10_latest_release_date":str(dgs.release_date.max().date()),"dgs10_latest_available_date":str(dgs.available_date.max().date()),
        "latest_asof_yield":float(daily_dgs.yield10.iloc[-1]),"latest_13w_change_pp":float(daily_dgs.change_13w_pp.iloc[-1])},
      "known_limitations":["Preliminary mixed-source total-return proxy, not full explicit cashflow accounting for every asset.",
        "BIL distribution ledger is reconciled but the Yahoo BIL OHLC and ledger alignment is not re-audited in this run.",
        "DGS10 release dates are mapped using the next Federal business day and next XNYS session after H.15 publication; current FRED history is not a point-in-time ALFRED vintage reconstruction.",
        "This challenger changes only the 75% defensive IEF sleeve during risk-off; it does not change the 25% XLP sleeve or any risk-on rule.",
        "No threshold sweep; 13-week positive/negative trend is the single predeclared rule."] }
    with open(os.path.join(a.out,"methodology.json"),"w") as f:json.dump(meta,f,indent=2)
    print(summary.to_string(index=False))
if __name__=="__main__":main()
