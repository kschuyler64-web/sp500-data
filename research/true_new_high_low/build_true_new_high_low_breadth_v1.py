#!/usr/bin/env python3
"""Build S&P 500 constituent 52-week new-high/new-low breadth.

A new high/low requires a strict break of the prior 251 *SPY trading sessions*.
The rolling window is keyed to a canonical SPY-session ordinal (DuckDB RANGE),
not a ticker's own row count. A constituent is eligible only when all 251
prior SPY sessions have valid split-adjusted high and low observations.

One dominant source per ticker is selected (maximum row count, alphabetical
tie-break), matching the earlier source-selection convention. The report keeps
price coverage and full-lookback eligibility coverage separate.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path

import duckdb
import pandas as pd


def sha256(path: str | Path) -> str:
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--prices", required=True)
    ap.add_argument("--membership", required=True)
    ap.add_argument("--recycled", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--source-report", required=True)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--min-coverage", type=float, default=0.95)
    a = ap.parse_args()

    prices = Path(a.prices)
    membership = Path(a.membership)
    recycled = Path(a.recycled)
    con = duckdb.connect()
    p = prices.resolve().as_posix().replace("'", "''")
    m = membership.resolve().as_posix().replace("'", "''")
    r = recycled.resolve().as_posix().replace("'", "''")

    con.execute(f"""
      CREATE TEMP VIEW p_raw AS
      SELECT CAST(date AS DATE) AS date, UPPER(ticker) AS ticker,
             CAST(high AS DOUBLE) AS raw_high,
             CAST(low AS DOUBLE) AS raw_low,
             CAST(stock_splits AS DOUBLE) AS stock_splits,
             CAST(source AS VARCHAR) AS source
      FROM read_parquet('{p}')
      WHERE high > 0 AND low > 0
    """)
    con.execute("""
      CREATE TEMP VIEW source_choice AS
      SELECT ticker, source, n,
             ROW_NUMBER() OVER (
               PARTITION BY ticker ORDER BY n DESC, source ASC
             ) AS rn
      FROM (
        SELECT ticker, source, COUNT(*) AS n
        FROM p_raw GROUP BY ticker, source
      )
    """)
    sources = con.execute("""
      SELECT ticker, source, n AS source_rows
      FROM source_choice WHERE rn=1 ORDER BY ticker
    """).df()
    sources.to_csv(a.source_report, index=False)

    con.execute("""
      CREATE TEMP VIEW chosen AS
      SELECT p.* FROM p_raw p
      JOIN source_choice s USING (ticker, source)
      WHERE s.rn=1
    """)
    dup = con.execute("""
      SELECT ticker, date, COUNT(*) AS n FROM chosen
      GROUP BY ticker, date HAVING COUNT(*)>1 LIMIT 10
    """).fetchall()
    if dup:
        raise RuntimeError(f"Duplicate ticker/date rows after source selection: {dup}")

    con.execute(f"""
      CREATE TEMP VIEW membership AS
      SELECT UPPER(ticker) AS ticker,
             CAST(start AS DATE) AS member_start,
             CAST("end" AS DATE) AS member_end
      FROM read_parquet('{m}')
    """)
    con.execute(f"""
      CREATE TEMP VIEW recycled AS
      SELECT DISTINCT UPPER(ticker) AS ticker
      FROM read_csv_auto('{r}')
    """)

    # Yahoo OHLC is already split-adjusted; other sources are adjusted using
    # subsequent split events, consistent with the established breadth builder.
    con.execute("""
      CREATE TEMP VIEW split_adjusted AS
      SELECT *,
        CASE WHEN LOWER(source)='yahoo' THEN raw_high
             ELSE raw_high / split_back_factor END AS high_px,
        CASE WHEN LOWER(source)='yahoo' THEN raw_low
             ELSE raw_low / split_back_factor END AS low_px
      FROM (
        SELECT *,
          EXP(COALESCE(
            SUM(LN(CASE WHEN stock_splits IS NULL OR stock_splits<=0
                        THEN 1.0 ELSE stock_splits END))
            OVER (
              PARTITION BY ticker ORDER BY date
              ROWS BETWEEN 1 FOLLOWING AND UNBOUNDED FOLLOWING
            ), 0.0
          )) AS split_back_factor
        FROM chosen
      ) q
    """)

    # Canonical session ordinal comes only from the selected SPY price series.
    con.execute("""
      CREATE TEMP VIEW trading_calendar AS
      SELECT date,
             ROW_NUMBER() OVER (ORDER BY date) AS session_idx
      FROM (SELECT DISTINCT date FROM chosen WHERE ticker='SPY')
    """)
    con.execute("""
      CREATE TEMP VIEW price_calendar AS
      SELECT x.*, c.session_idx
      FROM split_adjusted x
      JOIN trading_calendar c USING (date)
    """)

    # RANGE on SPY session ordinal guarantees the lookback is exactly the
    # preceding 251 market sessions. Missing ticker bars reduce hist_prev251.
    con.execute("""
      CREATE TEMP VIEW extremes AS
      SELECT *,
        COUNT(high_px) OVER (
          PARTITION BY ticker ORDER BY session_idx
          RANGE BETWEEN 251 PRECEDING AND 1 PRECEDING
        ) AS hist_prev251,
        MAX(high_px) OVER (
          PARTITION BY ticker ORDER BY session_idx
          RANGE BETWEEN 251 PRECEDING AND 1 PRECEDING
        ) AS prev251_high,
        MIN(low_px) OVER (
          PARTITION BY ticker ORDER BY session_idx
          RANGE BETWEEN 251 PRECEDING AND 1 PRECEDING
        ) AS prev251_low
      FROM price_calendar
    """)

    con.execute("""
      CREATE TEMP VIEW expected_members AS
      SELECT c.date, c.session_idx, m.ticker
      FROM trading_calendar c
      JOIN membership m
        ON c.date >= m.member_start
       AND (m.member_end IS NULL OR c.date < m.member_end)
      LEFT JOIN recycled r USING (ticker)
      WHERE r.ticker IS NULL
    """)
    con.execute("""
      CREATE TEMP VIEW member_daily AS
      SELECT e.date, e.session_idx, e.ticker,
             x.high_px, x.low_px, x.hist_prev251,
             CASE WHEN x.hist_prev251=251 AND x.high_px>x.prev251_high
                  THEN 1 ELSE 0 END AS is_new_high,
             CASE WHEN x.hist_prev251=251 AND x.low_px<x.prev251_low
                  THEN 1 ELSE 0 END AS is_new_low
      FROM expected_members e
      LEFT JOIN extremes x
        ON e.ticker=x.ticker AND e.date=x.date
    """)
    dup = con.execute("""
      SELECT date, ticker, COUNT(*) AS n FROM member_daily
      GROUP BY date, ticker HAVING COUNT(*)>1 LIMIT 10
    """).fetchall()
    if dup:
        raise RuntimeError(f"Overlapping membership intervals: {dup}")

    d = con.execute("""
      SELECT date,
        COUNT(*) AS active_members,
        COUNT(high_px) AS priced_members,
        COUNT(*)-COUNT(high_px) AS missing_expected_member_bars,
        COUNT(*) FILTER (WHERE hist_prev251=251) AS eligible_252_members,
        COUNT(*) FILTER (
          WHERE high_px IS NOT NULL AND (hist_prev251 IS NULL OR hist_prev251<251)
        ) AS priced_but_ineligible_lookback_members,
        COUNT(*) FILTER (WHERE is_new_high=1) AS new_52w_highs,
        COUNT(*) FILTER (WHERE is_new_low=1) AS new_52w_lows,
        COUNT(*) FILTER (WHERE is_new_high=1)
          - COUNT(*) FILTER (WHERE is_new_low=1) AS net_new_highs,
        1.0*COUNT(high_px)/NULLIF(COUNT(*),0) AS price_coverage,
        1.0*COUNT(*) FILTER (WHERE hist_prev251=251)
          /NULLIF(COUNT(*),0) AS eligible_coverage,
        100.0*COUNT(*) FILTER (WHERE is_new_high=1)
          /NULLIF(COUNT(*) FILTER (WHERE hist_prev251=251),0) AS pct_new_highs,
        100.0*COUNT(*) FILTER (WHERE is_new_low=1)
          /NULLIF(COUNT(*) FILTER (WHERE hist_prev251=251),0) AS pct_new_lows,
        CASE WHEN date<=DATE '2019-01-11'
             THEN 'historical_components_file_era'
             ELSE 'wikipedia_change_log_bridge_era' END
          AS membership_provenance_era
      FROM member_daily
      GROUP BY date ORDER BY date
    """).df()

    d["coverage_flag"] = d.price_coverage.ge(a.min_coverage)
    d["eligible_coverage_flag"] = d.eligible_coverage.ge(a.min_coverage)
    d.to_csv(a.output, index=False, date_format="%Y-%m-%d")

    manifest = {
      "prices_sha256": sha256(prices),
      "membership_sha256": sha256(membership),
      "recycled_sha256": sha256(recycled),
      "rows": int(len(d)),
      "first_date": str(d.date.min().date()),
      "last_date": str(d.date.max().date()),
      "min_price_coverage": float(d.price_coverage.min()),
      "min_eligible_coverage": float(d.eligible_coverage.min()),
      "days_below_min_coverage": int((~d.coverage_flag).sum()),
      "days_below_eligible_coverage": int((~d.eligible_coverage_flag).sum()),
      "max_missing_expected_member_bars": int(d.missing_expected_member_bars.max()),
      "max_priced_but_ineligible_lookback_members":
          int(d.priced_but_ineligible_lookback_members.max()),
      "source_counts": sources.source.value_counts().to_dict(),
      "definition": (
        "Strict daily high above prior 251 SPY trading-session highs / "
        "daily low below prior 251 SPY trading-session lows, split-adjusted. "
        "A member is eligible only with valid high/low observations on all "
        "251 prior SPY sessions."
      ),
      "lookback_method": (
        "Canonical SPY trading-session ordinal with RANGE 251 PRECEDING "
        "AND 1 PRECEDING; missing ticker sessions are not forward-filled."
      ),
      "membership_provenance": (
        "Historical components file through 2019-01-11; "
        "Wikipedia change-log bridge thereafter."
      ),
      "limitations": (
        "No portfolio backtest. Exclude dates below either coverage threshold. "
        "Post-2019 membership provenance remains provisional pending official "
        "S&P DJI reconciliation. Source selection remains maximum row count "
        "with alphabetical tie-break and requires a separate sensitivity audit."
      )
    }
    Path(a.manifest).write_text(json.dumps(manifest, indent=2))
    print(json.dumps(manifest, indent=2))
    con.close()


if __name__ == "__main__":
    main()
