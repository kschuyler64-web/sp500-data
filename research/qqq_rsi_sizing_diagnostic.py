#!/usr/bin/env python3
"""QQQ sizing diagnostics on frozen Leading Candidate A.

Only risk-on QQQ sizing changes: 100%, 50%, or 25% QQQ when QQQ's
14-month monthly Wilder RSI is strictly above SPY's. Remaining risk-on
weight is SPY. Candidate A defensive months remain 75% IEF / 25% XLP.
"""
import argparse, hashlib, json, os
from datetime import datetime, timezone
import duckdb
import numpy as np
import pandas as pd
import exchange_calendars as xc

URL = "https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet"
TICKERS = ["SPY", "XLU", "QQQ", "IEF", "XLP"]
DEFENSIVE = {"SPY": 0.0, "QQQ": 0.0, "IEF": 0.75, "XLP": 0.25}
EVENTS = [
    ("Great Recession", "2007-10-09", "2009-03-09"),
    ("2015 correction", "2015-05-21", "2015-08-25"),
    ("2015-16 correction", "2015-11-03", "2016-02-11"),
    ("2018 volatility shock", "2018-01-26", "2018-02-08"),
    ("2018 Q4 decline", "2018-09-20", "2018-12-24"),
    ("COVID decline", "2020-02-19", "2020-03-23"),
    ("2022 bear market", "2022-01-03", "2022-10-12"),
    ("2023 correction", "2023-07-31", "2023-10-27"),
    ("2025 correction", "2025-02-19", "2025-04-08"),
    ("2026 correction 1", "2026-01-27", "2026-03-30"),
    ("2026 correction 2", "2026-10-06", "2026-11-20"),
]

def wilder_rsi(values, period=14):
    x = pd.Series(values, dtype=float)
    delta = x.diff()
    gains, losses = delta.clip(lower=0), -delta.clip(upper=0)
    out = pd.Series(np.nan, index=x.index, dtype=float)
    if len(x) <= period:
        return out
    ag, al = gains.iloc[1:period+1].mean(), losses.iloc[1:period+1].mean()
    def calc(g, l):
        if l == 0:
            return 100.0 if g > 0 else 50.0
        rs = g / l
        return 100.0 - 100.0 / (1.0 + rs)
    out.iloc[period] = calc(ag, al)
    for i in range(period+1, len(x)):
        ag = ((period-1)*ag + gains.iloc[i]) / period
        al = ((period-1)*al + losses.iloc[i]) / period
        out.iloc[i] = calc(ag, al)
    return out

def portfolio(close, opn, base_signal, qlead, start, bps, qqq_weight, label):
    dates = close[TICKERS].dropna().index.intersection(opn[TICKERS].dropna().index)
    dates = dates[dates >= pd.Timestamp(start)]
    if len(dates) < 300:
        raise RuntimeError(f"Insufficient complete common sessions: {len(dates)}")
    weights = {"SPY":1.0, "QQQ":0.0, "IEF":0.0, "XLP":0.0}
    wealth = 100000.0
    returns, equity, rows = [0.0], [wealth], [weights.copy()]
    turnover_total, changes = 0.0, 0
    for i in range(1, len(dates)):
        dt, prev = dates[i], dates[i-1]
        target = weights.copy()
        if dt.to_period("M") != prev.to_period("M"):
            p = prev.to_period("M")
            base = base_signal.get(p, np.nan)
            if pd.notna(base):
                if not bool(base):
                    target = DEFENSIVE.copy()
                else:
                    qw = qqq_weight if bool(qlead.get(p, False)) else 0.0
                    target = {"SPY":1.0-qw, "QQQ":qw, "IEF":0.0, "XLP":0.0}
        turnover = sum(abs(target[k]-weights[k]) for k in weights)
        if turnover > 1e-12:
            changes += 1
        turnover_total += turnover
        gap = sum(weights[k]*(opn.loc[dt,k]/close.loc[prev,k]-1) for k in weights)
        intraday = sum(target[k]*(close.loc[dt,k]/opn.loc[dt,k]-1) for k in target)
        cost = turnover * bps / 10000.0
        dayret = (1+gap)*(1-cost)*(1+intraday)-1
        wealth *= 1+dayret
        returns.append(dayret); equity.append(wealth); rows.append(target.copy())
        weights = target
    idx = pd.DatetimeIndex(dates)
    r, e = pd.Series(returns,index=idx), pd.Series(equity,index=idx)
    years = (idx[-1]-idx[0]).days/365.25
    peak = e.cummax()
    sd = r.iloc[1:].std(ddof=1)
    summary = {
        "strategy":label, "qqq_weight_when_leading":qqq_weight,
        "cost_bps_per_traded_side":bps, "start":str(idx[0].date()),
        "end":str(idx[-1].date()), "observations":len(idx),
        "ending_value_100k":float(e.iloc[-1]),
        "CAGR":float((e.iloc[-1]/100000.0)**(1/years)-1),
        "max_drawdown":float((e/peak-1).min()),
        "annualized_volatility":float(sd*np.sqrt(252)),
        "Sharpe_rf0":float(r.iloc[1:].mean()/sd*np.sqrt(252)) if sd else np.nan,
        "one_way_turnover":float(turnover_total), "allocation_changes":changes,
    }
    for k in weights:
        summary["average_"+k+"_weight"] = float(np.mean([x[k] for x in rows]))
    daily = pd.DataFrame({"date":idx,"strategy":label,"daily_return":r.values,"equity":e.values})
    for k in weights:
        daily[k+"_weight"] = [x[k] for x in rows]
    return summary, daily, e

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--start",default="2007-01-01")
    ap.add_argument("--end",default="2026-12-03")
    ap.add_argument("--cost-bps",type=float,default=5.0)
    ap.add_argument("--out",default="qqq_sizing_output")
    a=ap.parse_args()
    os.makedirs(a.out,exist_ok=True)
    start=pd.Timestamp(a.start); end=pd.Timestamp(a.end)
    warm=(start-pd.DateOffset(years=2)).date()
    con=duckdb.connect()
    con.execute("INSTALL httpfs; LOAD httpfs;")
    q=f"""SELECT CAST(date AS DATE) date,ticker,open,close,adj_close,source
          FROM read_parquet('{URL}')
          WHERE ticker IN ('SPY','XLU','QQQ','IEF','XLP')
          AND date >= DATE '{warm}' AND date <= DATE '{end.date()}'
          ORDER BY date,ticker"""
    raw=con.execute(q).df()
    if raw.empty: raise RuntimeError("Canonical Parquet query returned no rows")
    raw["date"]=pd.to_datetime(raw["date"])
    if raw.duplicated(["date","ticker"]).any():
        raise RuntimeError("Duplicate date/ticker rows found; refusing pivot")
    if raw[["open","close","adj_close"]].isna().any().any():
        raise RuntimeError("Null required price field found; refusing silent row drop")
    if (raw[["open","close","adj_close"]] <= 0).any().any():
        raise RuntimeError("Nonpositive price found")
    found=set(raw.ticker.unique())
    if found != set(TICKERS):
        raise RuntimeError(f"Required ticker mismatch: {sorted(found)}")
    # Independent XNYS calendar check for every portfolio-session ticker.
    cal=xc.get_calendar("XNYS")
    expected=cal.sessions_in_range(start,end)
    expected=pd.DatetimeIndex(expected).tz_localize(None)
    for t in TICKERS:
        observed=pd.DatetimeIndex(raw.loc[(raw.ticker==t)&(raw.date>=start)&(raw.date<=end),"date"].sort_values())
        missing=expected.difference(observed)
        extra=observed.difference(expected)
        if len(missing) or len(extra):
            raise RuntimeError(f"{t} calendar mismatch: missing={list(missing[:5])}, extra={list(extra[:5])}")
    raw["adj_open"]=raw["open"]*raw["adj_close"]/raw["close"]
    close=raw.pivot(index="date",columns="ticker",values="adj_close")
    opn=raw.pivot(index="date",columns="ticker",values="adj_open")
    monthly=close[["SPY","XLU"]].resample("ME").last().dropna()
    ratio=monthly["SPY"]/monthly["XLU"]
    in_sample=ratio[ratio.index>=start]
    mom=in_sample/in_sample.shift(10)-1
    base=mom.gt(0).where(mom.notna())
    rsi_monthly=close[["SPY","QQQ"]].resample("ME").last().dropna()
    rsi_spy=wilder_rsi(rsi_monthly["SPY"],14)
    rsi_qqq=wilder_rsi(rsi_monthly["QQQ"],14)
    qlead=(rsi_qqq>rsi_spy).fillna(False)
    bmap=dict(zip(base.index.to_period("M"),base))
    qmap=dict(zip(rsi_monthly.index.to_period("M"),qlead))
    variants=[(0.0,"Frozen Leading Candidate A control"),
              (1.0,"QQQ Restore Point 100% QQQ"),
              (0.5,"QQQ sizing 50% QQQ / 50% SPY"),
              (0.25,"QQQ sizing 25% QQQ / 75% SPY")]
    summaries=[]; dailies=[]; equities={}
    for qw,label in variants:
        s,d,e=portfolio(close,opn,bmap,qmap,a.start,a.cost_bps,qw,label)
        summaries.append(s); dailies.append(d); equities[label]=e
    pd.DataFrame(summaries).to_csv(os.path.join(a.out,"summary.csv"),index=False)
    daily=pd.concat(dailies,ignore_index=True)
    daily.to_csv(os.path.join(a.out,"daily_equity.csv"),index=False)
    sig=pd.DataFrame({"month":rsi_monthly.index,"SPY_XLU_ratio":ratio.reindex(rsi_monthly.index).values,
        "base_risk_on":base.reindex(rsi_monthly.index).values,
        "SPY_RSI14":rsi_spy.values,"QQQ_RSI14":rsi_qqq.values,
        "QQQ_leads_SPY":qlead.values})
    sig.to_csv(os.path.join(a.out,"monthly_signals.csv"),index=False)
    event_rows=[]
    for name,peak_date,trough_date in EVENTS:
        p=pd.Timestamp(peak_date); t=pd.Timestamp(trough_date)
        for label,e in equities.items():
            if p in e.index and t in e.index:
                window=e.loc[p:t]
                event_rows.append({"event":name,"peak_date":peak_date,"trough_date":trough_date,
                    "strategy":label,"peak_to_trough_return":float(e.loc[t]/e.loc[p]-1),
                    "worst_drawdown_within_window":float((window/window.cummax()-1).min())})
    pd.DataFrame(event_rows).to_csv(os.path.join(a.out,"event_windows.csv"),index=False)
    meta={"source_url":URL,"retrieval_time_utc":datetime.now(timezone.utc).isoformat(),
        "portfolio_start":a.start,"portfolio_end":a.end,"warmup_start":str(warm),
        "tickers":TICKERS,"source_counts":{f"{ticker}|{source}":int(count) for (ticker,source),count in raw.groupby(["ticker","source"]).size().items()},
        "rows_by_ticker":raw.groupby("ticker").size().to_dict(),
        "expected_xnys_sessions":len(expected),"calendar_check":"exact per-ticker session equality; no missing or extra dates",
        "signal":"Frozen Candidate A: month-end SPY adjusted close / XLU adjusted close versus 10 completed months earlier; strictly positive -> risk-on, otherwise 75% IEF / 25% XLP.",
        "overlay":"Only when Candidate A is risk-on and QQQ 14-month monthly Wilder RSI > SPY RSI: allocate QQQ at 100%, 50%, or 25%; residual risk-on weight remains SPY. Otherwise 100% SPY. Defensive signal overrides.",
        "rsi":"14-month monthly Wilder RSI; 14-observation arithmetic seed then recursive smoothing; 2-year pre-start warmup used for RSI only.",
        "execution":"Completed month-end signal, next common XNYS session open; adjusted_open = raw_open * adj_close / raw_close, same proxy convention as corrected QQQ Restore Point run.",
        "cost":"5 bps per traded side applied to sum absolute target-weight changes; initial capital $100,000.",
        "variants":variants,"accounting_caveat":"Adjusted-open approximation, not explicit distribution cashflow ledger.",
        "validation":["duplicate date/ticker check","null/nonpositive OHLC/adjusted-close check","required ticker check","independent XNYS per-ticker calendar check","paired Candidate A baseline reproduction required before interpretation"]}
    with open(os.path.join(a.out,"methodology.json"),"w") as f: json.dump(meta,f,indent=2,default=str)
    # Hash all generated outputs for a compact reproducibility manifest.
    manifest={}
    for fn in ["summary.csv","daily_equity.csv","monthly_signals.csv","event_windows.csv","methodology.json"]:
        path=os.path.join(a.out,fn)
        with open(path,"rb") as f: data=f.read()
        manifest[fn]={"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()}
    with open(os.path.join(a.out,"output_hashes.json"),"w") as f: json.dump(manifest,f,indent=2)
    print(pd.DataFrame(summaries).to_string(index=False))
    print("XNYS sessions validated:",len(expected))
if __name__=="__main__":
    main()
