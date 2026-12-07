#!/usr/bin/env python3
"""Isolated QQQ monthly-RSI leadership overlay on frozen Leading Candidate A.

Frozen base signal: month-end SPY/XLU adjusted-close ratio versus 10 completed
months earlier. Positive => risk-on; otherwise 75% IEF / 25% XLP.
Overlay: while base signal is risk-on, hold QQQ only when QQQ's 14-month
Wilder RSI is strictly greater than SPY's 14-month Wilder RSI; otherwise hold
SPY (the Restore Point). Defensive base signal always overrides the overlay.
Signals are known only after completed month-end and execute at next common
session open. Adjusted open is approximated as raw open * adj_close / close,
matching the existing research engine. Cost is charged on absolute target
weight turnover at the specified bps per traded side.
"""
import argparse, json, os
from datetime import date
import duckdb
import numpy as np
import pandas as pd

DEFAULT_URL = "https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet"
TICKERS = ["SPY", "XLU", "QQQ", "IEF", "XLP"]
DEFENSIVE = {"IEF": 0.75, "XLP": 0.25}

def wilder_rsi(values, period=14):
    """RSI with arithmetic seed followed by Wilder smoothing."""
    x = pd.Series(values, dtype=float)
    delta = x.diff()
    gains = delta.clip(lower=0)
    losses = -delta.clip(upper=0)
    out = pd.Series(np.nan, index=x.index, dtype=float)
    if len(x) <= period:
        return out
    avg_gain = gains.iloc[1:period+1].mean()
    avg_loss = losses.iloc[1:period+1].mean()
    def calc(g, l):
        if l == 0:
            return 100.0 if g > 0 else 50.0
        rs = g / l
        return 100.0 - 100.0 / (1.0 + rs)
    out.iloc[period] = calc(avg_gain, avg_loss)
    for i in range(period+1, len(x)):
        avg_gain = ((period-1)*avg_gain + gains.iloc[i]) / period
        avg_loss = ((period-1)*avg_loss + losses.iloc[i]) / period
        out.iloc[i] = calc(avg_gain, avg_loss)
    return out

def performance(returns, equity, turnover, changes, weights, label, bps):
    r = returns.dropna()
    years = (r.index[-1] - r.index[0]).days / 365.25
    peak = equity.cummax()
    dd = equity / peak - 1
    cagr = (float(equity.iloc[-1]) / 100000.0) ** (1 / years) - 1
    vol = r.std(ddof=1) * np.sqrt(252)
    sharpe = r.mean() / r.std(ddof=1) * np.sqrt(252) if r.std(ddof=1) else np.nan
    return {
        "strategy": label, "cost_bps_per_side": bps,
        "start": str(r.index[0].date()), "end": str(r.index[-1].date()),
        "observations": int(len(r)), "ending_value_100k": float(equity.iloc[-1]),
        "CAGR": float(cagr), "max_drawdown": float(dd.min()),
        "annualized_volatility": float(vol), "Sharpe_rf0": float(sharpe),
        "total_one_way_turnover": float(turnover), "allocation_changes": int(changes),
        "average_SPY_weight": float(np.mean([w.get("SPY",0) for w in weights])),
        "average_QQQ_weight": float(np.mean([w.get("QQQ",0) for w in weights])),
        "average_IEF_weight": float(np.mean([w.get("IEF",0) for w in weights])),
        "average_XLP_weight": float(np.mean([w.get("XLP",0) for w in weights])),
    }

def run_portfolio(close, opn, base_signal, qqq_leads, start, bps):
    # Match Candidate A's four-instrument common-session calendar, then add QQQ
    # to ensure the challenger and its paired baseline use identical dates.
    dates = close[["SPY","XLU","IEF","XLP"]].dropna().index.intersection(
        opn[["SPY","XLU","IEF","XLP"]].dropna().index)
    dates = dates[dates >= pd.Timestamp(start)]
    dates = dates.intersection(close[["QQQ"]].dropna().index).intersection(opn[["QQQ"]].dropna().index)
    if len(dates) < 300:
        raise RuntimeError(f"Insufficient common dates after {start}: {len(dates)}")
    weights = {"SPY":1.0, "QQQ":0.0, "IEF":0.0, "XLP":0.0}
    wealth = 100000.0
    rets, vals, weight_rows = [0.0], [wealth], [weights.copy()]
    total_turnover, changes = 0.0, 0
    for i in range(1, len(dates)):
        dt, prev = dates[i], dates[i-1]
        target = weights.copy()
        if dt.to_period("M") != prev.to_period("M"):
            p = prev.to_period("M")
            base = base_signal.get(p, np.nan)
            if pd.notna(base):
                if not bool(base):
                    target = {"SPY":0.0, "QQQ":0.0, **DEFENSIVE}
                else:
                    qlead = qqq_leads.get(p, False)
                    target = {"SPY":0.0 if qlead else 1.0,
                              "QQQ":1.0 if qlead else 0.0,
                              "IEF":0.0, "XLP":0.0}
        turnover = sum(abs(target[k]-weights[k]) for k in weights)
        if turnover > 1e-12:
            changes += 1
        total_turnover += turnover
        gap = sum(weights[k] * (opn.loc[dt,k]/close.loc[prev,k]-1) for k in weights)
        intraday = sum(target[k] * (close.loc[dt,k]/opn.loc[dt,k]-1) for k in target)
        cost = turnover * bps / 10000.0
        day_return = (1+gap)*(1-cost)*(1+intraday)-1
        wealth *= 1+day_return
        rets.append(day_return); vals.append(wealth); weight_rows.append(target.copy())
        weights = target
    idx = pd.DatetimeIndex(dates)
    r = pd.Series(rets,index=idx); e = pd.Series(vals,index=idx)
    return r,e,weight_rows,total_turnover,changes

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--url",default=DEFAULT_URL)
    ap.add_argument("--out",default="qqq_restore_output")
    ap.add_argument("--start",default="2007-01-01")
    ap.add_argument("--costs",default="5")
    args=ap.parse_args()
    os.makedirs(args.out,exist_ok=True)
    con=duckdb.connect()
    con.execute("INSTALL httpfs; LOAD httpfs;")
    # Include a 2-year indicator warm-up before the portfolio start.
    warm_start=(pd.Timestamp(args.start)-pd.DateOffset(years=2)).date()
    q=f"""
      SELECT CAST(date AS DATE) AS date, ticker, open, close, adj_close
      FROM read_parquet('{args.url}')
      WHERE ticker IN ('SPY','XLU','QQQ','IEF','XLP')
        AND date >= DATE '{warm_start}'
      ORDER BY date,ticker
    """
    raw=con.execute(q).df()
    if raw.empty: raise RuntimeError("No rows returned from canonical prices.parquet")
    raw["date"]=pd.to_datetime(raw["date"])
    raw=raw.dropna(subset=["open","close","adj_close"])
    raw["adj_open"]=raw["open"]*raw["adj_close"]/raw["close"]
    close=raw.pivot(index="date",columns="ticker",values="adj_close")
    opn=raw.pivot(index="date",columns="ticker",values="adj_open")
    available=sorted(raw.ticker.unique())
    missing=set(TICKERS)-set(available)
    if missing: raise RuntimeError(f"Canonical parquet missing required tickers {sorted(missing)}; found {available}")
    # Keep the frozen SPY/XLU signal's data calendar independent of QQQ.
    monthly_ratio=close[["SPY","XLU"]].resample("ME").last().dropna()
    ratio=monthly_ratio["SPY"]/monthly_ratio["XLU"]
    # Frozen Candidate A starts its 10-month signal lookback at the portfolio
    # start, not in the pre-start RSI warm-up history. Preserve that convention.
    in_sample_ratio=ratio[ratio.index >= pd.Timestamp(args.start)]
    momentum=in_sample_ratio/in_sample_ratio.shift(10)-1
    base_signal=momentum.gt(0).where(momentum.notna())
    # RSI alone uses pre-start history to establish its 14-month Wilder state.
    monthly_rsi=close[["SPY","QQQ"]].resample("ME").last().dropna()
    rsi_spy=wilder_rsi(monthly_rsi["SPY"],14)
    rsi_qqq=wilder_rsi(monthly_rsi["QQQ"],14)
    qqq_leads=(rsi_qqq>rsi_spy).fillna(False)
    base_map=dict(zip(base_signal.index.to_period("M"),base_signal))
    lead_map=dict(zip(monthly_rsi.index.to_period("M"),qqq_leads))
    baseline_leads={p:False for p in lead_map}
    summaries=[]; daily=[]
    for bps in [float(x) for x in args.costs.split(",") if x.strip()]:
        for leads,label in [
            (baseline_leads,"Frozen Leading Candidate A (SPY risk-on)"),
            (lead_map,"Candidate A + QQQ monthly RSI leadership / SPY Restore Point")
        ]:
            r,e,w,turnover,changes=run_portfolio(close,opn,base_map,leads,args.start,bps)
            summaries.append(performance(r,e,turnover,changes,w,label,bps))
            for d,ret,val,wt in zip(r.index,r.values,e.values,w):
                daily.append({"date":d,"strategy":label,"daily_return":ret,"equity":val,
                              **{f"{k}_weight":wt[k] for k in wt}})
    pd.DataFrame(summaries).to_csv(os.path.join(args.out,"summary.csv"),index=False)
    pd.DataFrame(daily).to_csv(os.path.join(args.out,"daily_equity.csv"),index=False)
    signals=pd.DataFrame({"month":monthly_ratio.index,"SPY_XLU_ratio":ratio.values,
        "base_risk_on":base_signal.reindex(monthly_ratio.index).values,
        "SPY_monthly_RSI14":rsi_spy.reindex(monthly_ratio.index).values,
        "QQQ_monthly_RSI14":rsi_qqq.reindex(monthly_ratio.index).values,
        "QQQ_leads_SPY_RSI":qqq_leads.reindex(monthly_ratio.index).values})
    signals.to_csv(os.path.join(args.out,"monthly_signals.csv"),index=False)
    meta={
      "source_url":args.url,"portfolio_start":args.start,"indicator_warmup_start":str(warm_start),
      "tickers":TICKERS,"signal":"Frozen Candidate A: completed month-end SPY/XLU adjusted-close ratio vs 10 completed months earlier; positive = risk-on, otherwise 75% IEF / 25% XLP.",
      "overlay":"On risk-on months only: hold 100% QQQ if QQQ 14-month Wilder RSI > SPY 14-month Wilder RSI; otherwise hold 100% SPY (Restore Point). Defensive base signal overrides overlay.",
      "rsi":"14 completed monthly observations, arithmetic initial average gain/loss then Wilder recursive smoothing; strict greater-than test; ties revert to SPY.",
      "execution":"Signals use completed month-end data and execute at next common trading-session open. Adjusted open proxy = raw open * adj_close / raw close.",
      "costs_bps_per_side":[float(x) for x in args.costs.split(",") if x.strip()],
      "data_available_tickers":available,
      "paired_baseline":"The same run computes frozen Candidate A (always SPY during base risk-on) and the QQQ Restore Point challenger on the exact same common-session dates and costs.",
      "caveats":["This is an isolated challenger; it does not modify the frozen Candidate A baseline.",
                 "The engine uses the same adjusted-open approximation as the current research pipeline, not an explicit distribution cashflow ledger.",
                 "Initial portfolio position is 100% SPY; first subsequent monthly rebalance follows the first completed in-sample month-end signal."]
    }
    with open(os.path.join(args.out,"methodology.json"),"w") as f: json.dump(meta,f,indent=2)
    print(pd.DataFrame(summaries).to_string(index=False))
    print(json.dumps(meta,indent=2))
if __name__=="__main__": main()
