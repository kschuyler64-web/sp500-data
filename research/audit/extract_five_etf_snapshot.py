#!/usr/bin/env python3
"""Create an immutable five-ETF raw OHLC/action snapshot for the independent audit."""
from __future__ import annotations
import hashlib, json, os, pathlib, tempfile
from urllib.parse import urlsplit, urlunsplit
from datetime import datetime, timezone
import requests
import duckdb
import pandas as pd
import exchange_calendars as xc

SOURCE_URL = "https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet"
TICKERS = ["SPY", "XLU", "QQQ", "IEF", "XLP"]
DATA_START = "1995-01-01"
PORTFOLIO_START = "2007-01-03"
DATA_END = "2026-12-14"
EXPECTED_SOURCE_SHA256 = "e1e8c9b2223e1253e593884ab57aef9045fba5f56a214c7fe5ac169768c4a799"
OUT = pathlib.Path("independent_audit_snapshot")
OUT.mkdir(exist_ok=True)
PARQUET = pathlib.Path(tempfile.gettempdir()) / "canonical_prices_audit.parquet"

def download_and_hash():
    session = requests.Session()
    head = session.head(SOURCE_URL, allow_redirects=True, timeout=90)
    head.raise_for_status()
    headers = {
        "source_url": SOURCE_URL,
        "resolved_url": head.url,
        "http_status": head.status_code,
        "content_length_header": head.headers.get("Content-Length"),
        "etag": head.headers.get("ETag"),
        "last_modified": head.headers.get("Last-Modified"),
        "content_type": head.headers.get("Content-Type"),
    }
    h = hashlib.sha256()
    size = 0
    with session.get(SOURCE_URL, stream=True, allow_redirects=True, timeout=(60, 300)) as response:
        response.raise_for_status()
        parts = urlsplit(response.url)
        headers["resolved_url"] = urlunsplit((parts.scheme, parts.netloc, parts.path, "", ""))
        headers["http_status"] = response.status_code
        with PARQUET.open("wb") as f:
            for chunk in response.iter_content(chunk_size=8 * 1024 * 1024):
                if chunk:
                    f.write(chunk)
                    h.update(chunk)
                    size += len(chunk)
    headers["downloaded_bytes"] = size
    headers["sha256"] = h.hexdigest()
    return headers

def main():
    retrieval = datetime.now(timezone.utc).isoformat()
    source = download_and_hash()
    if source["sha256"] != EXPECTED_SOURCE_SHA256:
        raise RuntimeError(f"Canonical Parquet hash changed; expected={EXPECTED_SOURCE_SHA256}, actual={source['sha256']}, bytes={source['downloaded_bytes']}, last_modified={source.get('last_modified')}. Stop and review the new source before any audit run.")
    con = duckdb.connect()
    q = f"""
      SELECT CAST(date AS DATE) AS date, ticker, open, high, low, close, volume,
             adj_close, dividends, stock_splits, source
      FROM read_parquet('{PARQUET.as_posix()}')
      WHERE ticker IN ({','.join(repr(x) for x in TICKERS)})
        AND date >= DATE '{DATA_START}'
        AND date <= DATE '{DATA_END}'
      ORDER BY ticker, date
    """
    df = con.execute(q).df()
    con.close()
    if df.empty:
        raise RuntimeError("Canonical Parquet returned no rows.")
    df["date"] = pd.to_datetime(df["date"])
    if df.duplicated(["ticker", "date"]).any():
        raise RuntimeError("Duplicate ticker/date rows.")
    required = ["open", "high", "low", "close", "adj_close"]
    if df[required].isna().any().any() or (df[required] <= 0).any().any():
        raise RuntimeError("Null or nonpositive required price field.")
    if set(df.ticker.unique()) != set(TICKERS):
        raise RuntimeError(f"Ticker set mismatch: {sorted(df.ticker.unique())}")
    cal = xc.get_calendar("XNYS", start=DATA_START, end=DATA_END)
    calendar_rows = []
    for ticker in TICKERS:
        x = df[df.ticker == ticker].sort_values("date")
        expected = pd.DatetimeIndex(cal.sessions_in_range(x.date.min(), pd.Timestamp(DATA_END)))
        if expected.tz is not None:
            expected = expected.tz_localize(None)
        observed = pd.DatetimeIndex(x.date)
        missing = expected.difference(observed)
        extra = observed.difference(expected)
        portfolio_expected = pd.DatetimeIndex(cal.sessions_in_range(pd.Timestamp(PORTFOLIO_START), pd.Timestamp(DATA_END)))
        if portfolio_expected.tz is not None:
            portfolio_expected = portfolio_expected.tz_localize(None)
        portfolio_observed = pd.DatetimeIndex(x.loc[x.date >= PORTFOLIO_START, "date"])
        pmissing = portfolio_expected.difference(portfolio_observed)
        pextra = portfolio_observed.difference(portfolio_expected)
        row = {
            "ticker": ticker, "rows": len(x), "first_date": str(x.date.min().date()),
            "last_date": str(x.date.max().date()), "source_values": ";".join(sorted(x.source.dropna().astype(str).unique())),
            "expected_sessions_from_first_row": len(expected), "missing_sessions": len(missing),
            "extra_sessions": len(extra), "portfolio_expected_sessions": len(portfolio_expected),
            "portfolio_observed_sessions": len(portfolio_observed),
            "portfolio_missing_sessions": len(pmissing), "portfolio_extra_sessions": len(pextra),
            "nonzero_dividend_rows": int((x.dividends.fillna(0) != 0).sum()),
            "nonzero_split_rows": int((x.stock_splits.fillna(0) != 0).sum()),
            "null_volume_rows": int(x.volume.isna().sum()),
        }
        if len(missing) or len(extra) or len(pmissing) or len(pextra):
            raise RuntimeError(f"{ticker} XNYS calendar mismatch: missing={list(missing[:5])}, extra={list(extra[:5])}, portfolio_missing={list(pmissing[:5])}, portfolio_extra={list(pextra[:5])}")
        calendar_rows.append(row)
    # Portfolio period must have exactly 5,019 common sessions for every ticker.
    if any(x["portfolio_observed_sessions"] != 5019 for x in calendar_rows):
        raise RuntimeError("Portfolio window does not contain 5,012 observations for every ticker.")
    splits = df[df.stock_splits.fillna(0) != 0][["date", "ticker", "stock_splits", "source"]].copy()
    splits["date"] = splits.date.dt.strftime("%Y-%m-%d")
    prices_path = OUT / "five_etf_daily_ohlc_actions_1995-01-01_2026-12-14.csv"
    df["date"] = df.date.dt.strftime("%Y-%m-%d")
    df.to_csv(prices_path, index=False, float_format="%.10f")
    calendar_path = OUT / "calendar_validation.csv"
    pd.DataFrame(calendar_rows).to_csv(calendar_path, index=False)
    split_path = OUT / "split_events.csv"
    splits.to_csv(split_path, index=False)
    manifest = {
        "audit": "Leading Candidate A with 100% QQQ-when-leading",
        "retrieved_at_utc": retrieval,
        "source": source,
        "data_window": {"start": DATA_START, "end": DATA_END},
        "portfolio_window": {"start": PORTFOLIO_START, "end": DATA_END},
        "tickers": TICKERS,
        "schema": list(df.columns),
        "expected_xnys_sessions_in_portfolio_window": 5019,
        "calendar_validation": calendar_rows,
        "split_events": splits.to_dict(orient="records"),
        "files": {},
        "notes": [
            "Source OHLC is the canonical Yahoo-source split-adjusted, dividend-excluded basis; do not apply Yahoo split factors to these OHLC prices a second time.",
            "Distribution amounts from issuer ledgers must be converted to this price/share basis using dated split factors before cashflow accounting.",
            "This snapshot is a frozen input extract. It does not itself establish the correctness of issuer distributions or the portfolio engine."
        ]
    }
    for path in [prices_path, calendar_path, split_path]:
        b = path.read_bytes()
        manifest["files"][path.name] = {"bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}
    (OUT / "snapshot_manifest.json").write_text(json.dumps(manifest, indent=2, default=str), encoding="utf-8")
    print(json.dumps({"source_sha256": source["sha256"], "source_bytes": source["downloaded_bytes"], "rows": len(df), "calendar": calendar_rows, "split_events": splits.to_dict(orient="records"), "output_files": manifest["files"]}, indent=2, default=str))

if __name__ == "__main__":
    main()
