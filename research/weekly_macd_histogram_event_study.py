#!/usr/bin/env python3
"""Event study of weekly SPY MACD histogram zero-crossings."""
import argparse, hashlib, json, os
from pathlib import Path
import duckdb, numpy as np, pandas as pd
from scipy.stats import mannwhitneyu, fisher_exact
import exchange_calendars as xc

TICKERS=["SPY","XLU","QQQ","IEF","XLP"]

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--prices",required=True); ap.add_argument("--start",default="2007-01-01")
    ap.add_argument("--end",default="2026-12-03"); ap.add_argument("--out",default="weekly_macd_output")
    ap.add_argument("--repository-commit",default="unknown")
    a=ap.parse_args(); os.makedirs(a.out,exist_ok=True)
    start=pd.Timestamp(a.start); end=pd.Timestamp(a.end); warm=(start-pd.DateOffset(years=2)).date()
    con=duckdb.connect(); pth=Path(a.prices).resolve().as_posix().replace("'","''")
    raw=con.execute(f"""SELECT CAST(date AS DATE) date,ticker,open,close,adj_close,source
      FROM read_parquet('{pth}') WHERE ticker IN ('SPY','XLU','QQQ','IEF','XLP')
      AND date>=DATE '{warm}' AND date<=DATE '{end.date()}' ORDER BY date,ticker""").df()
    raw["date"]=pd.to_datetime(raw.date)
    if raw.empty or raw.duplicated(["date","ticker"]).any(): raise RuntimeError("Empty/duplicate price data")
    if raw[["open","close","adj_close"]].isna().any().any() or (raw[["open","close","adj_close"]]<=0).any().any():
        raise RuntimeError("Null/nonpositive prices")
    if set(raw.ticker.unique())!=set(TICKERS): raise RuntimeError("Ticker set mismatch")
    expected=pd.DatetimeIndex(xc.get_calendar("XNYS").sessions_in_range(start,end)).tz_localize(None)
    for t in TICKERS:
        obs=pd.DatetimeIndex(raw.loc[(raw.ticker==t)&(raw.date>=start)&(raw.date<=end),"date"].sort_values())
        if len(expected.difference(obs)) or len(obs.difference(expected)): raise RuntimeError(f"{t} XNYS calendar mismatch")
    close=raw.pivot(index="date",columns="ticker",values="adj_close")
    # Weekly bars are actual last SPY trading sessions of W-FRI weeks.
    sp=close.SPY.rename("spy_adj_close").to_frame()
    weekly=sp.groupby(pd.Grouper(freq="W-FRI")).tail(1).copy()
    ema12=weekly.spy_adj_close.ewm(span=12,adjust=False).mean()
    ema26=weekly.spy_adj_close.ewm(span=26,adjust=False).mean()
    weekly["macd_line"]=ema12-ema26
    weekly["signal_line"]=weekly.macd_line.ewm(span=9,adjust=False).mean()
    weekly["macd_histogram"]=weekly.macd_line-weekly.signal_line
    h=weekly.macd_histogram
    weekly["histogram_change_2w"]=h-h.shift(2)
    weekly["bearish_zero_cross"]=(h<0)&(h.shift(1)>=0)
    weekly["bullish_zero_cross"]=(h>0)&(h.shift(1)<=0)
    weekly["histogram_below_zero"]=h<0
    weekly["histogram_above_zero"]=h>0
    weekly.to_csv(os.path.join(a.out,"weekly_macd_features.csv"),index_label="week_last_spy_session")
    # Frozen Candidate A signal.
    monthly=close[["SPY","XLU"]].resample("ME").last().dropna()
    ratio=monthly.SPY/monthly.XLU
    ins=ratio[ratio.index>=start]; mom=ins/ins.shift(10)-1
    base=mom.gt(0).where(mom.notna())
    sig=pd.DataFrame({"month":ratio.index,"SPY_XLU_ratio":ratio.values,
                      "base_risk_on":base.reindex(ratio.index).values})
    sig["feature_month"]=sig.month-pd.offsets.MonthEnd(1)
    fcols=["macd_line","signal_line","macd_histogram","histogram_change_2w",
           "bearish_zero_cross","bullish_zero_cross","histogram_below_zero","histogram_above_zero"]
    records=[]
    for _,row in sig.iterrows():
        z=weekly.loc[weekly.index<=row.feature_month]
        if z.empty: continue
        last=z.iloc[-1]
        rec={"month":row.month,"feature_date":last.name,"base_risk_on":row.base_risk_on}
        for c in fcols: rec[c]=last[c]
        records.append(rec)
    features=pd.DataFrame(records)
    sig=sig.merge(features,on=["month","base_risk_on"],how="left")
    sig=sig[sig.month<=end].copy()
    valid=sig.dropna(subset=["base_risk_on","macd_histogram","histogram_change_2w"]).sort_values("month").copy()
    valid["previous_state"]=valid.base_risk_on.shift(1)
    exits=valid[(valid.previous_state==1)&(valid.base_risk_on==0)].copy()
    entries=valid[(valid.previous_state==0)&(valid.base_risk_on==1)].copy()
    exit_ctrl=valid[(valid.previous_state==1)&(valid.base_risk_on==1)].copy()
    entry_ctrl=valid[(valid.previous_state==0)&(valid.base_risk_on==0)].copy()
    counts={"exit_events":len(exits),"exit_controls":len(exit_ctrl),"entry_events":len(entries),"entry_controls":len(entry_ctrl)}
    if (counts["exit_events"],counts["exit_controls"],counts["entry_events"],counts["entry_controls"])!=(14,124,15,75):
        raise RuntimeError(f"Candidate A sample mismatch: {counts}")
    metrics=[]
    for label,col,exit_alt,entry_alt in [
      ("Weekly MACD histogram level","macd_histogram","less","greater"),
      ("Weekly MACD histogram 2-week change","histogram_change_2w","less","greater")]:
        for kind,ev,ctrl,alt in [("exit",exits,exit_ctrl,exit_alt),("entry",entries,entry_ctrl,entry_alt)]:
            x=ev[col].dropna(); y=ctrl[col].dropna(); test=mannwhitneyu(x,y,alternative=alt)
            auc=(1-test.statistic/(len(x)*len(y))) if kind=="exit" else test.statistic/(len(x)*len(y))
            metrics.append({"feature":label,"transition":kind,"event_n":len(x),"control_n":len(y),
              "event_median":float(x.median()),"control_median":float(y.median()),
              "event_mean":float(x.mean()),"control_mean":float(y.mean()),
              "auc":float(auc),"unadjusted_mann_whitney_p":float(test.pvalue)})
    flags=[
      ("Bearish histogram zero-cross at prior month-end","bearish_zero_cross","exit"),
      ("Bullish histogram zero-cross at prior month-end","bullish_zero_cross","entry"),
      ("Histogram below zero at prior month-end","histogram_below_zero","exit"),
      ("Histogram above zero at prior month-end","histogram_above_zero","entry")]
    for label,col,kind in flags:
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
    metrics_df=pd.DataFrame(metrics); metrics_df.to_csv(os.path.join(a.out,"event_study_metrics.csv"),index=False)
    rows=[]; cols=["month","feature_date","previous_state","base_risk_on"]+fcols
    for kind,part in [("risk_on_to_defensive",exits),("defensive_to_risk_on",entries)]:
        for _,row in part.iterrows():
            z={c:row[c] for c in cols if c in row}; z["transition_type"]=kind; rows.append(z)
    pd.DataFrame(rows).to_csv(os.path.join(a.out,"event_study_events.csv"),index=False)
    sig.to_csv(os.path.join(a.out,"monthly_features.csv"),index=False)
    meta={"repository_commit":a.repository_commit,"price_sha256":hashlib.sha256(Path(a.prices).read_bytes()).hexdigest(),
      "tickers":TICKERS,"start":a.start,"end":a.end,"sessions":len(expected),
      "macd_definition":"Weekly SPY adjusted close; EMA12 minus EMA26 = MACD line; EMA9 of MACD line = signal line; histogram = MACD line minus signal line.",
      "parameters_note":"12,26,9 was the earlier backtester default/reference, not an explicitly adopted user rule; used here as the standard diagnostic setting.",
      "weekly_calendar":"Actual last SPY trading session of each W-FRI week; no intraweek/daily data mislabeled as weekly.",
      "zero_crosses":"Bearish: prior completed weekly histogram >=0 and current <0. Bullish: prior <=0 and current >0.",
      "event_timing":"For Candidate A signal month M, MACD features measured at latest completed weekly observation on/before prior completed month-end M-1.",
      "event_counts":counts,"multiple_comparisons":"Eight comparisons; Bonferroni threshold 0.05/8=0.00625.",
      "scope":"Event study only; no portfolio overlay or live rule; no threshold optimization.",
      "accounting_note":"Signal uses adjusted-close weekly price proxy; no trade simulation performed."}
    Path(os.path.join(a.out,"methodology.json")).write_text(json.dumps(meta,indent=2))
    hashes={}
    for f in ["weekly_macd_features.csv","event_study_metrics.csv","event_study_events.csv","monthly_features.csv","methodology.json"]:
        bb=Path(a.out,f).read_bytes(); hashes[f]={"bytes":len(bb),"sha256":hashlib.sha256(bb).hexdigest()}
    Path(os.path.join(a.out,"output_hashes.json")).write_text(json.dumps(hashes,indent=2))
    print("Event counts:",counts); print(metrics_df.to_string(index=False)); print("XNYS sessions:",len(expected))
if __name__=="__main__": main()
