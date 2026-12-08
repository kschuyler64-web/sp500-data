#!/usr/bin/env python3
"""Probe State Street's public SPY historical-distribution JSON endpoint.

This first pass preserves the issuer response and reports its schema. It does not
normalize or alter distribution amounts until the response structure is verified.
"""
from __future__ import annotations
import hashlib, json, pathlib
from datetime import datetime, timezone
import requests

OUT = pathlib.Path("spy_ssga_distribution_probe")
OUT.mkdir(parents=True, exist_ok=True)
url = "https://www.ssga.com/bin/v1/ssmp/fund/dividend-distribution"
params = {
    "country": "us",
    "language": "en",
    "role": "intermediary",
    "product": "etfs",
    "ticker": "SPY",
}
headers = {
    "User-Agent": "SPY-distribution-audit (+https://github.com/kschuyler64-web/sp500-data)",
    "Accept": "application/json,*/*",
    "Referer": "https://www.ssga.com/",
}
response = requests.get(url, params=params, headers=headers, timeout=90)
response.raise_for_status()
raw = response.content
payload = response.json()
raw_path = OUT / "SPY_SSGA_raw_distribution_response.json"
raw_path.write_bytes(raw)

def describe(value, depth=0):
    if isinstance(value, dict):
        return {"type": "object", "keys": list(value.keys())[:100],
                "children": {k: describe(v, depth+1) for k, v in list(value.items())[:20] if depth < 2}}
    if isinstance(value, list):
        return {"type": "array", "length": len(value),
                "first_item": describe(value[0], depth+1) if value else None}
    return {"type": type(value).__name__, "sample": value if isinstance(value, (str,int,float,bool)) or value is None else str(value)[:200]}

manifest = {
    "source": "State Street public ETF historical-distributions JSON endpoint",
    "endpoint": response.url,
    "ticker": "SPY",
    "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
    "http_status": response.status_code,
    "content_type": response.headers.get("Content-Type"),
    "response_bytes": len(raw),
    "raw_response_sha256": hashlib.sha256(raw).hexdigest(),
    "payload_shape": describe(payload),
}
(OUT / "SPY_SSGA_probe_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
print(json.dumps(manifest, indent=2))
