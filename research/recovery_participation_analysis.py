#!/usr/bin/env python3
"""Reproduce the 10%+ completed SPY recovery episode comparison.

Usage:
  python recovery_participation_analysis.py --price-csv five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv --ledger-dir extracted/independent_cashflow_audit_package_2026-12-09 --out recovery_results.csv

The ledger directory is supplied by extracting the archived independent cashflow
audit ZIP. No strategy rules are recalculated or modified here.
"""
import argparse
from pathlib import Path
import pandas as pd

FILES = {
    "A": {
        "unfiltered": "A_4pct_1pct_unfiltered_independent_daily_ledger.csv",
        "gated": "A_4pct_1pct_vol20declining3d_independent_daily_ledger.csv",
    },
    "A+QQQ100": {
        "unfiltered": "A+QQQ100_4pct_1pct_unfiltered_independent_daily_ledger.csv",
        "gated": "A+QQQ100_4pct_1pct_vol20declining3d_independent_daily_ledger.csv",
    },
}

def find_episodes(spy, threshold=0.10):
    """Non-overlapping prior-peak -> >=threshold drawdown -> prior-peak recovery."""
    out = []
    peak = float(spy.iloc[0].adj_close)
    peak_date = spy.iloc[0].date
    active = False
    for row in spy.itertuples(index=False):
        date, price = row.date, float(row.adj_close)
        if not active:
            if price >= peak:
                peak, peak_date = price, date
            elif price / peak - 1 <= -threshold:
                active = True
                start_date = peak_date
                trough, trough_date = price, date
        else:
            if price < trough:
                trough, trough_date = price, date
            if price >= peak:
                out.append({
                    "peak_date": start_date,
                    "trough_date": trough_date,
                    "recovery_date": date,
                    "drawdown_pct": 100 * (trough / peak - 1),
                    "SPY_recovery_return_pct": 100 * (price / trough - 1),
                })
                peak, peak_date, active = price, date, False
    # Incomplete terminal drawdown is intentionally excluded from completed episodes.
    return pd.DataFrame(out)

def load_ledger(path):
    x = pd.read_csv(path, parse_dates=["date"]).set_index("date")
    x["equity_weight"] = x["SPY_weight"] + x["QQQ_weight"]
    return x

def first_session(x, threshold):
    q = x[x.equity_weight >= threshold]
    return None if q.empty else int(x.index.get_loc(q.index[0]))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--price-csv", required=True)
    ap.add_argument("--ledger-dir", required=True)
    ap.add_argument("--out", default="recovery_episode_results.csv")
    args = ap.parse_args()
    p = pd.read_csv(args.price_csv)
    spy = p[p.ticker.eq("SPY")][["date", "adj_close"]].drop_duplicates("date")
    spy["date"] = pd.to_datetime(spy.date)
    spy = spy[(spy.date >= "2007-01-03") & (spy.date <= "2026-12-03")].sort_values("date").reset_index(drop=True)
    eps = find_episodes(spy, 0.10)
    ledgers = {}
    for arm, variants in FILES.items():
        ledgers[arm] = {v: load_ledger(Path(args.ledger_dir) / f) for v, f in variants.items()}
    rows = []
    for n, e in eps.iterrows():
        start, end = pd.Timestamp(e.trough_date), pd.Timestamp(e.recovery_date)
        row = {"episode": n + 1, **e.to_dict()}
        for arm, variants in ledgers.items():
            for variant, full in variants.items():
                x = full.loc[start:end]
                nav_return = 100 * (x.NAV.iloc[-1] / x.NAV.iloc[0] - 1)
                row[f"{arm}_{variant}_NAV_return_pct"] = nav_return
                row[f"{arm}_{variant}_avg_equity_weight_pct"] = 100 * x.equity_weight.mean()
                row[f"{arm}_{variant}_sessions_to_50pct"] = first_session(x, 0.50)
                row[f"{arm}_{variant}_sessions_to_90pct"] = first_session(x, 0.90)
        rows.append(row)
    out = pd.DataFrame(rows)
    out.to_csv(args.out, index=False)
    print(out.to_string(index=False))

if __name__ == "__main__":
    main()
