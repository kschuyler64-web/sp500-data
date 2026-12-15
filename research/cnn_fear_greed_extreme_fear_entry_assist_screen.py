#!/usr/bin/env python3
"""Preliminary contrarian CNN Fear & Greed confirmation test.
Uses adjusted OHLC proxy returns for screening; this is not the explicit-cashflow audit engine.
"""
from pathlib import Path
import argparse, hashlib, json
import numpy as np
import pandas as pd
import duckdb
import exchange_calendars as xc

TICKERS=["SPY","XLU","QQQ","IEF","XLP"]
DEF={"SPY":0.0,"QQQ":0.0,"IEF":0.75,"XLP":0.25}
EVENTS=[
("Great Recession","2007-10-09","2009-03-09"),
("2015 correction","2015-05-21","2015-08-25"),
("2015-16 correction","2015-11-03","2016-02-11"),
("2018 volatility shock","2018-01-26","2018-02-08"),
("2018 Q4 decline","2018-09-20","2018-12-24"),
("COVID decline","2020-02-19","2020-03-23"),
("2022 bear market","2022-01-03","2022-10-12"),
("2023 correction","2023-07-31","2023-10-27"),
("2025 correction","2025-02-19","2025-04-08"),
("2026 correction 1","2026-01-27","2026-03-30"),
("2026 correction 2","2026-10-06","2026-11-20")]

def wilder_rsi(x,n=14):
    x=pd.Series(x,dtype=float); d=x.diff(); up=d.clip(lower=0); dn=(-d).clip(lower=0)
    out=pd.Series(np.nan,index=x.index,dtype=float)
    if len(x)<=n:return out
    ag=float(up.iloc[1:n+1].mean()); al=float(dn.iloc[1:n+1].mean())
    def calc(g,l): return 100.0 if l==0 and g>0 else (50.0 if l==0 else 100-100/(1+g/l))
    out.iloc[n]=calc(ag,al)
    for i in range(n+1,len(x)):
        ag=((n-1)*ag+float(up.iloc[i]))/n
        al=((n-1)*al+float(dn.iloc[i]))/n
        out.iloc[i]=calc(ag,al)
    return out

def load_inputs(prices_path,sentiment_path,start,end):
    con=duckdb.connect()
    p=str(Path(prices_path).resolve()).replace("'","''")
    raw=con.execute(f"""
      SELECT CAST(date AS DATE) date, upper(ticker) ticker,
             CAST(open AS DOUBLE) open, CAST(close AS DOUBLE) close,
             CAST(adj_close AS DOUBLE) adj_close, CAST(source AS VARCHAR) source
      FROM read_parquet('{p}')
      WHERE upper(ticker) IN ('SPY','XLU','QQQ','IEF','XLP') AND lower(source)='yahoo'
      ORDER BY date,ticker
    """).df()
    raw["date"]=pd.to_datetime(raw.date)
    if raw.duplicated(["date","ticker"]).any(): raise ValueError("Duplicate date/ticker rows")
    if set(raw.ticker.unique())!=set(TICKERS): raise ValueError("ETF ticker set mismatch")
    if raw[["open","close","adj_close"]].isna().any().any() or (raw[["open","close","adj_close"]]<=0).any().any():
        raise ValueError("Invalid required OHLC/adjusted close")
    wide={c:raw.pivot(index="date",columns="ticker",values=c).sort_index() for c in ["open","close","adj_close"]}
    common=wide["close"].dropna(subset=TICKERS).index
    common=common[(common>=pd.Timestamp(start))&(common<=pd.Timestamp(end))]
    expected=pd.DatetimeIndex(xc.get_calendar("XNYS").sessions_in_range(start,end)).tz_localize(None)
    if not common.equals(expected): raise ValueError(f"Common ETF calendar mismatch: {len(common)} vs {len(expected)}")
    for t in TICKERS:
        if wide["close"].loc[common,t].isna().any(): raise ValueError(f"Missing {t} close")
    # Adjusted open proxy preserves the same distribution-adjusted return convention
    # used in earlier preliminary challenger screens.
    adj_open=wide["open"]*wide["adj_close"]/wide["close"]
    close=wide["adj_close"].loc[common,TICKERS].astype(float)
    opn=adj_open.loc[common,TICKERS].astype(float)
    close_all=wide["adj_close"][TICKERS].dropna(how="all").astype(float)
    fg=pd.read_csv(sentiment_path)
    date_col=next((c for c in fg.columns if c.strip().lower()=="date"),None)
    value_col=next((c for c in fg.columns if c.strip().lower().replace("_"," ")=="fear greed"),None)
    if date_col is None or value_col is None: raise ValueError(f"Unexpected Fear & Greed columns: {list(fg.columns)}")
    fg["obs_date"]=pd.to_datetime(fg[date_col],errors="coerce")
    fg["score"]=pd.to_numeric(fg[value_col],errors="coerce")
    fg=fg.dropna(subset=["obs_date","score"]).sort_values("obs_date")
    if fg.obs_date.duplicated().any(): raise ValueError("Duplicate Fear & Greed dates")
    if ((fg.score<0)|(fg.score>100)).any(): raise ValueError("Fear & Greed score outside 0-100")
    # Make each daily score available only on the next XNYS session.
    next_session=dict(zip(common[:-1],common[1:]))
    fg["available_date"]=fg.obs_date.map(next_session)
    fg=fg.dropna(subset=["available_date"])
    daily_fg=pd.merge_asof(pd.DataFrame({"date":common}).sort_values("date"),
        fg[["available_date","obs_date","score"]].sort_values("available_date"),
        left_on="date",right_on="available_date",direction="backward")
    # Mark exact one-session matches. If a daily observation is missing, the gate is
    # disabled for that session rather than carrying a stale sentiment value forward.
    prevmap=dict(zip(common[1:],common[:-1]))
    daily_fg["prev_session_date"]=daily_fg.date.map(prevmap)
    daily_fg["obs_is_prev_session"]=daily_fg.obs_date.eq(daily_fg.prev_session_date)
    daily_fg["obs_lag_calendar_days"]=(daily_fg.date-daily_fg.obs_date).dt.days
    daily_fg=daily_fg.set_index("date")
    return raw,close,opn,close_all,daily_fg,fg

def monthly_signals(close,start,end):
    # Exclude the partial current month; use only completed month-end observations.
    latest=close.index.max()
    all_month=close[TICKERS].resample("ME").last().dropna()
    all_month=all_month.loc[all_month.index.to_period("M") < latest.to_period("M")]
    ratio=all_month.SPY/all_month.XLU
    change=ratio/ratio.shift(10)-1
    base=change.gt(0).where(change.notna())
    # Wilder RSI is warmed with available monthly history before portfolio start.
    rs_spy=wilder_rsi(all_month.SPY,14)
    rs_qqq=wilder_rsi(all_month.QQQ,14)
    lead=rs_qqq.gt(rs_spy).fillna(False)
    bm={d.to_period("M"):bool(v) for d,v in base.dropna().items()}
    qm={d.to_period("M"):bool(v) for d,v in lead.items()}
    return bm,qm,all_month,change,rs_spy,rs_qqq

def sentiment_assist_asof(daily_fg,day):
    obs=daily_fg.loc[day,"obs_date"]
    score=daily_fg.loc[day,"score"]
    active=bool(pd.notna(obs) and obs>=pd.Timestamp("2021-02-01") and day>=pd.Timestamp("2021-02-02") and daily_fg.loc[day,"obs_is_prev_session"])
    return active,score,obs

def rebalance(holdings,open_px,target,fee_rate=0.0005):
    current={t:holdings[t]*open_px[t] for t in TICKERS}
    before=sum(current.values())
    lo,hi=0.0,before
    for _ in range(120):
        mid=(lo+hi)/2
        gross=sum(abs(target.get(t,0.0)*mid-current[t]) for t in TICKERS)
        f=mid+fee_rate*gross-before
        if f>0:hi=mid
        else:lo=mid
    post=(lo+hi)/2
    changes={t:target.get(t,0.0)*post-current[t] for t in TICKERS}
    turnover=sum(abs(v) for v in changes.values())
    fee=fee_rate*turnover
    new={t:target.get(t,0.0)*post/open_px[t] for t in TICKERS}
    return new,turnover,fee

def target_state(weights):
    if weights.get("QQQ",0)>0.999999:return "QQQ"
    if weights.get("SPY",0)>0.999999:return "SPY"
    if abs(weights.get("IEF",0)-0.75)<1e-8 and abs(weights.get("XLP",0)-0.25)<1e-8:return "DEFENSIVE"
    if weights.get("SPY",0)>0 and weights.get("IEF",0)>0:return "EARLY_ENTRY"
    return "OTHER"

def simulate(close,opn,rawclose,rawopen,daily_fg,base_map,qqq_map,model,sentiment_assist,start,end):
    dates=close.index
    spy_ret=rawclose.SPY.pct_change()
    vol20=spy_ret.rolling(20).std(ddof=1)*np.sqrt(252)
    vol_gate=(vol20<vol20.shift(3)).fillna(False)
    holdings={t:0.0 for t in TICKERS}
    initial=100000.0; first=dates[0]
    first_value=initial/(1+0.0005)
    holdings["SPY"]=first_value/opn.loc[first,"SPY"]
    prev_nav=initial
    current_target={"SPY":1.0,"QQQ":0.0,"IEF":0.0,"XLP":0.0,"XLU":0.0}
    state="MONTHLY_RISK_ON"; base_risk_on=True
    saved=None; entry_fill=None; armed=True; running_low=np.inf; rearm_ref=None
    pending_entry=False; pending_exit=False; exit_signal_close=None
    nav=[]; rets=[]; rows=[]; trades=[]; fees=initial-first_value
    total_turnover=first_value; state_changes=0; entries=0; stops=0; blocked=0; assisted=0; early_days=0
    # The first day begins with an initial SPY purchase.
    for i,day in enumerate(dates):
        prev=dates[i-1] if i else None
        desired=None
        # Completed prior-month signal executes at this session's open.
        if i and day.to_period("M")!=prev.to_period("M"):
            period=prev.to_period("M")
            if period in base_map:
                base_risk_on=base_map[period]
                if base_risk_on:
                    qlead=qqq_map.get(period,False)
                    desired=({"SPY":0.0,"QQQ":1.0,"IEF":0.0,"XLP":0.0,"XLU":0.0}
                             if model=="B" and qlead else
                             {"SPY":1.0,"QQQ":0.0,"IEF":0.0,"XLP":0.0,"XLU":0.0})
                    state="MONTHLY_RISK_ON"; saved=None; entry_fill=None
                    armed=True; running_low=np.inf; rearm_ref=None
                    pending_entry=False; pending_exit=False; exit_signal_close=None
                elif state not in ("EARLY_ACTIVE","EARLY_ENTRY_PENDING","EXIT_PENDING"):
                    desired=DEF.copy(); desired["XLU"]=0.0
                    state="DEFENSIVE"
        # Pending close signal is executed at today's open, unless a monthly risk-on signal superseded it.
        if pending_entry and state=="EARLY_ENTRY_PENDING":
            saved=current_target.copy()
            desired={t:0.5*saved.get(t,0.0) for t in TICKERS}
            desired["SPY"]=desired.get("SPY",0.0)+0.5
            entry_fill=float(rawopen.loc[day,"SPY"])
            state="EARLY_ACTIVE"; pending_entry=False; entries+=1
        if pending_exit and state=="EXIT_PENDING":
            desired=saved.copy()
            state="DEFENSIVE"; armed=False; rearm_ref=exit_signal_close
            running_low=np.inf; saved=None; entry_fill=None
            pending_exit=False; exit_signal_close=None; stops+=1
        # Execute only on a logical allocation-state transition.
        if desired is not None:
            new_state=target_state(desired); old_state=target_state(current_target)
            if new_state!=old_state:
                holdings,turn,fee=rebalance(holdings,opn.loc[day].to_dict(),desired)
                total_turnover+=turn; fees+=fee; state_changes+=1
                trades.append({"date":day.date().isoformat(),"from":old_state,"to":new_state,"turnover":turn,"fee":fee})
            current_target=desired.copy()
        # Market close valuation, with adjusted prices incorporating distributions.
        close_nav=sum(holdings[t]*close.loc[day,t] for t in TICKERS)
        dayret=close_nav/prev_nav-1.0
        nav.append(close_nav); rets.append(dayret)
        row={"date":day,"model":model,"sentiment_assist":sentiment_assist,"state":state,
             "base_risk_on":base_risk_on,"fear_greed_score":daily_fg.loc[day,"score"],
             "fear_greed_obs_date":daily_fg.loc[day,"obs_date"],"fear_greed_assist_available":sentiment_assist_asof(daily_fg,day)[0],
             "fear_greed_obs_is_prev_session":bool(daily_fg.loc[day,"obs_is_prev_session"]), "fear_greed_lag_days":daily_fg.loc[day,"obs_lag_calendar_days"],
             "vol20":float(vol20.loc[day]) if pd.notna(vol20.loc[day]) else np.nan,
             "vol20_declining_3d":bool(vol_gate.loc[day]),
             "entry_fill":entry_fill if entry_fill is not None else np.nan,
             "running_low":running_low if np.isfinite(running_low) else np.nan,
             "equity":close_nav,"daily_return":dayret,
             "SPY_weight":holdings["SPY"]*close.loc[day,"SPY"]/close_nav,
             "QQQ_weight":holdings["QQQ"]*close.loc[day,"QQQ"]/close_nav,
             "IEF_weight":holdings["IEF"]*close.loc[day,"IEF"]/close_nav,
             "XLP_weight":holdings["XLP"]*close.loc[day,"XLP"]/close_nav}
        rows.append(row)
        if state=="EARLY_ACTIVE": early_days+=1
        # Close-based early-entry and reversal logic; execute next session open.
        if i==len(dates)-1: continue
        close_spy=float(rawclose.loc[day,"SPY"])
        if not base_risk_on and state=="DEFENSIVE" and not pending_entry and not pending_exit:
            if not armed and close_spy<rearm_ref:
                running_low=close_spy; armed=True
            if armed:
                running_low=min(running_low,close_spy)
                rebound=close_spy>=running_low*1.04
                if rebound:
                    active,score,obs=sentiment_assist_asof(daily_fg,day)
                    vol_confirm=bool(vol_gate.loc[day])
                    fear_confirm=bool(active and pd.notna(score) and float(score)<=25)
                    if vol_confirm or (sentiment_assist and fear_confirm):
                        if (not vol_confirm) and fear_confirm:
                            assisted+=1
                        pending_entry=True; state="EARLY_ENTRY_PENDING"
                    else:
                        blocked+=1
        elif state=="EARLY_ACTIVE" and not pending_exit:
            if close_spy<entry_fill*0.99:
                pending_exit=True; state="EXIT_PENDING"; exit_signal_close=close_spy
        prev_nav=close_nav
    d=pd.DataFrame(rows).set_index("date")
    r=pd.Series(rets,index=dates)
    e=pd.Series(nav,index=dates)
    years=(dates[-1]-dates[0]).days/365.25
    sd=r.iloc[1:].std(ddof=1)
    overlap_returns=r.loc[r.index>=pd.Timestamp("2021-02-01")]
    overlap_growth=(1+overlap_returns).cumprod()
    overlap_years=(overlap_returns.index[-1]-pd.Timestamp("2021-02-01")).days/365.25
    overlap_sd=overlap_returns.std(ddof=1)
    overlap_dd=(overlap_growth/overlap_growth.cummax()-1).min()
    dd=e/e.cummax()-1
    trough=dd.idxmin(); peak=e.loc[:trough].idxmax()
    result={"model":model,"sentiment_assist":sentiment_assist,"start":str(dates[0].date()),"end":str(dates[-1].date()),
      "sessions":len(dates),"ending_value":float(e.iloc[-1]),"CAGR":float((e.iloc[-1]/initial)**(1/years)-1),
      "max_drawdown":float(dd.min()),"max_dd_peak":str(peak.date()),"max_dd_trough":str(trough.date()),
      "annualized_volatility":float(sd*np.sqrt(252)),"Sharpe_rf0":float(r.iloc[1:].mean()/sd*np.sqrt(252)),
      "CNN_overlap_start":"2021-02-01","CNN_overlap_sessions":len(overlap_returns),
      "CNN_overlap_exact_prior_session_coverage":float(daily_fg.loc[daily_fg.index>=pd.Timestamp("2021-02-01"),"obs_is_prev_session"].mean()),
      "CNN_overlap_ending_multiple":float(overlap_growth.iloc[-1]),
      "CNN_overlap_CAGR":float(overlap_growth.iloc[-1]**(1/overlap_years)-1),
      "CNN_overlap_max_drawdown":float(overlap_dd),
      "CNN_overlap_annualized_volatility":float(overlap_sd*np.sqrt(252)),
      "CNN_overlap_Sharpe_rf0":float(overlap_returns.mean()/overlap_sd*np.sqrt(252)),
      "one_way_turnover_dollars":float(total_turnover),"fees_dollars":float(fees),
      "allocation_state_changes":state_changes,"early_entries":entries,"buffered_reversal_exits":stops,
      "sentiment_assisted_entry_signals":assisted,"unconfirmed_entry_signals":blocked,"early_entry_sessions":early_days,
      "average_SPY_weight":float(d.SPY_weight.mean()),"average_QQQ_weight":float(d.QQQ_weight.mean()),
      "average_defensive_weight":float((d.IEF_weight+d.XLP_weight).mean())}
    ev=[]
    for name,p,t in EVENTS:
        p=pd.Timestamp(p);t=pd.Timestamp(t)
        if p in e.index and t in e.index:
            z=e.loc[p:t]
            ev.append({"model":model,"sentiment_assist":sentiment_assist,"event":name,
              "peak_to_trough_return":float(e.loc[t]/e.loc[p]-1),
              "worst_drawdown_in_window":float((z/z.cummax()-1).min())})
    return result,d.reset_index(),pd.DataFrame(trades),pd.DataFrame(ev)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--prices",required=True);ap.add_argument("--sentiment",required=True)
    ap.add_argument("--start",default="2011-01-03");ap.add_argument("--end",default="2026-12-14")
    ap.add_argument("--out",default="cnn_fear_greed_assist_output")
    a=ap.parse_args();out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    raw,close,opn,close_all,daily_fg,fg=load_inputs(a.prices,a.sentiment,a.start,a.end)
    rawclose=raw.pivot(index="date",columns="ticker",values="close").reindex(close.index)[TICKERS].astype(float)
    rawopen=raw.pivot(index="date",columns="ticker",values="open").reindex(close.index)[TICKERS].astype(float)
    
    base,qqq,monthly,ratio_change,rs_spy,rs_qqq=monthly_signals(close_all,a.start,a.end)
    results=[];dailies=[];trades=[];events=[]
    for model in ["A","B"]:
        for gate in [False,True]:
            s,d,tr,ev=simulate(close,opn,rawclose,rawopen,daily_fg,base,qqq,model,gate,a.start,a.end)
            results.append(s);dailies.append(d);trades.append(tr.assign(model=model,sentiment_assist=gate));events.append(ev)
    summary=pd.DataFrame(results)
    summary.to_csv(out/"summary.csv",index=False)
    pd.concat(dailies,ignore_index=True).to_csv(out/"daily_equity_and_states.csv",index=False)
    pd.concat(trades,ignore_index=True).to_csv(out/"state_changes.csv",index=False)
    pd.concat(events,ignore_index=True).to_csv(out/"correction_windows.csv",index=False)
    daily_fg.to_csv(out/"fear_greed_asof.csv")
    pd.DataFrame({"month":monthly.index.astype(str),"SPY_XLU_ratio":(monthly.SPY/monthly.XLU).values,
      "ratio_10m_change":ratio_change.values,"SPY_RSI14":rs_spy.values,"QQQ_RSI14":rs_qqq.values,
      "QQQ_leads_SPY":rs_qqq.gt(rs_spy).fillna(False).values}).to_csv(out/"monthly_signal_inputs.csv",index=False)
    meta={"hypothesis":"The mandatory 4% rebound remains; prior-session CNN Fear & Greed <=25 may substitute for declining realized volatility as early-entry confirmation. Existing 1% buffered reversal remains unchanged.",
      "models":"Client-ready Candidate A and B; A is SPY/XLU 10-month relative strength; B adds QQQ 14-month monthly Wilder RSI leadership during risk-on.",
      "early_entry":"4% rebound from running low; 50% SPY plus 50% saved pre-entry allocation; exit if raw SPY close falls below 99% of the actual raw entry-session open; restore saved allocation next session; rearm only after a fresh lower close.",
      "volatility_gate":"20-session annualized realized volatility lower than its value three sessions earlier.",
      "sentiment_confirmation":"Prior-session CNN Fear & Greed <=25 may substitute for the declining-volatility gate after a 4% rebound; 1% reversal unchanged. Active only from 2021-02-01.",
      "execution":"Close-based signal, next XNYS session open; adjusted-open proxy; adjusted-close valuation includes distributions.",
      "cost":"5 basis points per traded side; $100,000 initial capital.",
      "known_limitations":["Preliminary screening uses adjusted-open/adjusted-close proxy, not explicit issuer cashflow accounting.",
      "CNN Fear & Greed archive is third-party assembled: CNN-era values begin 2021-02-01; pre-2021 rows are not used by the gate. The CNN endpoint is not an official documented API.",
      "No threshold sweep or rule optimization was performed.",
      "This test does not change either frozen candidate."],
      "inputs":{"price_sha256":hashlib.sha256(Path(a.prices).read_bytes()).hexdigest(),
      "sentiment_sha256":hashlib.sha256(Path(a.sentiment).read_bytes()).hexdigest(),"sentiment_source_commit":"2e6bcba4cb7f7fd7d57c1f47738c68c1b80b67f2","sentiment_last_obs":str(fg.obs_date.max().date()),"sentiment_last_available":str(fg.available_date.max().date()),"sentiment_latest":float(fg.sort_values("available_date").score.iloc[-1]),"data_through":str(close.index[-1].date())}}
    (out/"methodology.json").write_text(json.dumps(meta,indent=2))
    print(summary.to_string(index=False))
    print(json.dumps(meta["inputs"],indent=2))
if __name__=="__main__":main()
