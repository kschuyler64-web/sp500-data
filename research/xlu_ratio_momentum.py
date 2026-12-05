#!/usr/bin/env python3
"""Reproduce monthly SPY/XLU relative-strength rotation on canonical prices.parquet.

Signal: at completed month-end, compare SPY/XLU ratio with its value 10
completed months earlier. If ratio is higher, hold SPY; otherwise hold the
specified defensive ETF. Rebalance at the next common trading session OPEN.
Adjusted open is approximated from raw open using the dataset's adj_close/close
factor, so split/dividend adjustments are applied consistently.
"""
import argparse, json, math, os
from datetime import date
import duckdb
import numpy as np
import pandas as pd

DEFAULT_URL = "https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet"
TICKERS = ["SPY", "XLU", "BIL", "SHY", "IEF", "SGOV", "CSHI"]

def metrics(returns, equity, turnover, trades, avg_spy, avg_def, label, cost_bps):
    r = returns.dropna()
    if len(r) == 0:
        return {}
    years = (r.index[-1] - r.index[0]).days / 365.25
    ending = float(equity.iloc[-1])
    cagr = (ending / float(equity.iloc[0])) ** (1 / years) - 1 if years > 0 else np.nan
    peak = equity.cummax()
    dd = equity / peak - 1
    vol = float(r.std(ddof=1) * np.sqrt(252))
    sharpe = float(r.mean() / r.std(ddof=1) * np.sqrt(252)) if r.std(ddof=1) else np.nan
    return {
        "strategy": label, "cost_bps_per_side": cost_bps,
        "start": str(r.index[0].date()), "end": str(r.index[-1].date()),
        "observations": int(len(r)), "ending_value_100k": ending,
        "CAGR": float(cagr), "max_drawdown": float(dd.min()),
        "annualized_volatility": vol, "Sharpe_rf0": sharpe,
        "Calmar": float(cagr / abs(dd.min())) if dd.min() < 0 else np.nan,
        "total_one_way_turnover": float(turnover),
        "allocation_changes": int(trades),
        "average_SPY_weight": float(avg_spy),
        "average_defensive_weight": float(avg_def),
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default=DEFAULT_URL)
    ap.add_argument("--out", default="research_output")
    ap.add_argument("--start", default="2007-01-01")
    ap.add_argument("--costs", default="0,5,10,20")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)

    con = duckdb.connect()
    con.execute("INSTALL httpfs; LOAD httpfs;")
    q = f"""
      SELECT CAST(date AS DATE) AS date, ticker, open, close, adj_close
      FROM read_parquet('{args.url}')
      WHERE ticker IN ('SPY','XLU','BIL','SHY','IEF','SGOV','CSHI')
        AND date >= DATE '{args.start}'
      ORDER BY date, ticker
    """
    raw = con.execute(q).df()
    if raw.empty:
        raise RuntimeError("No rows returned from canonical prices.parquet")
    raw["date"] = pd.to_datetime(raw["date"])
    raw = raw.dropna(subset=["open","close","adj_close"])
    raw["adj_open"] = raw["open"] * raw["adj_close"] / raw["close"]
    close = raw.pivot(index="date", columns="ticker", values="adj_close")
    opn = raw.pivot(index="date", columns="ticker", values="adj_open")
    available = sorted(set(raw["ticker"].unique()))
    if not {"SPY", "XLU"}.issubset(available):
        raise RuntimeError(f"Canonical file lacks required signal tickers SPY/XLU; found {available}")
    monthly = close[["SPY", "XLU"]].resample("ME").last().dropna()
    ratio = monthly["SPY"] / monthly["XLU"]
    momentum = ratio / ratio.shift(10) - 1
    signal = momentum.gt(0).where(momentum.notna())
    signal_by_period = dict(zip(monthly.index.to_period("M"), signal))

    costs = [float(x) for x in args.costs.split(",") if x.strip()]
    rows, equity_rows = [], []
    # Buy-and-hold references are calculated independently for each available ETF.
    for t in [x for x in ["SPY","XLU","BIL","SHY","IEF","SGOV","CSHI"] if x in close.columns]:
        asset = close[t].dropna()
        asset_ret = asset.pct_change().fillna(0.0)
        eq = 100000 * (1 + asset_ret).cumprod()
        rows.append(metrics(asset_ret, eq, 0, 0,
                            1 if t=="SPY" else 0, 0 if t=="SPY" else 1,
                            f"{t} buy-and-hold", 0))

    tested_defensives = []
    for defensive in ["XLU","BIL","SHY","IEF","SGOV","CSHI"]:
        if defensive not in close.columns or defensive not in opn.columns:
            continue
        pair_dates = close[["SPY", defensive]].dropna().index.intersection(
            opn[["SPY", defensive]].dropna().index)
        if len(pair_dates) < 300:
            continue
        tested_defensives.append(defensive)
        for bps in costs:
            w_prev = {"SPY":1.0, defensive:0.0}
            wealth = 100000.0
            rets, vals = [], []
            total_turnover, changes = 0.0, 0
            spy_weights, def_weights = [], []
            dates = list(pair_dates)
            for i, dt in enumerate(dates):
                if i == 0:
                    vals.append(wealth); rets.append(0.0)
                    spy_weights.append(w_prev["SPY"]); def_weights.append(w_prev[defensive])
                    continue
                prev_dt = dates[i-1]
                target = dict(w_prev)
                if dt.to_period("M") != prev_dt.to_period("M"):
                    sig = signal_by_period.get(prev_dt.to_period("M"), np.nan)
                    if pd.notna(sig):
                        target = {"SPY":1.0, defensive:0.0} if bool(sig) else {"SPY":0.0, defensive:1.0}
                turnover = sum(abs(target.get(k,0)-w_prev.get(k,0)) for k in set(target)|set(w_prev))
                if turnover > 1e-12:
                    changes += 1
                total_turnover += turnover
                gap = sum(w_prev.get(t,0) * (opn.loc[dt,t] / close.loc[prev_dt,t] - 1) for t in w_prev)
                intraday = sum(target.get(t,0) * (close.loc[dt,t] / opn.loc[dt,t] - 1) for t in target)
                cost = turnover * bps / 10000.0
                day_ret = (1 + gap) * (1 - cost) * (1 + intraday) - 1
                wealth *= (1 + day_ret)
                rets.append(day_ret); vals.append(wealth)
                spy_weights.append(target.get("SPY",0)); def_weights.append(target.get(defensive,0))
                w_prev = target
            idx = pd.DatetimeIndex(dates)
            r = pd.Series(rets, index=idx)
            e = pd.Series(vals, index=idx)
            row = metrics(r, e, total_turnover, changes,
                          np.mean(spy_weights), np.mean(def_weights),
                          f"SPY/XLU 10m ratio momentum -> {defensive}", bps)
            rows.append(row)
            equity_rows.append(pd.DataFrame({"date":idx, "strategy":f"{defensive}_{bps}bps",
                                             "equity":e.values, "daily_return":r.values,
                                             "SPY_weight":spy_weights, "defensive_weight":def_weights}))
    if not tested_defensives:
        raise RuntimeError(f"No defensive ETF had sufficient paired data. Available tickers: {available}")
    summary = pd.DataFrame(rows)
    summary.to_csv(os.path.join(args.out,"summary.csv"), index=False)
    if equity_rows:
        pd.concat(equity_rows, ignore_index=True).to_csv(os.path.join(args.out,"daily_equity.csv"), index=False)
    meta = {
        "source_url": args.url, "start_filter": args.start,
        "first_common_session": str(raw["date"].min().date()),
        "last_common_session": str(raw["date"].max().date()),
        "available_tickers_in_query": available, "tested_defensives": tested_defensives,
        "signal": "completed month-end SPY/XLU adjusted-close ratio vs 10 completed months earlier; positive => SPY, otherwise defensive",
        "execution": "next common session open; adjusted open = raw open * adj_close / close",
        "costs_bps_per_side": costs,
        "notes": ["This reconstructs the ratio-momentum hypothesis, not an authenticated exact copy of the historical 17.3% result.",
                  "Defensive asset alternatives are separately tested; they are not assumed to be the original defensive instrument.",
                  "SPY/XLU signal uses adjusted close ratio; return valuation uses adjusted open and adjusted close."]
    }
    with open(os.path.join(args.out,"methodology.json"),"w") as f: json.dump(meta,f,indent=2)
    print(summary.to_string(index=False))
    print("\nDATA:", json.dumps(meta, indent=2))

if __name__ == "__main__":
    main()
