#!/usr/bin/env python3
"""Test a predeclared 200-day breadth exit overlay on frozen Leading Candidate A."""
import argparse, hashlib, json, os
from datetime import datetime, timezone
from pathlib import Path
import duckdb, numpy as np, pandas as pd
from scipy.stats import mannwhitneyu, fisher_exact
import exchange_calendars as xc

TICKERS=["SPY","XLU","QQQ","IEF","XLP"]
DEF={"SPY":0.0,"IEF":0.75,"XLP":0.25}
EVENTS=[
("Great Recession","2007-10-09","2009-03-09"),("2015 correction","2015-05-21","2015-08-25"),
("2015-16 correction","2015-11-03","2016-02-11"),("2018 volatility shock","2018-01-26","2018-02-08"),
("2018 Q4 decline","2018-09-20","2018-12-24"),("COVID decline","2020-02-19","2020-03-23"),
("2022 bear market","2022-01-03","2022-10-12"),("2023 correction","2023-07-31","2023-10-27"),
("2025 correction","2025-02-19","2025-04-08"),("2026 correction 1","2026-01-27","2026-03-30"),
("2026 correction 2","2026-10-06","2026-11-20")]
FEATURES=[
("50-day breadth level","pct_above_50d","lower"),
("200-day breadth level","pct_above_200d","lower"),
("50-day breadth 4-week change","breadth50_4w_chg","lower"),
("200-day breadth 4-week change","breadth200_4w_chg","lower")]

def portfolio(close,opn,base,trigger,start,end,bps,overlay):
    dates=close[TICKERS].dropna().index.intersection(opn[TICKERS].dropna().index)
    dates=dates[(dates>=pd.Timestamp(start))&(dates<=pd.Timestamp(end))]
    if len(dates)<300: raise RuntimeError(f"Insufficient common sessions: {len(dates)}")
    w={"SPY":1.0,"IEF":0.0,"XLP":0.0}; latched=False; wealth=100000.0
    rets=[0.0]; equity=[wealth]; weights=[w.copy()]
    turnover_total=0.0; changes=0; cost_dollars=0.0; decisions=[]
    for i in range(1,len(dates)):
        dt,prev=dates[i],dates[i-1]; target=w.copy()
        if dt.to_period("M")!=prev.to_period("M"):
            p=prev.to_period("M"); b=base.get(p,np.nan); trig=bool(trigger.get(p,False)); breadth=trigger.get(("value",p),np.nan)
            why="hold"
            if pd.notna(b):
                if not bool(b):
                    target=DEF.copy(); latched=False; why="Candidate A defensive"
                elif overlay and latched:
                    target=DEF.copy(); why="overlay latched; Candidate A remains risk-on"
                elif overlay and trig:
                    target=DEF.copy(); latched=True; why="200-day breadth below 50% exit trigger"
                else:
                    target={"SPY":1.0,"IEF":0.0,"XLP":0.0}; why="Candidate A risk-on"
            if overlay:
                decisions.append({"signal_month":str(p),"execution_date":str(dt.date()),
                  "candidate_a_risk_on":None if pd.isna(b) else bool(b),
                  "prior_month_end_pct_above_200d":None if pd.isna(breadth) else float(breadth),
                  "breadth_below_50pct":trig,"latched":latched,"decision":why,
                  "SPY_weight":target["SPY"],"IEF_weight":target["IEF"],"XLP_weight":target["XLP"]})
        tr=sum(abs(target[k]-w[k]) for k in w)
        if tr>1e-12: changes+=1
        turnover_total+=tr; cost=tr*bps/10000.0; cost_dollars+=wealth*cost
        gap=sum(w[k]*(opn.loc[dt,k]/close.loc[prev,k]-1) for k in w)
        intra=sum(target[k]*(close.loc[dt,k]/opn.loc[dt,k]-1) for k in target)
        dayret=(1+gap)*(1-cost)*(1+intra)-1; wealth*=1+dayret
        rets.append(dayret); equity.append(wealth); weights.append(target.copy()); w=target
    idx=pd.DatetimeIndex(dates); r=pd.Series(rets,index=idx); e=pd.Series(equity,index=idx)
    sd=r.iloc[1:].std(ddof=1); years=(idx[-1]-idx[0]).days/365.25
    label="Candidate A + 200-day breadth exit overlay" if overlay else "Frozen Leading Candidate A control"
    s={"strategy":label,"overlay_enabled":overlay,"exit_threshold_pct_above_200d":50.0 if overlay else None,
       "cost_bps_per_traded_side":bps,"start":str(idx[0].date()),"end":str(idx[-1].date()),"observations":len(idx),
       "ending_value_100k":float(e.iloc[-1]),"CAGR":float((e.iloc[-1]/100000.0)**(1/years)-1),
       "max_drawdown":float((e/e.cummax()-1).min()),"annualized_volatility":float(sd*np.sqrt(252)),
       "Sharpe_rf0":float(r.iloc[1:].mean()/sd*np.sqrt(252)) if sd else np.nan,
       "one_way_turnover":float(turnover_total),"allocation_changes":changes,
       "estimated_transaction_cost_dollars":float(cost_dollars),
       "average_SPY_weight":float(np.mean([x["SPY"] for x in weights])),
       "average_IEF_weight":float(np.mean([x["IEF"] for x in weights])),
       "average_XLP_weight":float(np.mean([x["XLP"] for x in weights])),
       "defensive_sessions":int(sum(x["SPY"]==0 for x in weights)),
       "overlay_trigger_exits":sum(x["decision"]=="200-day breadth below 50% exit trigger" for x in decisions) if overlay else 0,
       "overlay_latched_months":sum(x["decision"]=="overlay latched; Candidate A remains risk-on" for x in decisions) if overlay else 0}
    d=pd.DataFrame({"date":idx,"strategy":label,"daily_return":r.values,"equity":e.values})
    for k in w: d[k+"_weight"]=[x[k] for x in weights]
    return s,d,e,pd.DataFrame(decisions)

def event_study(sig):
    valid=sig.dropna(subset=["base_risk_on"]).copy().sort_values("month")
    valid["previous_state"]=valid.base_risk_on.shift(1)
    exits=valid[(valid.previous_state==1)&(valid.base_risk_on==0)].copy()
    entries=valid[(valid.previous_state==0)&(valid.base_risk_on==1)].copy()
    exit_controls=valid[(valid.previous_state==1)&(valid.base_risk_on==1)].copy()
    entry_controls=valid[(valid.previous_state==0)&(valid.base_risk_on==0)].copy()
    metrics=[]
    for label,col,direction in FEATURES:
        for kind,ev,ctrl,alt in [("exit",exits,exit_controls,"less"),("entry",entries,entry_controls,"greater")]:
            a=ev[col].dropna(); c=ctrl[col].dropna(); test=mannwhitneyu(a,c,alternative=alt)
            auc=(1-test.statistic/(len(a)*len(c))) if kind=="exit" else (test.statistic/(len(a)*len(c)))
            metrics.append({"feature":label,"transition":kind,"event_n":len(a),"control_n":len(c),
              "event_median":float(a.median()),"control_median":float(c.median()),
              "event_mean":float(a.mean()),"control_mean":float(c.mean()),"auc":float(auc),
              "unadjusted_mann_whitney_p":float(test.pvalue)})
    binary=[
      ("200-day breadth below 50%","breadth_below_50pct","exit"),
      ("200-day breadth above 50%","breadth_above_50pct","entry"),
      ("200-day washout below 25% in prior 8 weeks","washout_below25_8w","exit"),
      ("200-day washout then recovered above 25%","washout_rebound_above25_8w","entry")]
    for label,col,kind in binary:
        ev,ctrl=(exits,exit_controls) if kind=="exit" else (entries,entry_controls)
        a=ev[col].fillna(False).astype(bool); c=ctrl[col].fillna(False).astype(bool)
        table=[[int(a.sum()),int((~a).sum())],[int(c.sum()),int((~c).sum())]]
        odds,p=fisher_exact(table,alternative="greater")
        metrics.append({"feature":label,"transition":kind,"event_n":len(a),"control_n":len(c),
          "event_median":float(a.mean()),"control_median":float(c.mean()),
          "event_mean":float(a.mean()),"control_mean":float(c.mean()),
          "auc":None,"unadjusted_mann_whitney_p":None,"event_flag_count":int(a.sum()),
          "control_flag_count":int(c.sum()),"precision":float(a.sum()/(a.sum()+c.sum())) if a.sum()+c.sum() else None,
          "recall":float(a.mean()),"false_positive_rate":float(c.mean()),
          "fisher_exact_odds_ratio":float(odds),"unadjusted_fisher_p":float(p)})
    cols=["month","feature_month","previous_state","base_risk_on","pct_above_50d","pct_above_200d",
          "breadth50_4w_chg","breadth200_4w_chg","breadth_below_50pct","washout_below25_8w",
          "washout_rebound_above25_8w"]
    event_rows=[]
    for kind,part in [("risk_on_to_defensive",exits),("defensive_to_risk_on",entries)]:
        for _,r in part.iterrows():
            z={c:r[c] for c in cols if c in r}; z["transition_type"]=kind; event_rows.append(z)
    return pd.DataFrame(metrics),pd.DataFrame(event_rows),{"exit_events":len(exits),"exit_controls":len(exit_controls),
      "entry_events":len(entries),"entry_controls":len(entry_controls)}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--prices",required=True); ap.add_argument("--breadth",required=True)
    ap.add_argument("--start",default="2007-01-01"); ap.add_argument("--end",default="2026-12-03")
    ap.add_argument("--cost-bps",type=float,default=5.0); ap.add_argument("--out",default="breadth_200d_output")
    ap.add_argument("--repository-commit",default="unknown")
    a=ap.parse_args()
    if abs(a.cost_bps-5.0)>1e-12: raise ValueError("Frozen testing protocol requires 5 bps per traded side")
    os.makedirs(a.out,exist_ok=True); start=pd.Timestamp(a.start); end=pd.Timestamp(a.end)
    warm=(start-pd.DateOffset(years=2)).date()
    con=duckdb.connect()
    pth=Path(a.prices).resolve().as_posix().replace("'","''")
    raw=con.execute(f"""SELECT CAST(date AS DATE) date,ticker,open,close,adj_close,source
      FROM read_parquet('{pth}') WHERE ticker IN ('SPY','XLU','QQQ','IEF','XLP')
      AND date>=DATE '{warm}' AND date<=DATE '{end.date()}' ORDER BY date,ticker""").df()
    raw["date"]=pd.to_datetime(raw.date)
    if raw.empty or raw.duplicated(["date","ticker"]).any(): raise RuntimeError("Empty/duplicate price data")
    if raw[["open","close","adj_close"]].isna().any().any() or (raw[["open","close","adj_close"]]<=0).any().any():
        raise RuntimeError("Null or nonpositive required price")
    if set(raw.ticker.unique())!=set(TICKERS): raise RuntimeError("Required ticker set mismatch")
    expected=pd.DatetimeIndex(xc.get_calendar("XNYS").sessions_in_range(start,end)).tz_localize(None)
    for t in TICKERS:
        obs=pd.DatetimeIndex(raw.loc[(raw.ticker==t)&(raw.date>=start)&(raw.date<=end),"date"].sort_values())
        if len(expected.difference(obs)) or len(obs.difference(expected)): raise RuntimeError(f"{t} XNYS mismatch")
    raw["adj_open"]=raw.open*raw.adj_close/raw.close
    close=raw.pivot(index="date",columns="ticker",values="adj_close")
    opn=raw.pivot(index="date",columns="ticker",values="adj_open")
    br=pd.read_csv(a.breadth,parse_dates=["date"])
    br=br[(br.date>=start)&(br.date<=end)].sort_values("date").copy()
    if br.date.duplicated().any() or len(br)!=len(expected): raise RuntimeError("Breadth calendar mismatch")
    if not (br.calendar_verified & (br.membership_mode=="point-in-time") & br.coverage_50d_flag & br.coverage_200d_flag).all():
        raise RuntimeError("Breadth coverage/membership validation failed")
    if br.pct_above_50d.isna().any() or br.pct_above_200d.isna().any(): raise RuntimeError("Missing breadth values")
    br=br.set_index("date")
    br["breadth50_4w_chg"]=br.pct_above_50d-br.pct_above_50d.shift(20)
    br["breadth200_4w_chg"]=br.pct_above_200d-br.pct_above_200d.shift(20)
    br["breadth200_min_8w"]=br.pct_above_200d.rolling(40,min_periods=40).min()
    br["washout_below25_8w"]=br.breadth200_min_8w<25.0
    br["washout_rebound_above25_8w"]=br.washout_below25_8w & (br.pct_above_200d>25.0)
    bmonth=br.resample("ME").last()
    monthly=close[["SPY","XLU"]].resample("ME").last().dropna()
    ratio=monthly.SPY/monthly.XLU
    ins=ratio[ratio.index>=start]; base=(ins/ins.shift(10)-1).gt(0).where((ins/ins.shift(10)-1).notna())
    bmap=dict(zip(base.index.to_period("M"),base))
    fcols=["pct_above_50d","pct_above_200d","breadth50_4w_chg","breadth200_4w_chg",
           "washout_below25_8w","washout_rebound_above25_8w","breadth200_min_8w"]
    fmap=bmonth[fcols].copy(); fmap.index=fmap.index.to_period("M")
    sig=pd.DataFrame({"month":ratio.index,"SPY_XLU_ratio":ratio.values,
                      "base_risk_on":base.reindex(ratio.index).values})
    sig["feature_month"]=sig.month-pd.offsets.MonthEnd(1)
    sig["feature_period"]=sig.feature_month.dt.to_period("M")
    for c in fcols: sig[c]=sig.feature_period.map(fmap[c])
    sig["breadth_below_50pct"]=sig.pct_above_200d<50.0
    sig["breadth_above_50pct"]=sig.pct_above_200d>50.0
    sig=sig[sig.month<=end].copy()
    metrics,eventdata,eventcounts=event_study(sig)
    metrics.to_csv(os.path.join(a.out,"event_study_metrics.csv"),index=False)
    eventdata.to_csv(os.path.join(a.out,"event_study_events.csv"),index=False)
    # The sole portfolio trigger is the predeclared, plain-language 50% breadth line.
    trig=dict(zip(sig.month.dt.to_period("M"),sig.breadth_below_50pct.fillna(False)))
    vals=dict(zip(sig.month.dt.to_period("M"),sig.pct_above_200d))
    trig.update({("value",k):v for k,v in vals.items()})
    summaries=[]; dailies=[]; equities={}; decisions=None
    for overlay in (False,True):
        s,d,e,dd=portfolio(close,opn,bmap,trig,a.start,a.end,a.cost_bps,overlay)
        summaries.append(s); dailies.append(d); equities[s["strategy"]]=e
        if overlay: decisions=dd
    pd.DataFrame(summaries).to_csv(os.path.join(a.out,"summary.csv"),index=False)
    pd.concat(dailies,ignore_index=True).to_csv(os.path.join(a.out,"daily_equity.csv"),index=False)
    decisions.to_csv(os.path.join(a.out,"monthly_decisions.csv"),index=False)
    ew=[]
    for name,p,t in EVENTS:
        p,t=pd.Timestamp(p),pd.Timestamp(t)
        for label,e in equities.items():
            if p in e.index and t in e.index:
                z=e.loc[p:t]; ew.append({"event":name,"peak_date":str(p.date()),"trough_date":str(t.date()),
                  "strategy":label,"peak_to_trough_return":float(e.loc[t]/e.loc[p]-1),
                  "worst_drawdown_within_window":float((z/z.cummax()-1).min())})
    pd.DataFrame(ew).to_csv(os.path.join(a.out,"event_windows.csv"),index=False)
    p_hash=hashlib.sha256(Path(a.prices).read_bytes()).hexdigest()
    b_hash=hashlib.sha256(Path(a.breadth).read_bytes()).hexdigest()
    meta={"repository_commit":a.repository_commit,"price_input":a.prices,"price_sha256":p_hash,
      "breadth_input":a.breadth,"breadth_sha256":b_hash,"tickers":TICKERS,"start":a.start,"end":a.end,
      "sessions":len(expected),"event_counts":eventcounts,
      "baseline_signal":"Completed month-end SPY adjusted close / XLU adjusted close versus 10 completed months earlier; >0 = risk-on, otherwise 75% IEF / 25% XLP.",
      "overlay_signal":"At signal month M, use prior completed month-end M-1 percentage of point-in-time S&P 500 constituents above 200-day average. If below 50% and Candidate A is risk-on, exit to 75% IEF / 25% XLP at next common XNYS open.",
      "latch":"No reentry authority. Remain defensive while Candidate A remains risk-on; Candidate A's own defensive month clears the latch; later Candidate A risk-on signal reenters.",
      "diagnostics":"50d/200d levels, 20-session changes, and 40-session 200d washout/rebound evaluated descriptively. Only <50% above 200d is the portfolio trigger; no threshold sweep.",
      "execution":"Next common XNYS open; adjusted_open=raw_open*adj_close/raw_close.",
      "cost":"5 bps per traded side; $100,000 initial capital.",
      "accounting_caveat":"Adjusted-open proxy, not explicit issuer-distribution cashflow accounting.",
      "breadth_quality":"Point-in-time membership; SPY calendar; 50d/200d breadth coverage >=95% on every session; volume coverage not required for this test.",
      "previous_control_reference":886913.76,
      "control_reproduction_difference":float(summaries[0]["ending_value_100k"]-886913.76)}
    Path(os.path.join(a.out,"methodology.json")).write_text(json.dumps(meta,indent=2))
    hashes={}
    for f in ["summary.csv","daily_equity.csv","monthly_decisions.csv","event_windows.csv","event_study_metrics.csv","event_study_events.csv","methodology.json"]:
        bb=Path(a.out,f).read_bytes(); hashes[f]={"bytes":len(bb),"sha256":hashlib.sha256(bb).hexdigest()}
    Path(os.path.join(a.out,"output_hashes.json")).write_text(json.dumps(hashes,indent=2))
    print("Event study counts:",eventcounts)
    print(metrics.to_string(index=False))
    print(pd.DataFrame(summaries).to_string(index=False))
    print("XNYS sessions validated:",len(expected))
    if abs(summaries[0]["ending_value_100k"]-886913.76)>2:
        print("WARNING: current canonical archive does not reproduce the previous control within $2; investigate data snapshot before interpreting the overlay.")
if __name__=="__main__": main()
