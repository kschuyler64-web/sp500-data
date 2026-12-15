#!/usr/bin/env python3
"""2x2 ablation: current client-ready A/B, CNN extreme-fear entry assist,
and half IEF-to-BIL defensive substitution under a rising 13-week DGS10 trend.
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
CNN_COMMIT="2e6bcba4cb7f7fd7d57c1f47738c68c1b80b67f2"
SPLIT_DATE=pd.Timestamp("2017-11-30")
VARIANTS=[
    ("CONTROL",False,False),
    ("FEAR_ASSIST_ONLY",False,True),
    ("HALF_BIL_ONLY",True,False),
    ("COMBINED",True,True)
]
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

def load_inputs(parquet,dgs_csv,cnn_csv,bil_csv,bil_dist_csv,start,end):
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

    bil=pd.read_csv(bil_csv);bil["date"]=pd.to_datetime(bil.date)
    bil=bil.loc[(bil.date>=pd.Timestamp(start))&(bil.date<=pd.Timestamp(end))].copy()
    if bil.date.duplicated().any():raise ValueError("Duplicate BIL dates")
    bil=bil.set_index("date").sort_index()
    bil_open=pd.to_numeric(bil.open,errors="coerce").reindex(common)
    bil_close=pd.to_numeric(bil.close,errors="coerce").reindex(common)
    if bil_open.isna().any() or bil_close.isna().any() or (bil_open<=0).any() or (bil_close<=0).any():
        raise ValueError("Missing or invalid BIL OHLC")
    if not bil.index.equals(common):raise ValueError("BIL XNYS calendar mismatch")
    dist=pd.read_csv(bil_dist_csv);dist["date"]=pd.to_datetime(dist.date)
    dist["ssga_distribution_split_adjusted"]=pd.to_numeric(dist["ssga_distribution_split_adjusted"],errors="coerce").fillna(0.0)
    bil_dist=dist.groupby("date")["ssga_distribution_split_adjusted"].sum().reindex(common).fillna(0.0)

    dgs=pd.read_csv(dgs_csv)
    date_col=next((c for c in dgs.columns if c.lower() in ("observation_date","date")),None)
    val_col=next((c for c in dgs.columns if c.upper()=="DGS10"),None)
    if date_col is None or val_col is None:raise ValueError(f"Unexpected DGS10 columns: {dgs.columns.tolist()}")
    dgs["obs_date"]=pd.to_datetime(dgs[date_col],errors="coerce").astype("datetime64[ns]")
    dgs["yield10"]=pd.to_numeric(dgs[val_col],errors="coerce")
    dgs=dgs.dropna(subset=["obs_date","yield10"]).sort_values("obs_date")
    # H.15 is published on the next Federal business day at 4:15 p.m. ET,
    # after the 4:00 p.m. ET equity-market close. A DGS10 observation is first
    # usable at the close of the next XNYS session after its H.15 release.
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
    if daily_dgs.yield10.isna().any():raise ValueError("DGS10 does not cover warmup/test period")
    daily_dgs=daily_dgs.set_index("date")
    daily_dgs["change_13w_pp"]=daily_dgs.yield10-daily_dgs.yield10.shift(65)
    daily_dgs["yield_rising_13w"]=daily_dgs.change_13w_pp>0
    daily_dgs=daily_dgs.loc[common]

    fg=pd.read_csv(cnn_csv)
    date_col=next((c for c in fg.columns if c.strip().lower()=="date"),None)
    value_col=next((c for c in fg.columns if c.strip().lower().replace("_"," ")=="fear greed"),None)
    if date_col is None or value_col is None:raise ValueError(f"Unexpected CNN columns: {fg.columns.tolist()}")
    fg["obs_date"]=pd.to_datetime(fg[date_col],errors="coerce")
    fg["score"]=pd.to_numeric(fg[value_col],errors="coerce")
    fg=fg.dropna(subset=["obs_date","score"]).sort_values("obs_date")
    if fg.obs_date.duplicated().any():raise ValueError("Duplicate CNN dates")
    if ((fg.score<0)|(fg.score>100)).any():raise ValueError("CNN score outside 0..100")
    next_session=dict(zip(common[:-1],common[1:]))
    fg["available_date"]=fg.obs_date.map(next_session)
    fg=fg.dropna(subset=["available_date"])
    daily_fg=pd.merge_asof(pd.DataFrame({"date":common}).sort_values("date"),
      fg[["available_date","obs_date","score"]].sort_values("available_date"),
      left_on="date",right_on="available_date",direction="backward")
    prevmap=dict(zip(common[1:],common[:-1]))
    daily_fg["prev_session_date"]=daily_fg.date.map(prevmap)
    daily_fg["obs_is_prev_session"]=daily_fg.obs_date.eq(daily_fg.prev_session_date)
    daily_fg["obs_lag_calendar_days"]=(daily_fg.date-daily_fg.obs_date).dt.days
    daily_fg["assist_available"]=(daily_fg.obs_date.ge(pd.Timestamp("2021-02-01")) &
      daily_fg.date.ge(pd.Timestamp("2021-02-02")) & daily_fg.obs_is_prev_session)
    daily_fg=daily_fg.set_index("date")
    return raw,common,core_open,core_close,rawopen,rawclose,close_all,bil_open,bil_close,bil_dist,daily_dgs,dgs,daily_fg,fg

def monthly_signals(close_all):
    latest=close_all.index.max()
    monthly=close_all[CORE].resample("ME").last().dropna()
    monthly=monthly.loc[monthly.index.to_period("M")<latest.to_period("M")]
    ratio=monthly.SPY/monthly.XLU
    change=ratio/ratio.shift(10)-1
    base=change.gt(0).where(change.notna())
    rs_spy=wilder_rsi(monthly.SPY,14);rs_qqq=wilder_rsi(monthly.QQQ,14)
    lead=rs_qqq.gt(rs_spy).fillna(False)
    return ({d.to_period("M"):bool(v) for d,v in base.dropna().items()},
            {d.to_period("M"):bool(v) for d,v in lead.items()},
            monthly,change,rs_spy,rs_qqq)

def build_yield_map(dates,base_map,daily_dgs):
    ymap={}
    for period in base_map:
        md=dates[dates.to_period("M")==period]
        if len(md):
            v=daily_dgs.loc[md[-1],"yield_rising_13w"]
            ymap[period]=bool(v) if pd.notna(v) else False
    return ymap

def build_base_weights(dates,rawopen,rawclose,daily_dgs,daily_fg,base_map,qqq_map,yield_map,model,yield_challenger,fear_assist):
    vol20=rawclose.SPY.pct_change().rolling(20).std(ddof=1)*np.sqrt(252)
    vol_gate=(vol20<vol20.shift(3)).fillna(False)
    current={"SPY":1.0,"XLU":0.0,"QQQ":0.0,"IEF":0.0,"XLP":0.0,"BIL":0.0}
    state="MONTHLY_RISK_ON";base_risk_on=True
    saved=None;entry_fill=None;armed=True;running_low=np.inf;rearm_ref=None
    pending_entry=False;pending_exit=False;exit_signal_close=None;pending_entry_assisted=False
    rows=[];events=[];unconfirmed=0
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
                    state="MONTHLY_RISK_ON";saved=None;entry_fill=None
                    armed=True;running_low=np.inf;rearm_ref=None
                    pending_entry=False;pending_exit=False;exit_signal_close=None;pending_entry_assisted=False
                elif state not in ("EARLY_ACTIVE","EARLY_ENTRY_PENDING","EXIT_PENDING"):
                    use_bil=bool(yield_map.get(period,False)) if yield_challenger else False
                    desired={"SPY":0.0,"XLU":0.0,"QQQ":0.0,
                      "IEF":0.375 if use_bil else 0.75,"XLP":0.25,"BIL":0.375 if use_bil else 0.0}
                    state="DEFENSIVE"
        if pending_entry and state=="EARLY_ENTRY_PENDING":
            saved=current.copy()
            desired={k:0.5*saved.get(k,0.0) for k in ALL}
            desired["SPY"]=desired.get("SPY",0.0)+0.5
            entry_fill=float(rawopen.loc[day,"SPY"])
            state="EARLY_ACTIVE";pending_entry=False
            events.append({"date":day.date().isoformat(),"event":"EARLY_ENTRY","model":model,
              "variant":f"Y{int(yield_challenger)}F{int(fear_assist)}","sentiment_assisted":bool(pending_entry_assisted),
              "entry_fill":entry_fill,"saved_weights":json.dumps(saved,sort_keys=True)})
            pending_entry_assisted=False
        if pending_exit and state=="EXIT_PENDING":
            desired=saved.copy()
            state="DEFENSIVE";armed=False;rearm_ref=exit_signal_close
            running_low=np.inf;saved=None;entry_fill=None
            pending_exit=False;exit_signal_close=None
            events.append({"date":day.date().isoformat(),"event":"BUFFERED_REVERSAL","model":model,
              "variant":f"Y{int(yield_challenger)}F{int(fear_assist)}","sentiment_assisted":False,
              "exit_signal_close":rearm_ref})
        if desired is not None:current=desired.copy()
        row={"date":day,"state":state,"base_risk_on":base_risk_on,
          "vol20":float(vol20.loc[day]) if pd.notna(vol20.loc[day]) else np.nan,
          "vol20_declining_3d":bool(vol_gate.loc[day]),
          "yield10_asof":float(daily_dgs.loc[day,"yield10"]),
          "yield10_change_13w_pp":float(daily_dgs.loc[day,"change_13w_pp"]) if pd.notna(daily_dgs.loc[day,"change_13w_pp"]) else np.nan,
          "yield_rising_13w":bool(daily_dgs.loc[day,"yield_rising_13w"]) if pd.notna(daily_dgs.loc[day,"yield_rising_13w"]) else False,
          "fear_greed_score":daily_fg.loc[day,"score"],
          "fear_greed_obs_date":daily_fg.loc[day,"obs_date"],
          "fear_greed_assist_available":bool(daily_fg.loc[day,"assist_available"]),
          "fear_greed_lag_days":daily_fg.loc[day,"obs_lag_calendar_days"],
          "entry_fill":entry_fill if entry_fill is not None else np.nan,
          "running_low":running_low if np.isfinite(running_low) else np.nan}
        row.update({f"{k}_weight":current.get(k,0.0) for k in ALL})
        rows.append(row)
        if i==len(dates)-1:continue
        close_spy=float(rawclose.loc[day,"SPY"])
        if not base_risk_on and state=="DEFENSIVE" and not pending_entry and not pending_exit:
            if not armed and close_spy<rearm_ref:
                running_low=close_spy;armed=True
            if armed:
                running_low=min(running_low,close_spy)
                rebound=close_spy>=running_low*1.04
                if rebound:
                    vol_confirm=bool(vol_gate.loc[day])
                    fg_score=daily_fg.loc[day,"score"]
                    fg_confirm=bool(fear_assist and daily_fg.loc[day,"assist_available"] and pd.notna(fg_score) and float(fg_score)<=25)
                    if vol_confirm or fg_confirm:
                        pending_entry=True;pending_entry_assisted=bool((not vol_confirm) and fg_confirm)
                        state="EARLY_ENTRY_PENDING"
                    else:
                        unconfirmed+=1
        elif state=="EARLY_ACTIVE" and not pending_exit:
            if close_spy<entry_fill*0.99:
                pending_exit=True;state="EXIT_PENDING";exit_signal_close=close_spy
    base=pd.DataFrame(rows).set_index("date")
    return base,pd.DataFrame(events),unconfirmed

def simulate(model,variant,base,core_open,core_close,bil_open,bil_close,bil_dist):
    dates=base.index
    eff={k:float(base.iloc[0][f"{k}_weight"]) for k in ALL}
    wealth=INITIAL;equity=[wealth];rets=[0.0];turnover_total=0.0;changes=0
    daily=[{"date":dates[0],"model":model,"variant":variant,"equity":wealth,
      "daily_return":0.0,**{f"{k}_weight":eff[k] for k in ALL}}]
    for i in range(1,len(dates)):
        prev,day=dates[i-1],dates[i]
        desired={k:float(base.loc[day,f"{k}_weight"]) for k in ALL}
        previous_desired={k:float(base.loc[prev,f"{k}_weight"]) for k in ALL}
        changed=any(abs(desired[k]-previous_desired[k])>1e-10 for k in ALL)
        gap_factors={}
        for k in ALL:
            gap_factors[k]=((bil_open.loc[day]+bil_dist.loc[day])/bil_close.loc[prev]
                if k=="BIL" else core_open.loc[day,k]/core_close.loc[prev,k])
        gap_factor=sum(eff[k]*gap_factors[k] for k in ALL)
        pre_open={k:eff[k]*gap_factors[k]/gap_factor for k in ALL}
        target=desired if changed else pre_open
        turnover=sum(abs(target[k]-pre_open[k]) for k in ALL) if changed else 0.0
        cost=turnover*COST_BPS/10000.0
        intra={k:(bil_close.loc[day]/bil_open.loc[day] if k=="BIL" else core_close.loc[day,k]/core_open.loc[day,k]) for k in ALL}
        intraday_factor=sum(target[k]*intra[k] for k in ALL)
        dayret=gap_factor*(1-cost)*intraday_factor-1
        wealth*=1+dayret;equity.append(wealth);rets.append(dayret)
        if turnover>1e-12:changes+=1
        turnover_total+=turnover
        eff={k:target[k]*intra[k]/intraday_factor for k in ALL}
        daily.append({"date":day,"model":model,"variant":variant,"equity":wealth,
          "daily_return":dayret,**{f"{k}_weight":eff[k] for k in ALL}})
    idx=pd.DatetimeIndex(dates);r=pd.Series(rets,index=idx);e=pd.Series(equity,index=idx)
    return r,e,pd.DataFrame(daily),turnover_total,changes

def metric_row(model,variant,yield_challenger,fear_assist,r,e,turnover,changes,base,events,unconfirmed):
    rr=r.iloc[1:];years=(e.index[-1]-e.index[0]).days/365.25
    sd=rr.std(ddof=1);dd=e/e.cummax()-1
    ov=r.loc[r.index>=pd.Timestamp("2021-02-01")]
    og=(1+ov).cumprod();oy=(ov.index[-1]-pd.Timestamp("2021-02-01")).days/365.25
    osd=ov.std(ddof=1);odd=(og/og.cummax()-1).min()
    ent=events[events.event=="EARLY_ENTRY"] if not events.empty else pd.DataFrame()
    rev=events[events.event=="BUFFERED_REVERSAL"] if not events.empty else pd.DataFrame()
    return {"model":model,"variant":variant,"yield_challenger":yield_challenger,"fear_assist":fear_assist,
      "start":str(e.index[0].date()),"end":str(e.index[-1].date()),"sessions":len(e),
      "ending_value":float(e.iloc[-1]),"CAGR":float((e.iloc[-1]/INITIAL)**(1/years)-1),
      "max_drawdown":float(dd.min()),"annualized_volatility":float(sd*np.sqrt(252)),
      "Sharpe_rf0":float(rr.mean()/sd*np.sqrt(252)),
      "CNN_overlap_sessions":len(ov),"CNN_overlap_ending_multiple":float(og.iloc[-1]),
      "CNN_overlap_CAGR":float(og.iloc[-1]**(1/oy)-1),"CNN_overlap_max_drawdown":float(odd),
      "CNN_overlap_annualized_volatility":float(osd*np.sqrt(252)),
      "CNN_overlap_Sharpe_rf0":float(ov.mean()/osd*np.sqrt(252)),
      "one_way_turnover":float(turnover),"allocation_changes":int(changes),
      "early_entries":len(ent),"buffered_reversal_exits":len(rev),
      "sentiment_assisted_entries":int(ent.sentiment_assisted.sum()) if len(ent) else 0,
      "unconfirmed_entry_signals":int(unconfirmed),
      "average_BIL_target_weight":float(base.BIL_weight.mean()),
      "BIL_target_sessions":int((base.BIL_weight>0).sum()),
      "average_IEF_target_weight":float(base.IEF_weight.mean())}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--parquet",required=True);ap.add_argument("--dgs10",required=True)
    ap.add_argument("--cnn-csv",required=True);ap.add_argument("--bil-csv",required=True)
    ap.add_argument("--bil-distributions",required=True);ap.add_argument("--out",default="combined_2x2_ablation")
    a=ap.parse_args();os.makedirs(a.out,exist_ok=True)
    raw,dates,core_open,core_close,rawopen,rawclose,close_all,bil_open,bil_close,bil_dist,daily_dgs,dgs,daily_fg,fg=load_inputs(
      a.parquet,a.dgs10,a.cnn_csv,a.bil_csv,a.bil_distributions,START,END)
    base_map,qqq_map,monthly,ratio_change,rs_spy,rs_qqq=monthly_signals(close_all)
    yield_map=build_yield_map(dates,base_map,daily_dgs)
    summaries=[];dailies=[];states=[];events=[];corrections=[]
    for model in ["A","B"]:
      for variant,yield_challenger,fear_assist in VARIANTS:
        base,ev,unconfirmed=build_base_weights(dates,rawopen,rawclose,daily_dgs,daily_fg,
          base_map,qqq_map,yield_map,model,yield_challenger,fear_assist)
        r,e,d,turn,changes=simulate(model,variant,base,core_open,core_close,bil_open,bil_close,bil_dist)
        summaries.append(metric_row(model,variant,yield_challenger,fear_assist,r,e,turn,changes,base,ev,unconfirmed))
        dailies.append(d);states.append(base.reset_index().assign(model=model,variant=variant))
        if not ev.empty:events.append(ev.assign(variant=variant))
        for name,p,t in EVENTS:
          p=pd.Timestamp(p);t=pd.Timestamp(t)
          if p in e.index and t in e.index:
            z=e.loc[p:t]
            corrections.append({"model":model,"variant":variant,"event":name,
              "peak_to_trough_return":float(e.loc[t]/e.loc[p]-1),
              "worst_drawdown_in_window":float((z/z.cummax()-1).min())})
    summary=pd.DataFrame(summaries)
    # Matched SPY buy-and-hold benchmark on the same adjusted-close series and dates.
    spy_r=core_close.SPY.pct_change().fillna(0.0)
    spy_e=INITIAL*(1.0+spy_r).cumprod()
    spy_years=(spy_e.index[-1]-spy_e.index[0]).days/365.25
    spy_sd=spy_r.iloc[1:].std(ddof=1)
    spy_dd=(spy_e/spy_e.cummax()-1.0).min()
    spy_ov=spy_r.loc[spy_r.index>=pd.Timestamp("2021-02-01")]
    spy_og=(1.0+spy_ov).cumprod()
    spy_oy=(spy_ov.index[-1]-pd.Timestamp("2021-02-01")).days/365.25
    spy_osd=spy_ov.std(ddof=1)
    benchmark={"model":"SPY_B&H","variant":"BUY_AND_HOLD","yield_challenger":False,"fear_assist":False,
      "start":str(spy_e.index[0].date()),"end":str(spy_e.index[-1].date()),"sessions":len(spy_e),
      "ending_value":float(spy_e.iloc[-1]),"CAGR":float((spy_e.iloc[-1]/INITIAL)**(1/spy_years)-1),
      "max_drawdown":float(spy_dd),"annualized_volatility":float(spy_sd*np.sqrt(252)),
      "Sharpe_rf0":float(spy_r.iloc[1:].mean()/spy_sd*np.sqrt(252)),
      "CNN_overlap_sessions":len(spy_ov),"CNN_overlap_ending_multiple":float(spy_og.iloc[-1]),
      "CNN_overlap_CAGR":float(spy_og.iloc[-1]**(1/spy_oy)-1),
      "CNN_overlap_max_drawdown":float((spy_og/spy_og.cummax()-1.0).min()),
      "CNN_overlap_annualized_volatility":float(spy_osd*np.sqrt(252)),
      "CNN_overlap_Sharpe_rf0":float(spy_ov.mean()/spy_osd*np.sqrt(252)),
      "one_way_turnover":0.0,"allocation_changes":0,"early_entries":0,"buffered_reversal_exits":0,
      "sentiment_assisted_entries":0,"unconfirmed_entry_signals":0,"average_BIL_target_weight":0.0,
      "BIL_target_sessions":0,"average_IEF_target_weight":0.0}
    summary=pd.concat([summary,pd.DataFrame([benchmark])],ignore_index=True)
    pd.DataFrame({"date":spy_e.index,"equity":spy_e.values,"daily_return":spy_r.values}).to_csv(
      os.path.join(a.out,"spy_buy_and_hold_benchmark.csv"),index=False)
    summary.to_csv(os.path.join(a.out,"summary.csv"),index=False)
    # Matched paired deltas vs control for each candidate.
    paired=[]
    for model in ["A","B"]:
      ctrl=summary[(summary.model==model)&(summary.variant=="CONTROL")].iloc[0]
      for variant,_,_ in VARIANTS[1:]:
        x=summary[(summary.model==model)&(summary.variant==variant)].iloc[0]
        paired.append({"model":model,"variant":variant,
          "ending_value_change":x.ending_value-ctrl.ending_value,
          "ending_value_change_pct":x.ending_value/ctrl.ending_value-1,
          "CAGR_change_pp":100*(x.CAGR-ctrl.CAGR),
          "max_drawdown_change_pp":100*(x.max_drawdown-ctrl.max_drawdown),
          "Sharpe_change":x.Sharpe_rf0-ctrl.Sharpe_rf0,
          "CNN_overlap_CAGR_change_pp":100*(x.CNN_overlap_CAGR-ctrl.CNN_overlap_CAGR),
          "CNN_overlap_maxDD_change_pp":100*(x.CNN_overlap_max_drawdown-ctrl.CNN_overlap_max_drawdown),
          "CNN_overlap_Sharpe_change":x.CNN_overlap_Sharpe_rf0-ctrl.CNN_overlap_Sharpe_rf0,
          "sentiment_assisted_entries":x.sentiment_assisted_entries,
          "early_entries":x.early_entries,"reversal_exits":x.buffered_reversal_exits})
    pd.DataFrame(paired).to_csv(os.path.join(a.out,"paired_comparison_vs_control.csv"),index=False)
    pd.concat(dailies,ignore_index=True).to_csv(os.path.join(a.out,"daily_equity_and_weights.csv"),index=False)
    pd.concat(states,ignore_index=True).to_csv(os.path.join(a.out,"base_states_and_signals.csv"),index=False)
    pd.concat(events,ignore_index=True).to_csv(os.path.join(a.out,"state_events.csv"),index=False)
    pd.DataFrame(corrections).to_csv(os.path.join(a.out,"correction_windows.csv"),index=False)
    daily_dgs.to_csv(os.path.join(a.out,"dgs10_asof_and_13w_change.csv"))
    dgs[["obs_date","yield10","release_date","available_date"]].to_csv(os.path.join(a.out,"dgs10_release_calendar.csv"),index=False)
    daily_fg.to_csv(os.path.join(a.out,"cnn_fear_greed_asof.csv"))
    pd.DataFrame({"month":monthly.index.astype(str),"SPY_XLU_ratio":(monthly.SPY/monthly.XLU).values,
      "ratio_10m_change":ratio_change.values,"SPY_RSI14":rs_spy.values,"QQQ_RSI14":rs_qqq.values,
      "QQQ_leads_SPY":rs_qqq.gt(rs_spy).fillna(False).values}).to_csv(os.path.join(a.out,"monthly_signal_inputs.csv"),index=False)
    meta={"purpose":"Matched 2x2 ablation on current client-ready A/B: control; CNN Extreme Fear entry assist only; half IEF-to-BIL defensive substitution only; both combined.",
      "candidate_rules":"A=SPY/XLU 10-month monthly relative strength. B adds QQQ 14-month monthly Wilder RSI leadership in risk-on. Risk-off base=75% IEF/25% XLP.",
      "fear_assist":"After mandatory 4% SPY rebound, prior-session CNN Fear & Greed <=25 may substitute for the vol20_declining_3d gate. The normal volatility gate remains sufficient. 1% buffered reversal and saved-allocation restoration unchanged. Exact prior-session data required; active only from 2021-02-01.",
      "yield_defensive":"At completed month-end risk-off signal, if DGS10 is above its value 65 XNYS sessions earlier, replace half of the 75% IEF sleeve: 37.5% IEF/37.5% BIL/25% XLP. Otherwise 75% IEF/25% XLP.",
      "early_entry":"4% rebound from running low; 50% SPY plus 50% exact saved pre-entry allocation; 20-session annualized realized volatility lower than value three sessions earlier OR, if enabled, exact prior-session CNN score <=25; stop if raw SPY close below 99% of raw entry-session open; restore saved allocation next eligible open; rearm only after fresh lower close.",
      "timing":"Monthly signals at completed month-end. H.15 DGS10 release is next Federal business day at 4:15 p.m. ET, after the 4:00 p.m. ET equity close; observation becomes usable at the close of the next XNYS session after release. Includes special Board closures 2018-12-05 and 2025-01-09. CNN score mapped to next XNYS session after prior-session observation. Close-based signals execute next eligible open.",
      "cost":"5 bps per traded side; no discretionary changes.",
      "cnn_source":{"commit":CNN_COMMIT,"first_date":str(fg.obs_date.min().date()),"last_date":str(fg.obs_date.max().date()),
        "last_available":str(fg.available_date.max().date()),"exact_prior_session_coverage":float(daily_fg.loc[daily_fg.index>=pd.Timestamp("2021-02-01"),"obs_is_prev_session"].mean())},
      "dgs10_latest_raw_observation":{"observation_date":str(dgs.sort_values("obs_date").obs_date.iloc[-1].date()),
        "yield10":float(dgs.sort_values("obs_date").yield10.iloc[-1]),
        "release_date":str(dgs.sort_values("obs_date").release_date.iloc[-1].date()),
        "available_date":None if pd.isna(dgs.sort_values("obs_date").available_date.iloc[-1]) else str(dgs.sort_values("obs_date").available_date.iloc[-1].date())},
      "dgs10_latest_asof_observation":{"observation_date":str(daily_dgs.obs_date.iloc[-1].date()),
        "yield10":float(daily_dgs.yield10.iloc[-1]),
        "release_date":str(daily_dgs.release_date.iloc[-1].date()),
        "available_date":str(daily_dgs.available_date.iloc[-1].date()),
        "change_13w_pp":float(daily_dgs.change_13w_pp.iloc[-1])},
      "data_period":{"start":str(dates[0].date()),"end":str(dates[-1].date()),"sessions":len(dates)},
      "inputs":{"price_sha256":hashlib.sha256(open(a.parquet,"rb").read()).hexdigest(),
        "dgs10_sha256":hashlib.sha256(open(a.dgs10,"rb").read()).hexdigest(),
        "cnn_sha256":hashlib.sha256(open(a.cnn_csv,"rb").read()).hexdigest(),
        "bil_ohlc_sha256":hashlib.sha256(open(a.bil_csv,"rb").read()).hexdigest(),
        "bil_distribution_sha256":hashlib.sha256(open(a.bil_distributions,"rb").read()).hexdigest()},
      "limitations":["Preliminary matched adjusted-open/adjusted-close core ETF and BIL market-price plus cash-distribution accounting; not explicit-cashflow final audit.",
        "CNN history before 2021-02-01 is third-party archive and is not used by the assist.",
        "BIL official NAV/price/distribution lineage has been independently audited against SSGA workbooks; one flagged 2022-03-01 $0.022 override is not in the SSGA workbook row but is corroborated by independent dividend sources (one vendor lists $0.0215). See BIL_OFFICIAL_SSGA_NAV_DISTRIBUTION_LINEAGE_AUDIT_2026-12-15.md.",
        "No parameter sweep; thresholds are fixed at CNN <=25, DGS10 65-session positive change, and 50% of the IEF sleeve."]}
    with open(os.path.join(a.out,"methodology.json"),"w") as f:json.dump(meta,f,indent=2)
    print(summary.to_string(index=False))
    print(pd.DataFrame(paired).to_string(index=False))
if __name__=="__main__":main()
