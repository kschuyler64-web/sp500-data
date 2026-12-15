#!/usr/bin/env python3
"""Minimal keyless ALFRED endpoint reachability and vintage-integrity smoke test."""
import csv
import io
from datetime import date
import requests

URL = "https://alfred.stlouisfed.org/graph/alfredgraph.csv"
VINTAGE = "2018-12-31"
EXPECTED = ["observation_date", "CPATAX_20181231"]

def main():
    response = requests.get(
        URL,
        params={"id": "CPATAX", "vintage_date": VINTAGE},
        timeout=(10, 45),
        headers={"User-Agent": "SP500-Capital-Allocation-Research/1.0"},
    )
    response.raise_for_status()
    rows = list(csv.reader(io.StringIO(response.text)))
    if not rows or rows[0] != EXPECTED:
        raise RuntimeError(f"Unexpected ALFRED CSV header: {rows[0] if rows else 'EMPTY'}")
    if len(rows) < 22:
        raise RuntimeError(f"Insufficient CPATAX history in vintage: {len(rows)-1} rows")
    valid = []
    for row in rows[1:]:
        if len(row) != 2:
            raise RuntimeError(f"Malformed CSV row: {row}")
        if row[1] not in ("", "."):
            obs = date.fromisoformat(row[0])
            if obs > date.fromisoformat(VINTAGE):
                raise RuntimeError(f"Future observation {obs} in {VINTAGE} vintage")
            float(row[1])
            valid.append((obs, float(row[1])))
    if len(valid) < 20:
        raise RuntimeError(f"Only {len(valid)} valid CPATAX observations")
    print({
        "endpoint": URL,
        "vintage": VINTAGE,
        "header": rows[0],
        "csv_rows": len(rows)-1,
        "valid_observations": len(valid),
        "latest_observation": str(valid[-1][0]),
        "latest_value": valid[-1][1],
        "status": "PASS",
    })

if __name__ == "__main__":
    main()
