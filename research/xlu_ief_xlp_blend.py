#!/usr/bin/env python3
"""Frozen SPY/XLU signal; compare fixed IEF/XLP defensive allocations.

All candidates use identical SPY/XLU month-end relative momentum and next
common-session-open execution. No dynamic selector and no signal optimization.
"""
import argparse, json, os
import duckdb
import numpy as np
import pandas as pd

URL = "https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet"

def summarize(r, equity, turnover, changes, label, bps, weights):
    years = (r.index[-1] - r.index[0]).days / 365.25
    dd = equity / equity.cummax() - 1
    return {
        "strategy": label, "cost_bps_per_side": bps,
        "start": str(r.index[0].date()), "end": str(r.index[-1].date()),
        "observations": len(r), "ending_value_100k": float(equity.iloc[-1]),
        "CAGR": float((equity.iloc[-1] / equity.iloc[0]) ** (1 / years) - 1),
        "max_drawdown": float(dd.min()),
        "annualized_volatility": float(r.std(ddof=1) * np.sqrt(252)),
        "Sharpe_rf0": float(r.mean() / r.std(ddof=1) * np.sqrt(252)),
        "total_one_way_turnover": float(turnover),
        "allocation_changes": int(changes),
        **{f"average_{k}_weight": float(np.mean([w.get(k, 0) for w in weights]))
           for k in ["SPY", "IEF", "XLP"]},
    }

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--url", default=URL)
    p.add_argument("--start", default="2007-01-01")
    p.add_argument("--costs", default="0,5,10,20")
    p.add_argument("--out", default="ief_xlp_output")
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)
    con = duckdb.connect()
    con.execute("INSTALL httpfs; LOAD httpfs;")
    q = f"""SELECT CAST(date AS DATE) date, ticker, open, close, adj_close
            FROM read_parquet('{a.url}')
            WHERE ticker IN ('SPY','XLU','IEF','XLP')
              AND date >= DATE '{a.start}'
            ORDER BY date, ticker"""
    raw = con.execute(q).df()
    if raw.empty:
        raise RuntimeError("Canonical Parquet returned no rows")
    raw["date"] = pd.to_datetime(raw["date"])
    raw = raw.dropna(subset=["open", "close", "adj_close"])
    raw["adj_open"] = raw["open"] * raw["adj_close"] / raw["close"]
    close = raw.pivot(index="date", columns="ticker", values="adj_close")
    opn = raw.pivot(index="date", columns="ticker", values="adj_open")
    required = {"SPY", "XLU", "IEF", "XLP"}
    if not required.issubset(close.columns):
        raise RuntimeError(f"Missing canonical tickers: {required - set(close.columns)}")

    monthly = close[["SPY", "XLU"]].resample("ME").last().dropna()
    ratio = monthly["SPY"] / monthly["XLU"]
    momentum = ratio / ratio.shift(10) - 1
    signal = dict(zip(monthly.index.to_period("M"), momentum.gt(0).where(momentum.notna())))

    # Require the same complete four-instrument session calendar for every candidate.
    dates = list(close[["SPY", "XLU", "IEF", "XLP"]].dropna().index.intersection(
        opn[["SPY", "XLU", "IEF", "XLP"]].dropna().index))
    if len(dates) < 300:
        raise RuntimeError(f"Insufficient common sessions: {len(dates)}")

    configs = {
        "IEF_100": {"IEF": 1.0},
        "XLP_100": {"XLP": 1.0},
        "IEF75_XLP25": {"IEF": 0.75, "XLP": 0.25},
        "IEF50_XLP50": {"IEF": 0.50, "XLP": 0.50},
    }
    costs = [float(x) for x in a.costs.split(",") if x.strip()]
    summaries, daily = [], []
    keys = ["SPY", "XLU", "IEF", "XLP"]
    for name, defensive_weights in configs.items():
        for bps in costs:
            prev = {"SPY": 1.0, "XLU": 0.0, "IEF": 0.0, "XLP": 0.0}
            wealth = 100000.0
            values, returns, weights = [wealth], [0.0], [prev.copy()]
            turnover, changes = 0.0, 0
            for i in range(1, len(dates)):
                dt, prior = dates[i], dates[i-1]
                target = prev.copy()
                if dt.to_period("M") != prior.to_period("M"):
                    s = signal.get(prior.to_period("M"), np.nan)
                    if pd.notna(s):
                        target = ({"SPY": 1.0, "XLU": 0.0, "IEF": 0.0, "XLP": 0.0}
                                  if bool(s) else
                                  {"SPY": 0.0, "XLU": 0.0, "IEF": 0.0, "XLP": 0.0,
                                   **defensive_weights})
                traded = sum(abs(target[k] - prev[k]) for k in keys)
                if traded > 1e-12:
                    changes += 1
                turnover += traded
                gap = sum(prev[k] * (opn.loc[dt, k] / close.loc[prior, k] - 1)
                          for k in keys if prev[k])
                intraday = sum(target[k] * (close.loc[dt, k] / opn.loc[dt, k] - 1)
                               for k in keys if target[k])
                ret = (1 + gap) * (1 - traded * bps / 10000) * (1 + intraday) - 1
                wealth *= 1 + ret
                values.append(wealth); returns.append(ret); weights.append(target.copy())
                prev = target
            idx = pd.DatetimeIndex(dates)
            r, e = pd.Series(returns, index=idx), pd.Series(values, index=idx)
            label = f"SPY_XLU10m_{name}"
            summaries.append(summarize(r, e, turnover, changes, label, bps, weights))
            for j, dt in enumerate(dates):
                daily.append({
                    "date": dt, "strategy": label, "cost_bps": bps,
                    "equity": values[j], "daily_return": returns[j],
                    **{f"weight_{k}": weights[j].get(k, 0) for k in keys},
                })

    pd.DataFrame(summaries).to_csv(os.path.join(a.out, "summary.csv"), index=False)
    pd.DataFrame(daily).to_csv(os.path.join(a.out, "daily_equity.csv"), index=False)
    methodology = {
        "source_url": a.url, "start_filter": a.start,
        "first_common_session": str(dates[0].date()),
        "last_common_session": str(dates[-1].date()),
        "common_session_rule": "Complete sessions with nonmissing open, close, adj_close for SPY, XLU, IEF, XLP",
        "signal": "Frozen completed month-end SPY/XLU adjusted-close ratio versus 10 completed months earlier; positive => SPY, otherwise defensive allocation",
        "execution": "Next common session open; prior-close/current-open gap on previous weights; current-open/close intraday return on target weights",
        "adjusted_open": "raw open * adj_close / raw close",
        "defensive_allocations": configs,
        "costs_bps_per_side": costs,
        "turnover": "Sum absolute weight changes across SPY, XLU, IEF, XLP; costs applied to that turnover",
        "initial_capital": 100000,
        "dynamic_selector": False,
        "notes": ["Signal and execution convention frozen; no parameter optimization.",
                  "All four allocations use the exact same common-session calendar.",
                  "XLP and IEF are compared as defensive allocations only when SPY/XLU signal is negative."]
    }
    with open(os.path.join(a.out, "methodology.json"), "w") as f:
        json.dump(methodology, f, indent=2)
    print(pd.DataFrame(summaries).to_string(index=False))
    print(json.dumps(methodology, indent=2))

if __name__ == "__main__":
    main()
