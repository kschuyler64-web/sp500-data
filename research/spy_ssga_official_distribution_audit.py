#!/usr/bin/env python3
"""Retrieve and normalize SPY distributions from State Street's public endpoint."""
from __future__ import annotations
import csv, hashlib, json, pathlib
from datetime import datetime, timezone
import requests

OUT = pathlib.Path("spy_ssga_official_distribution_audit")
OUT.mkdir(parents=True, exist_ok=True)
URL = "https://www.ssga.com/bin/v1/ssmp/fund/dividend-distribution"
PARAMS = {"country":"us","language":"en","role":"intermediary","product":"etfs","ticker":"SPY"}
HEADERS = {
    "User-Agent":"SPY-distribution-audit (+https://github.com/kschuyler64-web/sp500-data)",
    "Accept":"application/json,*/*",
    "Referer":"https://www.ssga.com/",
}
r = requests.get(URL, params=PARAMS, headers=HEADERS, timeout=90)
r.raise_for_status()
payload = r.json()
if not isinstance(payload, list) or not payload:
    raise RuntimeError("Unexpected State Street response: expected nonempty JSON array")
raw = r.content
(OUT/"SPY_SSGA_raw_distribution_response.json").write_bytes(raw)

def date_iso(v):
    return datetime.strptime(v, "%m/%d/%Y").date().isoformat()

rows = []
for item in payload:
    for field in ("exDate","recordDate","dividend","payableDate"):
        if not item.get(field) or item[field] == "-":
            raise RuntimeError(f"Missing required issuer field {field}: {item}")
    amount = float(item["dividend"])
    if amount <= 0:
        raise RuntimeError(f"Nonpositive issuer dividend: {item}")
    rows.append({
        "ex_date": date_iso(item["exDate"]),
        "record_date": date_iso(item["recordDate"]),
        "pay_date": date_iso(item["payableDate"]),
        "amount_per_share": f"{amount:.6f}",
        "short_term_capital_gain": "" if item.get("shortTeamCapital") in (None,"-","") else item["shortTeamCapital"],
        "long_term_capital_gain": "" if item.get("longTeamCapital") in (None,"-","") else item["longTeamCapital"],
    })
rows.sort(key=lambda x:x["ex_date"])
if len({x["ex_date"] for x in rows}) != len(rows):
    raise RuntimeError("Duplicate ex-dates in State Street SPY response")
csv_path = OUT/"SPY_SSGA_official_distributions.csv"
with csv_path.open("w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)
manifest = {
    "source":"State Street public ETF historical-distributions JSON endpoint",
    "endpoint":r.url,"ticker":"SPY",
    "retrieved_at_utc":datetime.now(timezone.utc).isoformat(),
    "http_status":r.status_code,"issuer_response_rows":len(payload),
    "normalized_rows":len(rows),"first_ex_date":rows[0]["ex_date"],
    "last_ex_date":rows[-1]["ex_date"],
    "unique_ex_dates":len({x["ex_date"] for x in rows}),
    "duplicate_ex_dates":0,"missing_ex_dates":0,"missing_amounts":0,
    "amount_basis":"USD per share, issuer-reported dividend field",
    "capital_gain_fields":"Preserved as metadata; '-' normalized to blank; not added to dividend amount",
    "raw_response_sha256":hashlib.sha256(raw).hexdigest(),
    "normalized_csv_sha256":hashlib.sha256(csv_path.read_bytes()).hexdigest(),
    "notes":[
      "Raw issuer response preserved unchanged.",
      "Source response is newest-first; normalized CSV is oldest-first.",
      "Capital-gain metadata is retained separately and is not added to the dividend field.",
      "Reconcile issuer dates and amounts against canonical price-data corporate actions before cashflow backtest."
    ]
}
(OUT/"SPY_SSGA_distribution_manifest.json").write_text(json.dumps(manifest,indent=2),encoding="utf-8")
print(json.dumps(manifest,indent=2))
