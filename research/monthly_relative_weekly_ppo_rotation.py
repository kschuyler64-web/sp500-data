#!/usr/bin/env python3
"""Exploratory month-end relative weekly PPO rotation: QQQ/DIA/SPY vs IEF.

At each completed calendar month-end, use the latest completed W-FRI bar
available by that month-end. Calculate weekly PPO(12,26,9) for QQQ, DIA,
SPY and IEF. Hold the ETF with the highest PPO signal line. The allocation
changes at the next common trading session open. IEF is a peer/control and
can be selected as the defensive holding when its PPO signal line is highest.

This is an intentionally simple exploratory test using adjusted-close and
adjusted-open proxy prices from the canonical Parquet dataset. It does not
use the issuer distribution cashflow ledger.
"""
import argparse, hashlib, json, os
from datetime import datetime, timezone
import duckdb
import numpy as np
import pandas as pd

URL = "https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet"
TICKERS = ["QQQ", "DIA", "SPY", "IEF"]

def perf(label, daily_returns, equity, turnover, changes, start, end, bps):
    r = pd.Series(daily_returns, index=equity.index)
    years = (equity.index[-1] - equity.index[0]).days / 365.25
    sd = r.iloc[1:].std(ddof=1)
    return {
        "strategy": label, "start": str(equity.index[0].date()),
        "end": str(equity.index[-1].date()), "observations": len(equity),
        "ending_value_100k": float(equity.iloc[-1]),
        "CAGR": float((equity.iloc[-1] / 100000.0) ** (1 / years) - 1),
        "max_drawdown": float((equity / equity.cummax() - 1).min()),
        "annualized_volatility": float(sd * np.sqrt(252)),
        "Sharpe_rf0": float(r.iloc[1:].mean() / sd * np.sqrt(252)) if sd else np.nan,
        "one_way_turnover": float(turnover), "allocation_changes": int(changes),
        "cost_bps_per_traded_side": bps
    }

def ppo_signal(weekly_close):
    out = {}
    for ticker in TICKERS:
        s = weekly_close[ticker].astype(float)
        ema12 = s.ewm(span=12, adjust=False, min_periods=12).mean()
        ema26 = s.ewm(span=26, adjust=False, min_periods=26).mean()
        ppo = 100.0 * (ema12 - ema26) / ema26
        signal = ppo.ewm(span=9, adjust=False, min_periods=9).mean()
        out[ticker] = signal
    return pd.DataFrame(out)

def run_rotation(close, opn, month_signal, dates, bps):
    weights = {t: 0.0 for t in TICKERS}
    wealth = 100000.0
    eq, rets, wrows = [], [], []
    turnover_total, changes = 0.0, 0
    for i, dt in enumerate(dates):
        target = weights.copy()
        if i == 0:
            prior_period = (dt - pd.offsets.BDay(1)).to_period("M")
            winner = month_signal.get(prior_period)
            if winner is None:
                raise RuntimeError(f"No completed prior-month signal available for initial session {dt.date()}")
            target = {t: float(t == winner) for t in TICKERS}
        elif dt.to_period("M") != dates[i-1].to_period("M"):
            prior_period = dates[i-1].to_period("M")
            winner = month_signal.get(prior_period)
            if winner is not None:
                target = {t: float(t == winner) for t in TICKERS}
        turnover = sum(abs(target[t] - weights[t]) for t in TICKERS)
        if turnover > 1e-12:
            changes += 1
        turnover_total += turnover
        if i == 0:
            gap = 0.0
        else:
            prev = dates[i-1]
            gap = sum(weights[t] * (opn.loc[dt,t] / close.loc[prev,t] - 1.0) for t in TICKERS)
        intraday = sum(target[t] * (close.loc[dt,t] / opn.loc[dt,t] - 1.0) for t in TICKERS)
        cost = turnover * bps / 10000.0
        dayret = (1.0 + gap) * (1.0 - cost) * (1.0 + intraday) - 1.0
        wealth *= 1.0 + dayret
        eq.append(wealth); rets.append(dayret); wrows.append(target.copy())
        weights = target
    idx = pd.DatetimeIndex(dates)
    equity = pd.Series(eq, index=idx)
    daily = pd.DataFrame({"date": idx, "daily_return": rets, "equity": eq})
    for t in TICKERS:
        daily[t + "_weight"] = [x[t] for x in wrows]
    return perf("Monthly relative weekly PPO rotation", rets, equity, turnover_total, changes, dates[0], dates[-1], bps), daily, equity

def run_buy_hold(ticker, close, opn, dates, bps):
    wealth = 100000.0
    eq, rets = [], []
    for i, dt in enumerate(dates):
        cost = (bps / 10000.0) if i == 0 else 0.0
        gap = 0.0 if i == 0 else opn.loc[dt,ticker] / close.loc[dates[i-1],ticker] - 1.0
        intraday = close.loc[dt,ticker] / opn.loc[dt,ticker] - 1.0
        dayret = (1.0 + gap) * (1.0 - cost) * (1.0 + intraday) - 1.0
        wealth *= 1.0 + dayret
        eq.append(wealth); rets.append(dayret)
    equity = pd.Series(eq, index=pd.DatetimeIndex(dates))
    return perf(ticker + " buy-and-hold", rets, equity, 1.0, 0, dates[0], dates[-1], bps)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", default="2007-01-03")
    ap.add_argument("--end", default="2026-12-07")
    ap.add_argument("--cost-bps", type=float, default=5.0)
    ap.add_argument("--out", default="ppo_rotation_output")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    start, end = pd.Timestamp(a.start), pd.Timestamp(a.end)
    warm = (start - pd.DateOffset(years=3)).date()
    con = duckdb.connect()
    con.execute("INSTALL httpfs; LOAD httpfs;")
    raw = con.execute(f"""
        SELECT CAST(date AS DATE) AS date, ticker, open, close, adj_close, source
        FROM read_parquet('{URL}')
        WHERE ticker IN ('QQQ','DIA','SPY','IEF')
          AND date >= DATE '{warm}' AND date <= DATE '{end.date()}'
        ORDER BY date, ticker
    """).df()
    if raw.empty:
        raise RuntimeError("Canonical Parquet query returned no rows")
    raw["date"] = pd.to_datetime(raw["date"])
    if raw.duplicated(["date","ticker"]).any():
        raise RuntimeError("Duplicate date/ticker rows")
    raw["adj_open"] = raw["open"] * raw["adj_close"] / raw["close"]
    close_all = raw.pivot(index="date", columns="ticker", values="adj_close")
    open_all = raw.pivot(index="date", columns="ticker", values="adj_open")
    common = close_all.dropna(subset=TICKERS).index.intersection(open_all.dropna(subset=TICKERS).index)
    close = close_all.loc[common, TICKERS].sort_index()
    opn = open_all.loc[common, TICKERS].sort_index()
    close = close[(close.index >= pd.Timestamp(warm)) & (close.index <= end)]
    opn = opn.reindex(close.index)
    if len(close) < 500:
        raise RuntimeError(f"Insufficient common sessions: {len(close)}")
    weekly = close.resample("W-FRI").last().dropna()
    signals = ppo_signal(weekly)
    # Latest fully completed weekly observation available by each calendar month-end.
    month_signals = []
    month_signal = {}
    periods = sorted(set(close.loc[close.index >= start].index.to_period("M")))
    for period in periods:
        month_sessions = close.index[close.index.to_period("M") == period]
        if len(month_sessions) == 0:
            continue
        month_last = month_sessions.max()
        available = signals.loc[signals.index <= month_last].dropna(how="any")
        if available.empty:
            continue
        signal_date = available.index[-1]
        vals = available.iloc[-1]
        winner = str(vals.idxmax())
        month_signal[period] = winner
        row = {"month": str(period), "signal_week_ending": str(signal_date.date()), "selected": winner}
        for t in TICKERS:
            row[t + "_ppo_signal"] = float(vals[t])
        month_signals.append(row)
    dates = close.index[(close.index >= start) & (close.index <= end)]
    # Ensure next-session allocation can be made from a completed prior month.
    first_period = (dates[0] - pd.offsets.BDay(1)).to_period("M")
    if first_period not in month_signal:
        raise RuntimeError(f"Missing initial signal for {first_period}")
    summary, daily, equity = run_rotation(close, opn, month_signal, dates, a.cost_bps)
    summaries = [summary]
    for t in TICKERS:
        summaries.append(run_buy_hold(t, close, opn, dates, a.cost_bps))
    pd.DataFrame(summaries).to_csv(os.path.join(a.out, "summary.csv"), index=False)
    daily.to_csv(os.path.join(a.out, "daily_equity.csv"), index=False)
    pd.DataFrame(month_signals).to_csv(os.path.join(a.out, "monthly_signals.csv"), index=False)
    # Allocation changes, including the prior and new holdings.
    alloc = daily.loc[daily[[t+"_weight" for t in TICKERS]].diff().abs().sum(axis=1) > 0,
                      ["date"] + [t+"_weight" for t in TICKERS]]
    alloc.to_csv(os.path.join(a.out, "allocation_changes.csv"), index=False)
    meta = {
        "source_url": URL, "retrieval_time_utc": datetime.now(timezone.utc).isoformat(),
        "start": a.start, "end": a.end, "warmup_start": str(warm),
        "tickers": TICKERS, "raw_rows": int(len(raw)), "common_sessions": int(len(close)),
        "rows_by_ticker": {k:int(v) for k,v in raw.groupby("ticker").size().items()},
        "method": "Weekly PPO(12,26,9): PPO=100*(EMA12-EMA26)/EMA26; signal=EMA9(PPO). At each calendar month-end, take the latest completed W-FRI signal row available by that date. Select the ETF with the highest PPO signal line among QQQ, DIA, SPY, IEF. No ranking buffer or discretionary override.",
        "execution": "Signal formed at month-end; target changes at next common trading session open. Adjusted open proxy = raw open * adj_close / raw close. No forward filling; common complete sessions only.",
        "cost": f"{a.cost_bps} bps per traded side, applied to sum absolute changes in portfolio weights; initial entry charged one side.",
        "initial_capital": 100000,
        "accounting_caveat": "Exploratory adjusted-price approximation; not explicit distribution cashflow accounting. User authorized imperfect data for this test.",
        "selection_rule": "Highest weekly PPO signal line wins. IEF is treated symmetrically as a fourth candidate and serves as the defensive control. The holding changes only when another ETF's signal line becomes higher."
    }
    with open(os.path.join(a.out, "methodology.json"), "w") as f:
        json.dump(meta, f, indent=2)
    manifest = {}
    for fn in ["summary.csv","daily_equity.csv","monthly_signals.csv","allocation_changes.csv","methodology.json"]:
        data = open(os.path.join(a.out,fn),"rb").read()
        manifest[fn] = {"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()}
    with open(os.path.join(a.out,"output_hashes.json"),"w") as f:
        json.dump(manifest,f,indent=2)
    print(pd.DataFrame(summaries).to_string(index=False))
    print("Common sessions:", len(close), "Weekly bars:", len(weekly), "Month-end signals:", len(month_signals))
if __name__ == "__main__":
    main()
