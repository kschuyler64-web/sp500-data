#!/usr/bin/env python3
"""Evaluate simple monthly environment tags using canonical adjusted-close data.

Tags are known at completed month-end and apply to the following calendar month:
  xlu_lead: XLU/SPY adjusted-close ratio > its value 10 completed months earlier
  ief_duration_lead: IEF/SHY adjusted-close ratio > its value 10 completed months earlier
The four possible combinations are evaluated against next-month ETF returns.
This is a descriptive research layer only; it does not change the existing strategy.
"""
import argparse, json, os
import duckdb
import numpy as np
import pandas as pd

URL = "https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet"
TICKERS = ["SPY", "XLU", "IEF", "SHY"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default=URL)
    ap.add_argument("--start", default="2007-01-01")
    ap.add_argument("--out", default="environment_output")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    con = duckdb.connect()
    con.execute("INSTALL httpfs; LOAD httpfs;")
    q = f"""
      SELECT CAST(date AS DATE) AS date, ticker, adj_close
      FROM read_parquet('{args.url}')
      WHERE ticker IN ('SPY','XLU','IEF','SHY')
        AND date >= DATE '{args.start}'
      ORDER BY date, ticker
    """
    raw = con.execute(q).df()
    if raw.empty:
        raise RuntimeError("No rows returned from canonical source")
    raw["date"] = pd.to_datetime(raw["date"])
    close = raw.pivot(index="date", columns="ticker", values="adj_close").dropna()
    missing = sorted(set(TICKERS) - set(close.columns))
    if missing:
        raise RuntimeError(f"Required canonical tickers missing: {missing}")
    monthly = close.resample("ME").last().dropna()
    xlu_ratio = monthly["XLU"] / monthly["SPY"]
    duration_ratio = monthly["IEF"] / monthly["SHY"]
    tags = pd.DataFrame({
        "xlu_lead": (xlu_ratio > xlu_ratio.shift(10)),
        "ief_duration_lead": (duration_ratio > duration_ratio.shift(10)),
    }, index=monthly.index)
    # Comparisons against an unavailable 10-month lookback evaluate False, not NaN.\n    # Explicitly exclude those warm-up months so they are never mislabeled as SHY-favored.\n    valid = xlu_ratio.shift(10).notna() & duration_ratio.shift(10).notna()\n    tags = tags.loc[valid].copy()
    tags["environment"] = np.select(
        [tags.xlu_lead & tags.ief_duration_lead,
         tags.xlu_lead & ~tags.ief_duration_lead,
         ~tags.xlu_lead & tags.ief_duration_lead],
        ["XLU+IEF leadership", "XLU leadership only", "IEF leadership only"],
        default="Neither (SHY-favored classification)"
    )
    # A month-end classification is applied only to the next calendar month.
    daily = close.pct_change()
    daily["month"] = daily.index.to_period("M")
    tag_map = {idx.to_period("M") + 1: row for idx, row in tags.iterrows()}
    daily["tag_month"] = daily["month"].map(lambda p: tag_map.get(p))
    daily = daily.dropna(subset=["tag_month"])
    daily["environment"] = daily["tag_month"].map(lambda x: x["environment"])
    daily["xlu_lead"] = daily["tag_month"].map(lambda x: bool(x["xlu_lead"]))
    daily["ief_duration_lead"] = daily["tag_month"].map(lambda x: bool(x["ief_duration_lead"]))
    rows = []
    for env, g in daily.groupby("environment", sort=False):
        months = sorted(g["month"].unique())
        for asset in TICKERS:
            # Aggregate daily returns into calendar-month returns before regime statistics.
            mret = (1 + g[asset].fillna(0)).groupby(g["month"]).prod() - 1
            n = len(mret)
            years = n / 12
            growth = float((1 + mret).prod())
            cagr = growth ** (1 / years) - 1 if years > 0 else np.nan
            rows.append({
                "environment": env, "asset": asset, "months": n,
                "mean_monthly_return": float(mret.mean()),
                "annualized_geometric_return": float(cagr),
                "annualized_volatility": float(mret.std(ddof=1) * np.sqrt(12)) if n > 1 else np.nan,
                "positive_month_pct": float((mret > 0).mean()),
                "worst_month": float(mret.min()),
                "best_month": float(mret.max()),
                "compounded_growth_of_1": growth,
            })
    summary = pd.DataFrame(rows)
    summary.to_csv(os.path.join(args.out, "environment_asset_performance.csv"), index=False)
    tags_out = tags.copy()
    tags_out.index.name = "signal_month_end"
    tags_out.to_csv(os.path.join(args.out, "monthly_environment_tags.csv"))
    meta = {
        "source_url": args.url, "start_filter": args.start,
        "first_daily_date": str(close.index.min().date()),
        "last_daily_date": str(close.index.max().date()),
        "tag_start_month": str(tags.index.min().date()),
        "tag_end_month": str(tags.index.max().date()),
        "lookback_months": 10,
        "rules": {
            "xlu_lead": "XLU/SPY adjusted-close ratio > ratio 10 completed months earlier",
            "ief_duration_lead": "IEF/SHY adjusted-close ratio > ratio 10 completed months earlier",
            "application": "Each completed month-end tag applies to the following calendar month"
        },
        "interpretation_caveat": "IEF/SHY relative strength is an observable duration-lead proxy; it does not prove yields are falling. Environment results are descriptive, not a live allocation rule."
    }
    with open(os.path.join(args.out, "methodology.json"), "w") as f:
        json.dump(meta, f, indent=2)
    print(summary.to_string(index=False))
    print("\nDATA:", json.dumps(meta, indent=2))

if __name__ == "__main__":
    main()
