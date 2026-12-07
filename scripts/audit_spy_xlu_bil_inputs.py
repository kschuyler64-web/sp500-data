from pathlib import Path
import json
from io import BytesIO
import requests
import yfinance as yf
import duckdb
import pandas as pd
import pandas_market_calendars as mcal

URL = "https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet"
OUT = Path("audit_output")
OUT.mkdir(exist_ok=True)

con = duckdb.connect()
con.execute("INSTALL httpfs")
con.execute("LOAD httpfs")
con.execute("SET enable_progress_bar=false")
q = f"""
SELECT date, ticker, open, close, adj_close, dividends, stock_splits, source
FROM read_parquet('{URL}')
WHERE ticker IN ('SPY','XLU','BIL')
ORDER BY ticker, date
"""
df = con.execute(q).df()
if df.empty:
    raise SystemExit("No SPY/XLU/BIL rows returned from canonical release")
df["date"] = pd.to_datetime(df["date"]).dt.tz_localize(None)
for c in ["open","close","adj_close","dividends","stock_splits"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")
if df.duplicated(["ticker","date"]).any():
    raise SystemExit("Duplicate ticker/date rows found")

cal = mcal.get_calendar("NYSE")
summaries = []
normalized = []
for ticker, g in df.groupby("ticker", sort=True):
    g = g.sort_values("date").copy().reset_index(drop=True)
    start, end = g.date.min(), g.date.max()
    expected = pd.DatetimeIndex(cal.schedule(start_date=start.date(), end_date=end.date()).index)
    actual = pd.DatetimeIndex(g.date)
    missing = expected.difference(actual)
    unexpected = actual.difference(expected)
    sources = sorted(g.source.dropna().astype(str).unique().tolist())
    source_counts = g.source.astype(str).value_counts().to_dict()
    split = g.stock_splits.fillna(0).replace(0,1)
    split_days = int((split != 1).sum())
    dividend_days = int((g.dividends.fillna(0) != 0).sum())
    basis = "UNKNOWN"
    signal_close = pd.Series(float("nan"), index=g.index)
    split_open = pd.Series(float("nan"), index=g.index)
    if len(sources) == 1 and sources[0].lower() == "yahoo":
        basis = "already_split_adjusted"
        signal_close = g.close.copy()
        split_open = g.open.copy()
    elif len(sources) == 1 and sources[0].lower() in {"tiingo","wiki","crsp"}:
        basis = "as_traded_requires_split_restatement"
        future_split = (1.0 / split).iloc[::-1].shift(1).fillna(1.0).cumprod().iloc[::-1]
        signal_close = g.close * future_split
        split_open = g.open * future_split
    elif len(sources) > 1:
        basis = "mixed_source_fail_closed"
    g["signal_close_split_adj"] = signal_close
    g["open_split_adj"] = split_open
    # This is a candidate total-return execution proxy only; action reconciliation is separate.
    g["adj_open_proxy"] = g.open * g.adj_close / g.close
    normalized.append(g)
    summaries.append({
        "ticker": ticker, "rows": int(len(g)), "first_date": str(start.date()),
        "last_date": str(end.date()), "source_values": sources,
        "source_counts": source_counts, "price_basis": basis,
        "missing_XNYS_sessions": int(len(missing)),
        "first_missing_sessions": [str(x.date()) for x in missing[:10]],
        "unexpected_non_XNYS_dates": int(len(unexpected)),
        "split_events": split_days, "dividend_events": dividend_days,
        "null_price_rows": int(g[["open","close","adj_close"]].isna().any(axis=1).sum()),
        "nonpositive_price_rows": int((g[["open","close","adj_close"]] <= 0).any(axis=1).sum())
    })

out = pd.concat(normalized, ignore_index=True)
out.to_csv(OUT / "spy_xlu_bil_source_audit.csv", index=False)
# Attempt to retrieve the official State Street historical distribution workbook.
# This is an input-provenance check only; it does not generate strategy returns.
ssga_status = {"url": "https://www.ssga.com/library-content/products/fund-data/etfs/us/spdr-etf-historical-distributions.xlsx"}
try:
    resp = requests.get(ssga_status["url"], headers={"User-Agent": "Mozilla/5.0 research data audit"}, timeout=45)
    ssga_status["http_status"] = int(resp.status_code)
    ssga_status["content_type"] = resp.headers.get("Content-Type", "")
    ssga_status["bytes"] = len(resp.content)
    if resp.status_code == 200 and resp.content[:2] == b"PK":
        xls = pd.ExcelFile(BytesIO(resp.content), engine="openpyxl")
        ssga_status["sheets"] = xls.sheet_names
        bil_rows = []
        for sheet in xls.sheet_names:
            frame = pd.read_excel(xls, sheet_name=sheet, dtype=str)
            if "TICKER" in frame.columns:
                part = frame.loc[frame["TICKER"].astype(str).str.upper().eq("BIL")].copy()
                if not part.empty:
                    part.insert(0, "source_sheet", sheet)
                    bil_rows.append(part)
        if bil_rows:
            bil = pd.concat(bil_rows, ignore_index=True)
            bil.to_csv(OUT / "ssga_bil_distribution_rows.csv", index=False)
            ssga_status["bil_rows_found"] = int(len(bil))
            ssga_status["bil_unique_exdates"] = int(bil["EX-DATE"].nunique())
        else:
            ssga_status["bil_rows_found"] = 0
        (OUT / "ssga_historical_distributions.xlsx").write_bytes(resp.content)
    else:
        ssga_status["error"] = "Workbook was not returned as an XLSX file."
except Exception as exc:
    ssga_status["error"] = f"{type(exc).__name__}: {exc}"

# Independent BIL price/action cross-check from Yahoo Finance.
yahoo_status = {"ticker": "BIL", "start": "2007-05-30", "end_exclusive": "2026-12-05"}
try:
    hist = yf.Ticker("BIL").history(start="2007-05-30", end="2026-12-05", auto_adjust=False, actions=True)
    if hist.empty:
        yahoo_status["error"] = "Yahoo returned no BIL history."
    else:
        hist.index = pd.to_datetime(hist.index).tz_localize(None)
        hist.index.name = "date"
        hist.to_csv(OUT / "yahoo_bil_history.csv")
        yahoo_status.update({
            "rows": int(len(hist)),
            "first_date": str(hist.index.min().date()),
            "last_date": str(hist.index.max().date()),
            "columns": list(hist.columns),
            "dividend_rows": int(hist["Dividends"].fillna(0).ne(0).sum()) if "Dividends" in hist else None,
            "split_rows": int(hist["Stock Splits"].fillna(0).ne(0).sum()) if "Stock Splits" in hist else None
        })
except Exception as exc:
    yahoo_status["error"] = f"{type(exc).__name__}: {exc}"

report = {
    "source_url": URL,
    "extracted_at_utc": pd.Timestamp.utcnow().isoformat(),
    "rows": int(len(df)),
    "tickers_found": sorted(df.ticker.unique().tolist()),
    "summary": summaries,
    "ssga_official_workbook_attempt": ssga_status,
    "yahoo_bil_price_crosscheck": yahoo_status,
    "important_limit": "This is a source/calendar inventory only. It does not validate distributions, calculate strategy returns, or authorize performance claims."
}
(OUT / "input_audit.json").write_text(json.dumps(report, indent=2, default=str))
print(json.dumps(report, indent=2, default=str))
