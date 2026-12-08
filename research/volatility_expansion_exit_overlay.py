#!/usr/bin/env python3
"""Test a predeclared weekly VIX expansion exit overlay on frozen Candidate A."""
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

def read_vix(path,kind):
    d=pd.read_csv(path)
    if kind=="cboe":
        cols={c.lower().strip():c for c in d.columns}
        date_col=next((cols[x] for x in ["date","observation_date"] if x in cols),None)
        close_col=next((cols[x] for x in ["close","vix close","vixcls"] if x in cols),None)
    else:
        cols={c.lower().strip():c for c in d.columns}
        date_col=next((cols[x] for x in ["observation_date","date"] if x in cols),None)
        close_col=next((cols[x] for x in ["vixcls","close"] if x in cols),None)
    if not date_col or not close_col: raise RuntimeError(f"Unrecognized {kind} VIX columns: {list(d.columns)}")
    out=pd.DataFrame({"date":pd.to_datetime(d[date_col],errors="coerce"),
                      "close":pd.to_numeric(d[close_col],errors="coerce")}).dropna()
    out=out.sort_values("date")
    if out.date.duplicated().any(): raise RuntimeError(f"Duplicate {kind} VIX dates")
    if (out.close<=0).any(): raise RuntimeError(f"Nonpositive {kind} VIX close")
    return out.set_index("date").close.astype(float)

def make_weekly(vix):
    # Use the actual last observed session date in each W-FRI week, not the Friday label.
    z=vix.rename("vix").to_frame()
    w=z.groupby(pd.Grouper(freq="W-FRI")).tail(1).copy()
    w["vix_3w_change"]=w.vix/w.vix.shift(3)-1
    w["vix_sma20w"]=w.vix.rolling(20,min_periods=20).mean()
    w["vix_pct_above_20w_sma"]=w.vix/w.vix_sma20w-1
    w["acute_week"]=(w.vix>=30.0)|(w.vix_pct_above_20w_sma>=0.50)
    w["acute_spike_8w"]=w.acute_week.rolling(8,min_periods=8).max().astype("boolean").fillna(False).astype(bool)
    w["vix_down_two_weeks"]=(w.vix<w.vix.shift(1))&(w.vix.shift(1)<w.vix.shift(2))
    w["primary_vix_trigger"]=(w.vix_3w_change>0.25)&(w.vix>=18.0)
    return w

def portfolio(close,opn,base,trigger,feature_vals,start,end,bps,overlay):
    dates=close[TICKERS].dropna().index.intersection(opn[TICKERS].dropna().index)
    dates=dates[(dates>=pd.Timestamp(start))&(dates<=pd.Timestamp(end))]
    if len(dates)<300: raise RuntimeError(f"Insufficient common sessions: {len(dates)}")
    w={"SPY":1.0,"IEF":0.0,"XLP":0.0}; latched=False; wealth=100000.0
    rets=[0.0]; equity=[wealth]; weights=[w.copy()]
    turnover_total=0.0; changes=0; cost_dollars=0.0; decisions=[]
    for i in range(1,len(dates)):
        dt,prev=dates[i],dates[i-1]; target=w.copy()
        if dt.to_period("M")!=prev.to_period("M"):
            p=prev.to_period("M"); b=base.get(p,np.nan); trig=bool(trigger.get(p,False)); vals=feature_vals.get(p,{})
            why="hold"
            if pd.notna(b):
                if not bool(b):
                    target=DEF.copy(); latched=False; why="Candidate A defensive"
                elif overlay and latched:
                    target=DEF.copy(); why="overlay latched; Candidate A remains risk-on"
                elif overlay and trig:
                    target=DEF.copy(); latched=True; why="VIX 3-week expansion exit trigger"
                else:
                    target={"SPY":1.0,"IEF":0.0,"XLP":0.0}; why="Candidate A risk-on"
            if overlay:
                decisions.append({"signal_month":str(p),"execution_date":str(dt.date()),
                  "candidate_a_risk_on":None if pd.isna(b) else bool(b),
                  "prior_month_end_weekly_vix":vals.get("vix"),
                  "prior_month_end_vix_3w_change":vals.get("vix_3w_change"),
                  "prior_month_end_vix_pct_above_20w_sma":vals.get("vix_pct_above_20w_sma"),
                  "primary_vix_trigger":trig,"acute_spike_8w":vals.get("acute_spike_8w"),
                  "latched":latched,"decision":why,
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
    label="Candidate A + VIX expansion exit overlay" if overlay else "Frozen Leading Candidate A control"
    s={"strategy":label,"overlay_enabled":overlay,"vix_trigger":"weekly 3-week change >25% and weekly VIX close >=18" if overlay else None,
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
       "overlay_trigger_exits":sum(x["decision"]=="VIX 3-week expansion exit trigger" for x in decisions) if overlay else 0,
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
    features=[("Weekly VIX close","vix","higher"),("VIX 3-week change","vix_3w_change","higher"),
              ("VIX % above 20-week SMA","vix_pct_above_20w_sma","higher")]
    metrics=[]
    for label,col,direction in features:
        for kind,ev,ctrl,alt in [("exit",exits,exit_controls,"greater"),("entry",entries,entry_controls,"less")]:
            a=ev[col].dropna(); c=ctrl[col].dropna(); test=mannwhitneyu(a,c,alternative=alt)
            auc=(test.statistic/(len(a)*len(c))) if kind=="exit" else (1-test.statistic/(len(a)*len(c)))
            metrics.append({"feature":label,"transition":kind,"event_n":len(a),"control_n":len(c),
              "event_median":float(a.median()),"control_median":float(c.median()),
              "event_mean":float(a.mean()),"control_mean":float(c.mean()),"auc":float(auc),
              "unadjusted_mann_whitney_p":float(test.pvalue)})
    binary=[("Primary VIX trigger: 3-week rise >25% and close >=18","primary_vix_trigger","exit"),
            ("Acute VIX spike within prior 8 weeks","acute_spike_8w","exit"),
            ("VIX declined two consecutive weeks","vix_down_two_weeks","entry")]
    for label,col,kind in binary:
        ev,ctrl=(exits,exit_controls) if kind=="exit" else (entries,entry_controls)
        a=ev[col].fillna(False).astype(bool); c=ctrl[col].fillna(False).astype(bool)
        tab=[[int(a.sum()),int((~a).sum())],[int(c.sum()),int((~c).sum())]]
        odds,p=fisher_exact(tab,alternative="greater")
        metrics.append({"feature":label,"transition":kind,"event_n":len(a),"control_n":len(c),
          "event_median":float(a.mean()),"control_median":float(c.mean()),
          "event_mean":float(a.mean()),"control_mean":float(c.mean()),"auc":None,
          "unadjusted_mann_whitney_p":None,"event_flag_count":int(a.sum()),"control_flag_count":int(c.sum()),
          "precision":float(a.sum()/(a.sum()+c.sum())) if a.sum()+c.sum() else None,
          "recall":float(a.mean()),"false_positive_rate":float(c.mean()),
          "fisher_exact_odds_ratio":float(odds),"unadjusted_fisher_p":float(p)})
    cols=["month","feature_date","previous_state","base_risk_on","vix","vix_3w_change",
          "vix_pct_above_20w_sma","primary_vix_trigger","acute_spike_8w","vix_down_two_weeks"]
    out=[]
    for kind,part in [("risk_on_to_defensive",exits),("defensive_to_risk_on",entries)]:
        for _,r in part.iterrows():
            z={c:r[c] for c in cols if c in r}; z["transition_type"]=kind; out.append(z)
    return pd.DataFrame(metrics),pd.DataFrame(out),{"exit_events":len(exits),"exit_controls":len(exit_controls),
      "entry_events":len(entries),"entry_controls":len(entry_controls)}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--prices",required=True); ap.add_argument("--vix-cboe",required=True); ap.add_argument("--vix-fred",required=True)
    ap.add_argument("--start",default="2007-01-01"); ap.add_argument("--end",default="2026-12-03")
    ap.add_argument("--cost-bps",type=float,default=5.0); ap.add_argument("--out",default="vix_expansion_output")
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
    cboe=read_vix(a.vix_cboe,"cboe"); fred=read_vix(a.vix_fred,"fred")
    cboe_history=cboe[(cboe.index>=pd.Timestamp("1995-01-01"))&(cboe.index<=end)]
    fred_overlap=pd.concat([cboe.rename("cboe"),fred.rename("fred")],axis=1).dropna()
    if len(fred_overlap)<0.995*len(cboe_history): raise RuntimeError(f"FRED/CBOE overlap too small: {len(fred_overlap)}/{len(cboe_history)}")
    absdiff=(fred_overlap.cboe-fred_overlap.fred).abs()
    if absdiff.max()>0.05: raise RuntimeError(f"FRED/CBOE discrepancy exceeds 0.05 VIX points: {absdiff.max()}")
    # Use the actual SPY trading-session dates from the canonical Parquet as the
    # historical calendar. exchange_calendars' bundled XNYS schedule starts in 2006,
    # which is too short for our indicator warmup; the SPY series supplies 2005+ sessions.
    spy_calendar=pd.DatetimeIndex(raw.loc[raw.ticker=="SPY","date"].sort_values())
    cboe_feature_history=cboe_history[cboe_history.index>=pd.Timestamp(warm)]
    non_spy=cboe_feature_history.index.difference(spy_calendar)
    vix=cboe_feature_history.reindex(spy_calendar).dropna()
    vix_test=vix[(vix.index>=start)&(vix.index<=end)]
    missing=expected.difference(vix_test.index)
    if len(missing): raise RuntimeError(f"CBOE VIX missing XNYS sessions: {list(missing[:5])}")
    weekly=make_weekly(vix)
    weekly.to_csv(os.path.join(a.out,"vix_weekly.csv"),index_label="week_last_session")
    vix.to_csv(os.path.join(a.out,"vix_daily_cboe.csv"),index_label="date")
    fred_overlap.to_csv(os.path.join(a.out,"vix_cboe_fred_crosscheck.csv"),index_label="date")
    raw["adj_open"]=raw.open*raw.adj_close/raw.close
    close=raw.pivot(index="date",columns="ticker",values="adj_close")
    opn=raw.pivot(index="date",columns="ticker",values="adj_open")
    monthly=close[["SPY","XLU"]].resample("ME").last().dropna()
    ratio=monthly.SPY/monthly.XLU
    ins=ratio[ratio.index>=start]; mom=ins/ins.shift(10)-1
    base=mom.gt(0).where(mom.notna()); bmap=dict(zip(base.index.to_period("M"),base))
    # For each month-end M, use the last actual weekly VIX observation on or before M-1.
    monthrows=[]
    for month in ratio.index:
        feature_date=month-pd.offsets.MonthEnd(1)
        eligible=weekly.loc[weekly.index<=feature_date]
        if eligible.empty: continue
        z=eligible.iloc[-1]
        monthrows.append({"month":month,"feature_date":z.name,
          **{c:z[c] for c in ["vix","vix_3w_change","vix_pct_above_20w_sma","primary_vix_trigger","acute_spike_8w","vix_down_two_weeks"]}})
    vf=pd.DataFrame(monthrows)
    sig=pd.DataFrame({"month":ratio.index,"SPY_XLU_ratio":ratio.values,"base_risk_on":base.reindex(ratio.index).values})
    sig=sig.merge(vf,on="month",how="left")
    sig=sig[sig.month<=end].copy()
    metrics,eventdata,eventcounts=event_study(sig)
    metrics.to_csv(os.path.join(a.out,"event_study_metrics.csv"),index=False)
    eventdata.to_csv(os.path.join(a.out,"event_study_events.csv"),index=False)
    trigger=dict(zip(sig.month.dt.to_period("M"),sig.primary_vix_trigger.fillna(False)))
    feature_vals={}
    for _,r in sig.iterrows():
        feature_vals[r.month.to_period("M")]={k:r[k] for k in ["vix","vix_3w_change","vix_pct_above_20w_sma","acute_spike_8w"]}
    summaries=[]; dailies=[]; equities={}; decisions=None
    for overlay in (False,True):
        s,d,e,dd=portfolio(close,opn,bmap,trigger,feature_vals,a.start,a.end,a.cost_bps,overlay)
        summaries.append(s); dailies.append(d); equities[s["strategy"]]=e
        if overlay: decisions=dd
    pd.DataFrame(summaries).to_csv(os.path.join(a.out,"summary.csv"),index=False)
    pd.concat(dailies,ignore_index=True).to_csv(os.path.join(a.out,"daily_equity.csv"),index=False)
    decisions.to_csv(os.path.join(a.out,"monthly_decisions.csv"),index=False)
    ev=[]
    for name,p,t in EVENTS:
        p,t=pd.Timestamp(p),pd.Timestamp(t)
        for label,e in equities.items():
            if p in e.index and t in e.index:
                z=e.loc[p:t]; ev.append({"event":name,"peak_date":str(p.date()),"trough_date":str(t.date()),
                  "strategy":label,"peak_to_trough_return":float(e.loc[t]/e.loc[p]-1),
                  "worst_drawdown_within_window":float((z/z.cummax()-1).min())})
    pd.DataFrame(ev).to_csv(os.path.join(a.out,"event_windows.csv"),index=False)
    hashes_in={k:hashlib.sha256(Path(v).read_bytes()).hexdigest() for k,v in
      {"prices":a.prices,"vix_cboe":a.vix_cboe,"vix_fred":a.vix_fred}.items()}
    meta={"repository_commit":a.repository_commit,"input_sha256":hashes_in,
      "start":a.start,"end":a.end,"sessions":len(expected),"vix_source_primary":"CBOE VIX_History.csv",
      "vix_crosscheck_secondary":"FRED VIXCLS","crosscheck_overlap_rows":len(fred_overlap),
      "crosscheck_abs_diff_max":float(absdiff.max()),"crosscheck_abs_diff_median":float(absdiff.median()),
      "crosscheck_rows_diff_gt_0_01":int((absdiff>0.01).sum()),"cboe_missing_xnys_sessions":int(len(missing)),"cboe_non_spy_rows_dropped":int(len(non_spy)),"cboe_non_spy_sample_dates":[str(x.date()) for x in non_spy[:10]],
      "event_counts":eventcounts,
      "baseline_signal":"Frozen Candidate A: completed month-end SPY adjusted close / XLU adjusted close versus 10 completed months earlier; >0 = risk-on, otherwise 75% IEF / 25% XLP.",
      "primary_overlay":"At signal month M, latest actual weekly VIX observation on or before prior completed month-end M-1; VIX 3-week percent increase >25% and weekly close >=18; exit only if Candidate A risk-on.",
      "diagnostics":"Weekly VIX close, 3-week change, percent above 20-week SMA, acute spike (weekly close >=30 or >=50% above 20-week SMA within prior 8 weeks), and two consecutive weekly declines.",
      "latch":"No reentry authority. Remain defensive while Candidate A remains risk-on; Candidate A's own defensive month clears latch; later Candidate A risk-on signal reenters.",
      "execution":"Next common XNYS open; adjusted_open=raw_open*adj_close/raw_close.",
      "cost":"5 bps per traded side; $100,000 initial capital.",
      "accounting_caveat":"Adjusted-open proxy, not explicit issuer-distribution cashflow accounting.",
      "previous_control_reference":886913.76,"control_reproduction_difference":float(summaries[0]["ending_value_100k"]-886913.76)}
    Path(os.path.join(a.out,"methodology.json")).write_text(json.dumps(meta,indent=2))
    out_hash={}
    for f in ["summary.csv","daily_equity.csv","monthly_decisions.csv","event_windows.csv","event_study_metrics.csv","event_study_events.csv","vix_weekly.csv","vix_daily_cboe.csv","vix_cboe_fred_crosscheck.csv","methodology.json"]:
        bb=Path(a.out,f).read_bytes(); out_hash[f]={"bytes":len(bb),"sha256":hashlib.sha256(bb).hexdigest()}
    Path(os.path.join(a.out,"output_hashes.json")).write_text(json.dumps(out_hash,indent=2))
    print("VIX cross-check rows:",len(fred_overlap),"max abs diff:",float(absdiff.max()),"median abs diff:",float(absdiff.median()),"CBOE non-SPY rows dropped after warmup:",len(non_spy))
    print("Event study counts:",eventcounts); print(metrics.to_string(index=False)); print(pd.DataFrame(summaries).to_string(index=False))
    print("XNYS sessions validated:",len(expected))
    if abs(summaries[0]["ending_value_100k"]-886913.76)>2:
        print("WARNING: current canonical archive does not reproduce previous Candidate A control within $2; investigate data snapshot before interpreting overlay.")
if __name__=="__main__": main()
