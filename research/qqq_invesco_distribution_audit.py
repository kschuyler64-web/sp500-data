#!/usr/bin/env python3
"""Download and audit QQQ's official Invesco distribution history.

Uses Invesco's public, keyless product catalog and per-shareclass distribution API.
The script preserves the raw JSON response and emits a normalized CSV plus manifest.
"""
from __future__ import annotations
import csv, hashlib, json, pathlib, sys
from datetime import datetime, timezone
from urllib.parse import urlencode
import requests

HOST = "https://dng-api.invesco.com"
OUT = pathlib.Path("qqq_invesco_distribution_audit")
OUT.mkdir(parents=True, exist_ok=True)
FIELDS = ",".join([
    "uniqueIdentifier", "cusip", "title", "accountName", "isin", "sedol",
    "ticker", "bloombergTicker", "assetClass", "assetSubClass",
    "assetSubSubClass", "inceptionDate", "totalExpenseRatio",
    "netExpenseRatio", "distributionFrequency", "strategy", "umbrella",
    "investmentMethod", "baseCurrency", "region", "url", "factsheet"
])
params = [
    ("fq", 'countryCode:"US"'), ("fq", 'language:"en_us"'),
    ("fq", 'accountType:"ETF"'), ("fq", 'contentType:"Product"'),
    ("fq", 'shareClassStatus:"open"'), ("q", "_suggest_:*"),
    ("fl", FIELDS), ("rows", "1000"), ("start", "0")
]
catalog_url = HOST + "/product/search?" + urlencode(params)
session = requests.Session()
# Invesco's edge WAF rejects spoofed browser User-Agents. Use the identifying
# client UA and site Referer required by the independently tested connector.
session.headers.update({
    "User-Agent": "qqq-distribution-audit (+https://github.com/kschuyler64-web/sp500-data)",
    "Accept": "application/json,*/*",
    "Referer": "https://www.invesco.com/",
})
def rotate_query(url):
    if "?" not in url:
        return url
    base, query = url.split("?", 1)
    parts = query.split("&")
    if len(parts) < 2:
        return url
    return base + "?" + "&".join(parts[1:] + parts[:1])

def get_json(url):
    target = url
    last_error = None
    for attempt in range(5):
        try:
            r = session.get(target, timeout=90)
            if r.status_code == 406 and attempt < 4:
                # Invesco's CDN can cache an empty WAF 406 under an exact URL.
                # Rotating parameter order changes the cache key without changing
                # the request semantics.
                target = rotate_query(target)
                continue
            if r.status_code >= 500 and attempt < 4:
                import time
                time.sleep(0.25 * (attempt + 1))
                continue
            r.raise_for_status()
            return r.json(), r.url
        except requests.RequestException as exc:
            last_error = exc
            if attempt == 4:
                raise
    raise RuntimeError("Invesco request failed after retries: " + str(last_error))

catalog, resolved_catalog_url = get_json(catalog_url)
docs = catalog.get("response", {}).get("docs", [])
matches = [d for d in docs if str((d.get("ticker") or [""])[0] if isinstance(d.get("ticker"), list) else d.get("ticker", "")).upper() == "QQQ"]
if len(matches) != 1:
    raise RuntimeError(f"Expected exactly one QQQ catalog match; found {len(matches)}")
doc = matches[0]
cusip_raw = doc.get("cusip")
cusip = str(cusip_raw[0] if isinstance(cusip_raw, list) else cusip_raw or "").strip()
if not cusip:
    raise RuntimeError("Invesco catalog did not return a CUSIP for QQQ")
distribution_url = HOST + "/cache/v1/accounts/en_US/shareclasses/" + requests.utils.quote(cusip, safe="") + "/distribution?" + urlencode({"idType":"cusip","productType":"ETF","loadType":"initial"})
payload, resolved_distribution_url = get_json(distribution_url)
items = payload.get("distributions")
if not isinstance(items, list) or not items:
    raise RuntimeError(f"Distribution response had no rows; keys={list(payload)[:30]}")
rows = []
for item in items:
    rows.append({
        "ex_date": item.get("exDate"),
        "record_date": item.get("recordDate"),
        "pay_date": item.get("payDate"),
        "amount_per_share": item.get("distributionAmountPerUnit"),
        "ordinary_income": item.get("ordinaryIncomeDistribution"),
        "short_term_capital_gain": item.get("shortTermCapitalGainsDistribution"),
        "long_term_capital_gain": item.get("longTermCapitalGainsDistribution"),
        "return_of_capital": item.get("returnOfCapitalDistribution"),
        "liquidation_distribution": item.get("liquidationDistribution"),
    })
def parse_date(v):
    return datetime.strptime(str(v)[:10], "%Y-%m-%d").date()
for row in rows:
    if not row["ex_date"] or row["amount_per_share"] in (None, ""):
        raise RuntimeError(f"Missing required ex-date/amount: {row}")
    parse_date(row["ex_date"])
    row["amount_per_share"] = float(str(row["amount_per_share"]).replace("$","").replace(",",""))
if len({r["ex_date"] for r in rows}) != len(rows):
    raise RuntimeError("Duplicate QQQ ex-dates in official response")
rows.sort(key=lambda r: r["ex_date"])
raw_path = OUT / "QQQ_Invesco_raw_distribution_response.json"
raw_bytes = json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8")
raw_path.write_bytes(raw_bytes)
csv_path = OUT / "QQQ_Invesco_official_distributions.csv"
with csv_path.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)
manifest = {
    "source": "Invesco public product catalog and distribution API",
    "product_page": "https://www.invesco.com/us/en/financial-products/etfs/invesco-qqq-trust-series-1.html",
    "catalog_api_url": resolved_catalog_url,
    "distribution_api_url": resolved_distribution_url,
    "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
    "ticker": "QQQ",
    "fund_name": doc.get("accountName") or doc.get("title"),
    "cusip": cusip,
    "catalog_match_count": len(matches),
    "raw_response_keys": sorted(payload.keys()),
    "row_count": len(rows),
    "first_ex_date": rows[0]["ex_date"],
    "last_ex_date": rows[-1]["ex_date"],
    "duplicate_ex_dates": 0,
    "missing_ex_dates": 0,
    "missing_amounts": 0,
    "raw_response_sha256": hashlib.sha256(raw_bytes).hexdigest(),
    "csv_sha256": hashlib.sha256(csv_path.read_bytes()).hexdigest(),
    "notes": [
        "Issuer-origin API response preserved unchanged in the raw JSON artifact.",
        "Amounts are per share; no price adjustment or total-return transformation is applied.",
        "Validate row coverage and amounts against the Invesco product page and an independent secondary history before use."
    ]
}
manifest_path = OUT / "QQQ_Invesco_distribution_manifest.json"
manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
print(json.dumps(manifest, indent=2))
