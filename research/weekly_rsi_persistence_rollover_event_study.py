#!/usr/bin/env python3
"""Event study of 14-week SPY RSI persistence, rollover, and recovery patterns."""
import argparse, hashlib, json, os
from pathlib import Path
import duckdb, numpy as np, pandas as pd
from scipy.stats import mannwhitneyu, fisher_exact
import exchange_calendars as xc

TICKERS=["SPY","XLU","QQQ","IEF","XLP"]
EVENTS=[
("Great Recession","2007-10-09","2009-03-09"),("2015 correction","2015-05-21","2015-08-25"),
("2015-16 correction","2015-11-03","2016-02-11"),("2018 volatility shock","2018-01-26","2018-02-08"),
("2018 Q4 decline","2018-09-20","2018-12-24"),("COVID decline","2020-02-19","2020-03-23"),
("2022 bear market","2022-01-03","2022-10-12"),("2023 correction","2023-07-31","2023-10-27"),
("2025 correction","2025-02-19","2025-04-08"),("2026 correction 1","2026-01-27","2026-03-30"),
("2026 correction 2","2026-10-06","2026-11-20")]

def wilder_rsi(values,period=14):
    x=pd.Series(values,dtype=float)
    delta=x.diff(); gains=delta.clip(lower=0); losses=-delta.clip(upper=0)
    out=pd.Series(np.nan,index=x.index,dtype=float)
    if len(x)<=period: return out
    avg_gain=gains.iloc[1:period+1].mean(); avg_loss=losses.iloc[1:period+1].mean()
    def calc(g,l):
        if l==0: return 100.0 if g>0 else 50.0
        rs=g/l
        return 100.0-100.0/(1.0+rs)
    out.iloc[period]=calc(avg_gain,avg_loss)
    for i in range(period+1,len(x)):
        avg_gain=((period-1)*avg_gain+gains.iloc[i])/period
        avg_loss=((period-1)*avg_loss+losses.iloc[i])/period
        out.iloc[i]=calc(avg_gain,avg_loss)
    return out

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--prices",required=True); ap.add_argument("--start",default="2007-01-01")
    ap.add_argument("--end",default="2026-12-03"); ap.add_argument("--out",default="rsi_rollover_output")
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
    # Weekly bars are the actual last SPY trading session of each W-FRI week.
    sp=close.SPY.rename("spy_adj_close").to_frame()
    weekly=sp.groupby(pd.Grouper(freq="W-FRI")).tail(1)
    weekly["rsi14w"]=wilder_rsi(weekly.spy_adj_close,14)
    r=weekly.rsi14w
    weekly["rsi_change_2w"]=r-r.shift(2)
    # Pattern A: three prior consecutive weeks above 65, followed by two consecutive weekly declines.
    prior3_above65=(r.shift(1)>65)&(r.shift(2)>65)&(r.shift(3)>65)
    two_declines=(r<r.shift(1))&(r.shift(1)<r.shift(2))
    weekly["pattern_a_high65_3w_then_2declines"]=prior3_above65&two_declines
    # Pattern B: prior 8-week high reached 65, current RSI is >=10 points below that prior high.
    prior8_high=r.shift(1).rolling(8,min_periods=8).max()
    weekly["pattern_b_drop10_from_8w_high"]= (prior8_high>=65)&((prior8_high-r)>=10)
    # Pattern C: prior three consecutive weeks above 60, then current RSI crosses below 50.
    weekly["pattern_c_high60_3w_then_below50"]=(r.shift(1)>60)&(r.shift(2)>60)&(r.shift(3)>60)&(r<50)
    # Reentry diagnostic only: cross above 40 from below and close higher than prior week.
    weekly["reentry_cross_above40_rising"]=(r>40)&(r.shift(1)<=40)&(r>r.shift(1))
    weekly.to_csv(os.path.join(a.out,"weekly_rsi_features.csv"),index_label="week_last_spy_session")
    # Candidate A's unchanged monthly SPY/XLU ratio gate.
    monthly=close[["SPY","XLU"]].resample("ME").last().dropna()
    ratio=monthly.SPY/monthly.XLU
    ins=ratio[ratio.index>=start]; mom=ins/ins.shift(10)-1
    base=mom.gt(0).where(mom.notna())
    sig=pd.DataFrame({"month":ratio.index,"SPY_XLU_ratio":ratio.values,
                      "base_risk_on":base.reindex(ratio.index).values})
    sig["feature_month"]=sig.month-pd.offsets.MonthEnd(1)
    featcols=["rsi14w","rsi_change_2w","pattern_a_high65_3w_then_2declines",
              "pattern_b_drop10_from_8w_high","pattern_c_high60_3w_then_below50",
              "reentry_cross_above40_rising"]
    records=[]
    for _,row in sig.iterrows():
        fdate=row.feature_month
        z=weekly.loc[weekly.index<=fdate]
        if z.empty: continue
        last=z.iloc[-1]
        rec={"month":row.month,"feature_date":last.name,"base_risk_on":row.base_risk_on}
        for c in featcols: rec[c]=last[c]
        records.append(rec)
    features=pd.DataFrame(records)
    sig=sig.merge(features,on=["month","base_risk_on"],how="left",suffixes=("","_feature"))
    sig=sig[sig.month<=end].copy()
    valid=sig.dropna(subset=["base_risk_on","rsi14w","rsi_change_2w"]).sort_values("month").copy()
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
      ("14-week SPY RSI level","rsi14w","greater","less"),
      ("14-week RSI 2-week change","rsi_change_2w","less","greater")]:
        for kind,ev,ctrl,alt in [("exit",exits,exit_ctrl,exit_alt),("entry",entries,entry_ctrl,entry_alt)]:
            x=ev[col].dropna(); y=ctrl[col].dropna(); test=mannwhitneyu(x,y,alternative=alt)
            auc=(test.statistic/(len(x)*len(y))) if kind=="exit" else 1-test.statistic/(len(x)*len(y))
            metrics.append({"feature":label,"transition":kind,"event_n":len(x),"control_n":len(y),
              "event_median":float(x.median()),"control_median":float(y.median()),
              "event_mean":float(x.mean()),"control_mean":float(y.mean()),
              "auc":float(auc),"unadjusted_mann_whitney_p":float(test.pvalue)})
    flags=[
      ("Pattern A: RSI >65 for 3 prior weeks, then 2 declines","pattern_a_high65_3w_then_2declines","exit"),
      ("Pattern B: >=10-point drop from prior 8-week high after >=65","pattern_b_drop10_from_8w_high","exit"),
      ("Pattern C: RSI >60 for 3 prior weeks, then below 50","pattern_c_high60_3w_then_below50","exit"),
      ("Reentry diagnostic: cross above 40 from below and rising","reentry_cross_above40_rising","entry")]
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
    event_rows=[]
    cols=["month","feature_date","previous_state","base_risk_on"]+featcols
    for kind,part in [("risk_on_to_defensive",exits),("defensive_to_risk_on",entries)]:
        for _,row in part.iterrows():
            z={c:row[c] for c in cols if c in row}; z["transition_type"]=kind; event_rows.append(z)
    pd.DataFrame(event_rows).to_csv(os.path.join(a.out,"event_study_events.csv"),index=False)
    sig.to_csv(os.path.join(a.out,"monthly_features.csv"),index=False)
    meta={"repository_commit":a.repository_commit,"price_sha256":hashlib.sha256(Path(a.prices).read_bytes()).hexdigest(),
      "tickers":TICKERS,"start":a.start,"end":a.end,"sessions":len(expected),
      "rsi_definition":"14-period Wilder RSI on weekly SPY adjusted closes; each weekly bar is the actual last SPY session of the W-FRI week.",
      "event_timing":"For Candidate A signal month M, RSI features measured at the latest completed weekly observation on or before prior completed month-end M-1.",
      "patterns":{"A":"Three prior consecutive weeks RSI>65, then two consecutive weekly declines.","B":"Prior 8-week RSI high >=65 and current RSI at least 10 points below that prior high.","C":"Three prior consecutive weeks RSI>60, then current RSI<50.","reentry_diagnostic":"RSI crosses above 40 from below and is rising."},
      "event_counts":counts,"multiple_comparisons":"Eight comparisons; Bonferroni threshold 0.05/8=0.00625.",
      "scope":"Event study only. The three exit patterns and one reentry diagnostic are exploratory; no portfolio overlay, no live rule, no threshold optimization.",
      "accounting_note":"Signal uses adjusted-close weekly price proxy; no trade simulation performed."}
    Path(os.path.join(a.out,"methodology.json")).write_text(json.dumps(meta,indent=2))
    hashes={}
    for f in ["weekly_rsi_features.csv","event_study_metrics.csv","event_study_events.csv","monthly_features.csv","methodology.json"]:
        bb=Path(a.out,f).read_bytes(); hashes[f]={"bytes":len(bb),"sha256":hashlib.sha256(bb).hexdigest()}
    Path(os.path.join(a.out,"output_hashes.json")).write_text(json.dumps(hashes,indent=2))
    print("Event counts:",counts); print(metrics_df.to_string(index=False)); print("XNYS sessions:",len(expected))
if __name__=="__main__": main()
