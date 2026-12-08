#!/usr/bin/env python3
"""Compare issuer SPY/QQQ distributions with canonical Parquet action rows."""
from __future__ import annotations
import csv, json, pathlib, urllib.request, hashlib
import duckdb

ROOT=pathlib.Path(".")
DATA=pathlib.Path("validation_inputs")
DATA.mkdir(exist_ok=True)
parquet=DATA/"prices.parquet"
url="https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet"
if not parquet.exists():
    urllib.request.urlretrieve(url,parquet)
con=duckdb.connect()
con.execute("INSTALL parquet; LOAD parquet;")
schema=con.execute(f"DESCRIBE SELECT * FROM read_parquet('{parquet.as_posix()}')").fetchall()
columns={r[0] for r in schema}
required={"date","ticker","dividends","stock_splits","source"}
missing=required-columns
if missing: raise RuntimeError(f"Canonical Parquet missing expected columns: {sorted(missing)}")
actions=con.execute(f"""
 SELECT CAST(date AS VARCHAR) AS date, ticker,
        CAST(dividends AS DOUBLE) AS dividends,
        CAST(stock_splits AS DOUBLE) AS stock_splits,
        CAST(source AS VARCHAR) AS source
 FROM read_parquet('{parquet.as_posix()}')
 WHERE ticker IN ('SPY','QQQ')
   AND (COALESCE(dividends,0) <> 0 OR COALESCE(stock_splits,0) <> 0)
 ORDER BY ticker,date
""").df()
out=pathlib.Path("issuer_parquet_reconciliation"); out.mkdir(exist_ok=True)
actions_path=out/"SPY_QQQ_parquet_corporate_actions.csv"
actions.to_csv(actions_path,index=False)
results=[]
for ticker in ("SPY","QQQ"):
    if ticker=="SPY":
        p=ROOT/"spy_ssga_official_distribution_audit"/"SPY_SSGA_official_distributions.csv"
    else:
        p=ROOT/"qqq_invesco_distribution_audit"/"QQQ_Invesco_official_distributions.csv"
    if not p.exists(): raise RuntimeError(f"Missing issuer ledger: {p}")
    with p.open(newline="",encoding="utf-8") as f: ledger=list(csv.DictReader(f))
    issuer={r["ex_date"]:float(r["amount_per_share"]) for r in ledger}
    market=actions[actions.ticker==ticker]
    parquet_events={str(r.date)[:10]:float(r.dividends) for r in market.itertuples() if float(r.dividends or 0)!=0}
    split_events=[{"date":str(r.date)[:10],"split":float(r.stock_splits)} for r in market.itertuples() if float(r.stock_splits or 0)!=0]
    all_dates=sorted(set(issuer)|set(parquet_events))
    rows=[]
    for d in all_dates:
        iv=issuer.get(d); pv=parquet_events.get(d)
        rows.append({
          "ticker":ticker,"ex_date":d,"issuer_amount":iv,"parquet_dividend":pv,
          "difference_issuer_minus_parquet":None if iv is None or pv is None else iv-pv,
          "status":"match" if iv is not None and pv is not None and abs(iv-pv)<0.000001 else
                   "amount_mismatch" if iv is not None and pv is not None else
                   "issuer_only" if iv is not None else "parquet_only"
        })
    fp=out/f"{ticker}_issuer_vs_parquet.csv"
    with fp.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    issuer_dates=set(issuer); parquet_dates=set(parquet_events)
    results.append({
      "ticker":ticker,"issuer_rows":len(issuer),"issuer_first_date":min(issuer_dates),
      "issuer_last_date":max(issuer_dates),"parquet_event_rows":len(parquet_events),
      "matched_dates":len(issuer_dates&parquet_dates),"issuer_only_dates":sorted(issuer_dates-parquet_dates),
      "parquet_only_dates":sorted(parquet_dates-issuer_dates),
      "amount_mismatch_count":sum(x["status"]=="amount_mismatch" for x in rows),
      "exact_amount_match_count":sum(x["status"]=="match" for x in rows),
      "split_events":split_events,
      "source_labels":sorted(set(market.source.astype(str).tolist()))
    })
manifest={
 "canonical_parquet_url":url,"parquet_bytes":parquet.stat().st_size,
 "parquet_sha256":hashlib.sha256(parquet.read_bytes()).hexdigest(),
 "reconciliation":results,
 "notes":[
  "Comparison uses raw issuer per-share distribution amounts and the canonical Parquet dividends action field.",
  "A mismatch may reflect split-basis differences, issuer event conventions, or data-source differences; do not automatically overwrite either source.",
  "The comparison is a diagnostic. No cashflow engine or allocation backtest is run."
 ]
}
(out/"issuer_parquet_reconciliation_manifest.json").write_text(json.dumps(manifest,indent=2),encoding="utf-8")
print(json.dumps(manifest,indent=2))
