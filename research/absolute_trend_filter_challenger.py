#!/usr/bin/env python3
"""Absolute-trend filter challenger on frozen Leading Candidate A.

Comparisons: frozen Candidate A, QQQ 100%, QQQ 25%, QQQ 50%, and
Challenger 4. Challenger 4 replaces Candidate A's SPY/XLU risk gate:
at each completed month-end, SPY and QQQ are independently eligible only
when adjusted close > their own 10-month SMA. If neither qualifies, hold
75% IEF / 25% XLP. If only one qualifies, hold 100% of that ETF. If both
qualify, compare 14-month monthly Wilder RSI: QQQ leader -> 50/50 QQQ/SPY;
otherwise 100% SPY. Execute next common XNYS session open.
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
    ("May-Aug 2015", "2015-05-21", "2015-08-25"),
    ("Nov 2015-Feb 2016", "2015-11-03", "2016-02-11"),
    ("Jan-Feb 2018", "2018-01-26", "2018-02-08"),
    ("Sep-Dec 2018", "2018-09-20", "2018-12-24"),
    ("COVID decline", "2020-02-19", "2020-03-23"),
    ("2022 bear market", "2022-01-03", "2022-10-12"),
    ("Jul-Oct 2023", "2023-07-31", "2023-10-27"),
    ("Feb-Apr 2025", "2025-02-19", "2025-04-08"),
    ("Jan-Mar 2026", "2026-01-27", "2026-03-30"),
    ("Oct-Nov 2026", "2026-10-06", "2026-11-20"),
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
        return 100.0 - 100.0 / (1.0 + g / l)
    out.iloc[period] = calc(ag, al)
    for i in range(period+1, len(x)):
        ag = ((period-1)*ag + gains.iloc[i]) / period
        al = ((period-1)*al + losses.iloc[i]) / period
        out.iloc[i] = calc(ag, al)
    return out

def portfolio(close, opn, base_signal, qlead, start, bps, qqq_weight, label,
              trend_spy=None, trend_qqq=None):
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
            if trend_spy is not None and trend_qqq is not None:
                spy_ok = bool(trend_spy.get(p, False))
                qqq_ok = bool(trend_qqq.get(p, False))
                if not spy_ok and not qqq_ok:
                    target = DEFENSIVE.copy()
                elif spy_ok and not qqq_ok:
                    target = {"SPY":1.0, "QQQ":0.0, "IEF":0.0, "XLP":0.0}
                elif qqq_ok and not spy_ok:
                    target = {"SPY":0.0, "QQQ":1.0, "IEF":0.0, "XLP":0.0}
                else:
                    qw = 0.5 if bool(qlead.get(p, False)) else 0.0
                    target = {"SPY":1.0-qw, "QQQ":qw, "IEF":0.0, "XLP":0.0}
            else:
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
    ap.add_argument("--out",default="absolute_trend_output")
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
    if raw.duplicated(["date","ticker"]).any(): raise RuntimeError("Duplicate date/ticker rows")
    if raw[["open","close","adj_close"]].isna().any().any(): raise RuntimeError("Null required price")
    if (raw[["open","close","adj_close"]] <= 0).any().any(): raise RuntimeError("Nonpositive price")
    if set(raw.ticker.unique()) != set(TICKERS): raise RuntimeError("Required ticker mismatch")
    cal=xc.get_calendar("XNYS")
    expected=pd.DatetimeIndex(cal.sessions_in_range(start,end)).tz_localize(None)
    for t in TICKERS:
        observed=pd.DatetimeIndex(raw.loc[(raw.ticker==t)&(raw.date>=start)&(raw.date<=end),"date"].sort_values())
        if len(expected.difference(observed)) or len(observed.difference(expected)):
            raise RuntimeError(f"{t} calendar mismatch")
    raw["adj_open"]=raw["open"]*raw["adj_close"]/raw["close"]
    close=raw.pivot(index="date",columns="ticker",values="adj_close")
    opn=raw.pivot(index="date",columns="ticker",values="adj_open")
    monthly=close[["SPY","XLU"]].resample("ME").last().dropna()
    ratio=monthly["SPY"]/monthly["XLU"]
    in_sample=ratio[ratio.index>=start]
    base=(in_sample/in_sample.shift(10)-1).gt(0).where((in_sample/in_sample.shift(10)-1).notna())
    rsi_monthly=close[["SPY","QQQ"]].resample("ME").last().dropna()
    rsi_spy=wilder_rsi(rsi_monthly["SPY"],14)
    rsi_qqq=wilder_rsi(rsi_monthly["QQQ"],14)
    qlead=(rsi_qqq>rsi_spy).fillna(False)
    sma_spy=rsi_monthly["SPY"].rolling(10,min_periods=10).mean()
    sma_qqq=rsi_monthly["QQQ"].rolling(10,min_periods=10).mean()
    spy_ok=(rsi_monthly["SPY"]>sma_spy).fillna(False)
    qqq_ok=(rsi_monthly["QQQ"]>sma_qqq).fillna(False)
    bmap=dict(zip(base.index.to_period("M"),base))
    qmap=dict(zip(rsi_monthly.index.to_period("M"),qlead))
    smap=dict(zip(rsi_monthly.index.to_period("M"),spy_ok))
    qtrendmap=dict(zip(rsi_monthly.index.to_period("M"),qqq_ok))
    variants=[
      (0.0,"Frozen Leading Candidate A control",False),
      (1.0,"Challenger 1 - 100% QQQ when leading",False),
      (0.25,"Challenger 2 - 25% QQQ / 75% SPY",False),
      (0.5,"Challenger 3 - 50% QQQ / 50% SPY",False),
      (0.5,"Challenger 4 - 10-month absolute trend filter",True)]
    summaries=[]; dailies=[]; equities={}
    for qw,label,is_trend in variants:
        s,d,e=portfolio(close,opn,bmap,qmap,a.start,a.cost_bps,qw,label,
            smap if is_trend else None,qtrendmap if is_trend else None)
        summaries.append(s); dailies.append(d); equities[label]=e
    pd.DataFrame(summaries).to_csv(os.path.join(a.out,"summary.csv"),index=False)
    pd.concat(dailies,ignore_index=True).to_csv(os.path.join(a.out,"daily_equity.csv"),index=False)
    sig=pd.DataFrame({"month":rsi_monthly.index,
      "SPY_XLU_ratio":ratio.reindex(rsi_monthly.index).values,
      "base_risk_on":base.reindex(rsi_monthly.index).values,
      "SPY_RSI14":rsi_spy.values,"QQQ_RSI14":rsi_qqq.values,
      "QQQ_leads_SPY":qlead.values,"SPY_SMA10":sma_spy.values,
      "QQQ_SMA10":sma_qqq.values,"SPY_above_SMA10":spy_ok.values,
      "QQQ_above_SMA10":qqq_ok.values})
    sig.to_csv(os.path.join(a.out,"monthly_signals.csv"),index=False)
    event_rows=[]
    for name,pdte,tdte in EVENTS:
        p=pd.Timestamp(pdte); t=pd.Timestamp(tdte)
        for label,e in equities.items():
            if p in e.index and t in e.index:
                w=e.loc[p:t]
                event_rows.append({"event":name,"peak_date":pdte,"trough_date":tdte,
                  "strategy":label,"peak_to_trough_return":float(e.loc[t]/e.loc[p]-1),
                  "worst_drawdown_within_window":float((w/w.cummax()-1).min())})
    pd.DataFrame(event_rows).to_csv(os.path.join(a.out,"event_windows.csv"),index=False)
    meta={"source_url":URL,"retrieval_time_utc":datetime.now(timezone.utc).isoformat(),
      "portfolio_start":a.start,"portfolio_end":a.end,"warmup_start":str(warm),
      "tickers":TICKERS,"expected_xnys_sessions":len(expected),
      "calendar_check":"exact per-ticker XNYS session equality",
      "candidate_a":"month-end SPY adjusted close / XLU adjusted close vs 10 completed months earlier; positive -> 100% SPY, else 75% IEF / 25% XLP.",
      "challengers_1_to_3":"Same Candidate A risk gate. During risk-on, if QQQ 14-month monthly Wilder RSI > SPY RSI, hold the variant QQQ weight and residual SPY; otherwise 100% SPY. Defensive state overrides.",
      "challenger_4":"Candidate A risk gate is replaced (not layered): at completed month-end, each of SPY and QQQ is eligible only if adjusted close > its own 10-month SMA. Neither eligible -> 75% IEF / 25% XLP. Only SPY eligible -> 100% SPY. Only QQQ eligible -> 100% QQQ. Both eligible -> if QQQ 14-month monthly Wilder RSI > SPY RSI, hold 50% QQQ / 50% SPY; otherwise 100% SPY. This permits equity reentry when either asset regains its trend, independently of Candidate A's SPY/XLU ratio.",
      "execution":"Completed calendar month signal; execute at next common XNYS session open.",
      "adjusted_open":"raw open * adjusted close / raw close; proxy, not explicit distribution cashflow accounting.",
      "rsi":"14-month monthly Wilder RSI; arithmetic 14-observation seed then Wilder recursion.",
      "sma":"10-month simple moving average of month-end adjusted closes, including current completed month.",
      "cost":"5 bps per traded side on sum absolute target-weight changes; $100,000 initial capital.",
      "variants":[x[1] for x in variants],
      "validation":["no duplicate date/ticker rows","no null/nonpositive required prices","exact required ticker set","exact independent XNYS session equality for all five tickers","Candidate A control must reproduce established baseline before results are accepted"]}
    with open(os.path.join(a.out,"methodology.json"),"w") as f: json.dump(meta,f,indent=2,default=str)
    manifest={}
    for fn in ["summary.csv","daily_equity.csv","monthly_signals.csv","event_windows.csv","methodology.json"]:
        with open(os.path.join(a.out,fn),"rb") as f: data=f.read()
        manifest[fn]={"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()}
    with open(os.path.join(a.out,"output_hashes.json"),"w") as f: json.dump(manifest,f,indent=2)
    out=pd.DataFrame(summaries)
    base_row=out.iloc[0]
    if not (abs(base_row["ending_value_100k"]-886913.76)<1.0 and
            abs(base_row["CAGR"]-0.115825)<0.0001 and
            abs(base_row["max_drawdown"]-(-0.173093))<0.0001):
        raise RuntimeError("Frozen Candidate A reproduction failed; do not interpret challenger results")
    print(out.to_string(index=False))
    print("XNYS sessions validated:",len(expected))
if __name__=="__main__":
    main()
