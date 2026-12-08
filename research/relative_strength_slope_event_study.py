#!/usr/bin/env python3
"""Event study of RSP/SPY 20- and 60-session relative-strength slope."""
import argparse, hashlib, json, os
from datetime import datetime, timezone
from pathlib import Path
import duckdb, numpy as np, pandas as pd
from scipy.stats import mannwhitneyu, fisher_exact, spearmanr
import exchange_calendars as xc

TICKERS=["SPY","XLU","QQQ","IEF","XLP","RSP"]
EVENTS=[
("Great Recession","2007-10-09","2009-03-09"),("2015 correction","2015-05-21","2015-08-25"),
("2015-16 correction","2015-11-03","2016-02-11"),("2018 volatility shock","2018-01-26","2018-02-08"),
("2018 Q4 decline","2018-09-20","2018-12-24"),("COVID decline","2020-02-19","2020-03-23"),
("2022 bear market","2022-01-03","2022-10-12"),("2023 correction","2023-07-31","2023-10-27"),
("2025 correction","2025-02-19","2025-04-08"),("2026 correction 1","2026-01-27","2026-03-30"),
("2026 correction 2","2026-10-06","2026-11-20")]

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--prices",required=True); ap.add_argument("--breadth-monthly",required=True)
    ap.add_argument("--start",default="2007-01-01"); ap.add_argument("--end",default="2026-12-03")
    ap.add_argument("--out",default="relative_strength_slope_output")
    ap.add_argument("--repository-commit",default="unknown")
    a=ap.parse_args()
    os.makedirs(a.out,exist_ok=True); start=pd.Timestamp(a.start); end=pd.Timestamp(a.end)
    warm=(start-pd.DateOffset(years=2)).date()
    con=duckdb.connect(); pth=Path(a.prices).resolve().as_posix().replace("'","''")
    raw=con.execute(f"""SELECT CAST(date AS DATE) date,ticker,open,close,adj_close,source
      FROM read_parquet('{pth}') WHERE ticker IN ('SPY','XLU','QQQ','IEF','XLP','RSP')
      AND date>=DATE '{warm}' AND date<=DATE '{end.date()}' ORDER BY date,ticker""").df()
    raw["date"]=pd.to_datetime(raw.date)
    if raw.empty or raw.duplicated(["date","ticker"]).any(): raise RuntimeError("Empty/duplicate price data")
    if raw[["open","close","adj_close"]].isna().any().any() or (raw[["open","close","adj_close"]]<=0).any().any():
        raise RuntimeError("Null or nonpositive required price")
    if set(raw.ticker.unique())!=set(TICKERS): raise RuntimeError("Required ticker set mismatch")
    expected=pd.DatetimeIndex(xc.get_calendar("XNYS").sessions_in_range(start,end)).tz_localize(None)
    for t in TICKERS:
        obs=pd.DatetimeIndex(raw.loc[(raw.ticker==t)&(raw.date>=start)&(raw.date<=end),"date"].sort_values())
        if len(expected.difference(obs)) or len(obs.difference(expected)):
            raise RuntimeError(f"{t} XNYS calendar mismatch")
    close=raw.pivot(index="date",columns="ticker",values="adj_close")
    rs=close.RSP/close.SPY
    rsdaily=pd.DataFrame({"rsp_spy_ratio":rs,
      "rs_20d":rs/rs.shift(20)-1,
      "rs_60d":rs/rs.shift(60)-1})
    rsdaily["persistent_deterioration"]=(rsdaily.rs_20d<0)&(rsdaily.rs_60d<0)
    rsdaily["persistent_improvement"]=(rsdaily.rs_20d>0)&(rsdaily.rs_60d>0)
    rsdaily["stabilizing"]=(rsdaily.rs_60d<0)&(rsdaily.rs_20d>=0)
    rsmonth=rsdaily.resample("ME").last()
    breadth=pd.read_csv(a.breadth_monthly,parse_dates=["date"])
    breadth["month_period"]=breadth.date.dt.to_period("M")
    if breadth.month_period.duplicated().any(): raise RuntimeError("Duplicate monthly breadth period")
    if not (breadth.membership_mode=="point-in-time").all(): raise RuntimeError("Breadth not point-in-time")
    if not (breadth.coverage_50d_flag & breadth.coverage_200d_flag & breadth.calendar_verified).all():
        raise RuntimeError("Monthly breadth coverage/calendar validation failed")
    bmap=breadth.set_index("month_period")
    monthly=close[["SPY","XLU"]].resample("ME").last().dropna()
    ratio=monthly.SPY/monthly.XLU
    ins=ratio[ratio.index>=start]; mom=ins/ins.shift(10)-1
    base=mom.gt(0).where(mom.notna())
    sig=pd.DataFrame({"month":ratio.index,"SPY_XLU_ratio":ratio.values,
                      "base_risk_on":base.reindex(ratio.index).values})
    sig["feature_month"]=sig.month-pd.offsets.MonthEnd(1)
    sig["feature_period"]=sig.feature_month.dt.to_period("M")
    fcols=["rs_20d","rs_60d","persistent_deterioration","persistent_improvement","stabilizing"]
    rmap=rsmonth.copy(); rmap.index=rmap.index.to_period("M")
    for c in fcols: sig[c]=sig.feature_period.map(rmap[c])
    for c in ["pct_above_50d","pct_above_200d","coverage_50d","coverage_200d"]:
        sig[c]=sig.feature_period.map(bmap[c])
    sig=sig[sig.month<=end].copy()
    valid=sig.dropna(subset=["base_risk_on"]).sort_values("month").copy()
    valid["previous_state"]=valid.base_risk_on.shift(1)
    exits=valid[(valid.previous_state==1)&(valid.base_risk_on==0)].copy()
    entries=valid[(valid.previous_state==0)&(valid.base_risk_on==1)].copy()
    exit_ctrl=valid[(valid.previous_state==1)&(valid.base_risk_on==1)].copy()
    entry_ctrl=valid[(valid.previous_state==0)&(valid.base_risk_on==0)].copy()
    if (len(exits),len(entries),len(exit_ctrl),len(entry_ctrl))!=(14,15,124,75):
        raise RuntimeError(f"Candidate A event sample mismatch: exits={len(exits)}, entries={len(entries)}, exit_ctrl={len(exit_ctrl)}, entry_ctrl={len(entry_ctrl)}")
    metrics=[]
    for label,col,exit_alt,entry_alt in [
      ("RSP/SPY 20-session change","rs_20d","less","greater"),
      ("RSP/SPY 60-session change","rs_60d","less","greater")]:
        for kind,ev,ctrl,alt in [("exit",exits,exit_ctrl,exit_alt),("entry",entries,entry_ctrl,entry_alt)]:
            x=ev[col].dropna(); y=ctrl[col].dropna(); test=mannwhitneyu(x,y,alternative=alt)
            auc=(1-test.statistic/(len(x)*len(y))) if kind=="exit" else test.statistic/(len(x)*len(y))
            metrics.append({"feature":label,"transition":kind,"event_n":len(x),"control_n":len(y),
              "event_median":float(x.median()),"control_median":float(y.median()),
              "event_mean":float(x.mean()),"control_mean":float(y.mean()),
              "auc":float(auc),"unadjusted_mann_whitney_p":float(test.pvalue)})
    for label,col,kind in [
      ("Persistent deterioration: 20d and 60d both negative","persistent_deterioration","exit"),
      ("Persistent improvement: 20d and 60d both positive","persistent_improvement","entry"),
      ("Stabilizing: 60d negative, 20d nonnegative","stabilizing","entry")]:
        ev,ctrl=(exits,exit_ctrl) if kind=="exit" else (entries,entry_ctrl)
        x=ev[col].fillna(False).astype(bool); y=ctrl[col].fillna(False).astype(bool)
        tab=[[int(x.sum()),int((~x).sum())],[int(y.sum()),int((~y).sum())]]
        odds,p=fisher_exact(tab,alternative="greater")
        metrics.append({"feature":label,"transition":kind,"event_n":len(x),"control_n":len(y),
          "event_median":float(x.mean()),"control_median":float(y.mean()),
          "event_mean":float(x.mean()),"control_mean":float(y.mean()),
          "auc":None,"unadjusted_mann_whitney_p":None,"event_flag_count":int(x.sum()),
          "control_flag_count":int(y.sum()),"precision":float(x.sum()/(x.sum()+y.sum())) if x.sum()+y.sum() else None,
          "recall":float(x.mean()),"false_positive_rate":float(y.mean()),
          "fisher_exact_odds_ratio":float(odds),"unadjusted_fisher_p":float(p)})
    metrics_df=pd.DataFrame(metrics)
    metrics_df.to_csv(os.path.join(a.out,"event_study_metrics.csv"),index=False)
    cols=["month","feature_month","previous_state","base_risk_on","rs_20d","rs_60d",
          "persistent_deterioration","persistent_improvement","stabilizing",
          "pct_above_50d","pct_above_200d"]
    rows=[]
    for kind,part in [("risk_on_to_defensive",exits),("defensive_to_risk_on",entries)]:
        for _,r in part.iterrows():
            z={c:r[c] for c in cols if c in r}; z["transition_type"]=kind; rows.append(z)
    pd.DataFrame(rows).to_csv(os.path.join(a.out,"event_study_events.csv"),index=False)
    valid_months=sig.dropna(subset=["rs_20d","rs_60d","pct_above_50d","pct_above_200d"]).copy()
    cor=[]
    for rscol in ["rs_20d","rs_60d"]:
        for bcol in ["pct_above_50d","pct_above_200d"]:
            x=valid_months[rscol]; y=valid_months[bcol]
            rho,p=spearmanr(x,y)
            cor.append({"relative_strength_feature":rscol,"breadth_feature":bcol,"n_months":len(x),
                        "spearman_rho":float(rho),"unadjusted_p":float(p)})
    pd.DataFrame(cor).to_csv(os.path.join(a.out,"breadth_redundancy_correlations.csv"),index=False)
    sig.to_csv(os.path.join(a.out,"monthly_features.csv"),index=False)
    meta={"repository_commit":a.repository_commit,"price_sha256":hashlib.sha256(Path(a.prices).read_bytes()).hexdigest(),
      "breadth_monthly_sha256":hashlib.sha256(Path(a.breadth_monthly).read_bytes()).hexdigest(),
      "tickers":TICKERS,"start":a.start,"end":a.end,"sessions":len(expected),
      "candidate_a_signal":"Completed month-end SPY adjusted close / XLU adjusted close versus 10 completed months earlier; >0 risk-on, otherwise defensive.",
      "relative_strength_definition":"RSP adjusted close / SPY adjusted close; 20- and 60-XNYS-session percentage changes. Rising means equal-weight leadership broadening; falling means narrowing/concentration; stabilization means 60-session change negative while 20-session change is nonnegative.",
      "event_timing":"For Candidate A signal month M, relative-strength and breadth features measured at prior completed month-end M-1.",
      "event_counts":{"exit_events":len(exits),"exit_controls":len(exit_ctrl),"entry_events":len(entries),"entry_controls":len(entry_ctrl)},
      "breadth_redundancy":"Spearman correlations between RSP/SPY 20/60-session changes and point-in-time 50d/200d breadth levels; descriptive only.",
      "no_portfolio_overlay":"No exact slope threshold or allocation rule was specified; this deliverable is an event study only, not a portfolio backtest.",
      "multiple_comparison_note":"Seven feature/transition comparisons; Bonferroni threshold 0.05/7=0.00714. Report unadjusted p-values and treat them as descriptive.",
      "accounting_note":"RSP/SPY signal uses adjusted-close total-return proxy; no trade simulation was performed."}
    Path(os.path.join(a.out,"methodology.json")).write_text(json.dumps(meta,indent=2))
    hashes={}
    for f in ["event_study_metrics.csv","event_study_events.csv","breadth_redundancy_correlations.csv","monthly_features.csv","methodology.json"]:
        bb=Path(a.out,f).read_bytes(); hashes[f]={"bytes":len(bb),"sha256":hashlib.sha256(bb).hexdigest()}
    Path(os.path.join(a.out,"output_hashes.json")).write_text(json.dumps(hashes,indent=2))
    print("Event counts:",meta["event_counts"])
    print(metrics_df.to_string(index=False))
    print(pd.read_csv(os.path.join(a.out,"breadth_redundancy_correlations.csv")).to_string(index=False))
    print("XNYS sessions validated:",len(expected))
if __name__=="__main__": main()
