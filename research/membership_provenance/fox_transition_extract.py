from pathlib import Path
import hashlib
import json
import duckdb
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "input"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

targets = ["FOX", "FOXA", "TFCF", "TFCFA", "FOX-201903", "FOXA-201903"]
start = "2019-03-14"
end = "2019-03-22"

con = duckdb.connect()
membership = str(INPUT / "membership_intervals.parquet").replace("'", "''")
members = str(INPUT / "members.parquet").replace("'", "''")
prices = str(INPUT / "prices.parquet").replace("'", "''")
target_sql = ",".join("'" + x + "'" for x in targets)

queries = {
    "fox_membership_intervals.csv": f"""
        SELECT ticker, start, "end"
        FROM read_parquet('{membership}')
        WHERE ticker IN ({target_sql})
        ORDER BY ticker, start
    """,
    "fox_daily_membership_snapshots.csv": f"""
        SELECT date, ticker
        FROM read_parquet('{members}')
        WHERE date BETWEEN DATE '{start}' AND DATE '{end}'
          AND ticker IN ({target_sql})
        ORDER BY date, ticker
    """,
    "fox_price_rows.csv": f"""
        SELECT date, ticker, open, high, low, close, adj_close, dividends,
               stock_splits, source
        FROM read_parquet('{prices}')
        WHERE date BETWEEN DATE '{start}' AND DATE '{end}'
          AND ticker IN ({target_sql})
        ORDER BY ticker, date, source
    """
}

for filename, sql in queries.items():
    df = con.execute(sql).df()
    df.to_csv(OUT / filename, index=False)
    print(f"{filename}: {len(df)} rows")

# Include a compact presence matrix for all tickers and dates in the transition window.
presence = con.execute(f"""
    WITH dates AS (
      SELECT DISTINCT date FROM read_parquet('{members}')
      WHERE date BETWEEN DATE '{start}' AND DATE '{end}'
    ), t AS (SELECT unnest([{target_sql}]) AS ticker)
    SELECT d.date, t.ticker,
           count(m.ticker) > 0 AS is_member
    FROM dates d CROSS JOIN t
    LEFT JOIN read_parquet('{members}') m
      ON m.date=d.date AND m.ticker=t.ticker
    GROUP BY d.date,t.ticker
    ORDER BY d.date,t.ticker
""").df()
presence.to_csv(OUT / "fox_membership_presence_matrix.csv", index=False)

manifest = {
    "audit": "Fox Corp / Twenty-First Century Fox March 2019 membership and ticker transition",
    "date_window": [start, end],
    "target_labels": targets,
    "input_files": {},
    "outputs": {}
}
for p in sorted(INPUT.iterdir()):
    manifest["input_files"][p.name] = {
        "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
        "bytes": p.stat().st_size
    }
for p in sorted(OUT.glob("*.csv")):
    manifest["outputs"][p.name] = {
        "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
        "rows": len(pd.read_csv(p))
    }
(OUT / "manifest.json").write_text(json.dumps(manifest, indent=2))
print(json.dumps(manifest, indent=2))
