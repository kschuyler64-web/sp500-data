#!/usr/bin/env python3
"""Acquire ALFRED point-in-time vintages without an API key.

Scrapes the official ALFRED download form's listed vintage dates, then uses
ALFRED's public alfredgraph.csv endpoint in small, validated batches. It
reconstructs the official-style real-time-period table by tracking the first
vintage at which each observation/value is current and the day before the
next vintage that changes it.

Never substitutes today's FRED values for historical vintages.
"""
from __future__ import annotations
import csv
import hashlib
import io
import json
import re
import time
from datetime import date, timedelta, datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlencode
import requests

BASE = "https://alfred.stlouisfed.org"
OUT = Path("output/alfred_acquired")
OUT.mkdir(parents=True, exist_ok=True)
BATCH = 12
DELAY_SECONDS = 2.2
HEADERS = {"User-Agent": "S&P500-Capital-Allocation-Research/1.0 (historical data validation)"}

class VintageOptions(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_target = False
        self.in_option = False
        self.values = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "select" and attrs.get("id") == "form_selected_vintage_dates":
            self.in_target = True
        elif tag == "option" and self.in_target:
            self.in_option = True
            value = attrs.get("value", "").strip()
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
                self.values.append(value)
    def handle_endtag(self, tag):
        if tag == "option":
            self.in_option = False
        elif tag == "select" and self.in_target:
            self.in_target = False

def get_vintage_dates(session, series):
    url = f"{BASE}/series/downloaddata?seid={series}"
    r = session.get(url, timeout=60)
    r.raise_for_status()
    parser = VintageOptions()
    parser.feed(r.text)
    dates = sorted(set(parser.values))
    if not dates:
        raise RuntimeError(f"{series}: no vintage dates parsed from ALFRED form")
    return dates, url

def fetch_batch(session, series, dates):
    params = {
        "id": ",".join([series] * len(dates)),
        "vintage_date": ",".join(dates),
    }
    url = f"{BASE}/graph/alfredgraph.csv?{urlencode(params)}"
    r = session.get(url, timeout=120)
    r.raise_for_status()
    rows = list(csv.reader(io.StringIO(r.text)))
    if not rows:
        raise RuntimeError(f"{series}: empty CSV for {dates[0]}..{dates[-1]}")
    expected = ["observation_date"] + [f"{series}_{d.replace('-', '')}" for d in dates]
    if rows[0] != expected:
        raise RuntimeError(
            f"{series}: vintage header mismatch; expected {expected[:4]}... "
            f"got {rows[0][:4]}... (full header check failed)"
        )
    return rows

def acquire_series(session, series):
    dates, form_url = get_vintage_dates(session, series)
    snapshots = {}
    raw_path = OUT / f"{series}_all_vintages.csv"
    # Preserve every requested snapshot in one wide CSV; batches are appended
    # by observation date after column-wise joins.
    for i in range(0, len(dates), BATCH):
        batch = dates[i:i+BATCH]
        rows = fetch_batch(session, series, batch)
        if i == 0:
            observation_dates = [row[0] for row in rows[1:]]
            snapshots = {d: {} for d in observation_dates if d}
        for row in rows[1:]:
            obs = row[0]
            if not obs:
                continue
            snapshots.setdefault(obs, {})
            for j, vintage in enumerate(batch, start=1):
                value = row[j] if j < len(row) else ""
                if value not in ("", ".", "#NA"):
                    try:
                        snapshots[obs][vintage] = float(value)
                    except ValueError:
                        raise RuntimeError(f"{series}: nonnumeric value {value!r}")
        print(f"{series}: downloaded vintages {min(i+len(batch),len(dates))}/{len(dates)}")
        if i + BATCH < len(dates):
            time.sleep(DELAY_SECONDS)

    # Reconstruct contiguous real-time validity intervals. The ALFRED start
    # date is the vintage when a value first became current; the end date is
    # the day before the next vintage that changed that observation.
    records = []
    for obs, by_vintage in snapshots.items():
        previous = object()
        versions = []
        for vintage in dates:
            value = by_vintage.get(vintage)
            if value is None:
                continue
            if value != previous:
                versions.append((vintage, value))
                previous = value
        for k, (start, value) in enumerate(versions):
            end = (date.fromisoformat(versions[k+1][0]) - timedelta(days=1)).isoformat() if k+1 < len(versions) else "."
            records.append((obs, value, start, end))
    records.sort(key=lambda x: (x[0], x[2]))
    pit_path = OUT / f"{series}.txt"
    with pit_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerow(["observation_date", "value", "realtime_start_date", "realtime_end_date"])
        writer.writerows(records)

    # Preserve wide vintage matrix as a raw audit file.
    wide_path = OUT / f"{series}_all_vintages.csv"
    with wide_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["observation_date"] + dates)
        for obs in sorted(snapshots):
            writer.writerow([obs] + [snapshots[obs].get(d, "") for d in dates])

    return {
        "series": series, "download_form": form_url, "vintage_count": len(dates),
        "first_vintage": dates[0], "last_vintage": dates[-1],
        "observations": len(snapshots), "real_time_period_rows": len(records),
        "real_time_file": str(pit_path), "wide_file": str(wide_path),
        "real_time_sha256": hashlib.sha256(pit_path.read_bytes()).hexdigest(),
        "wide_sha256": hashlib.sha256(wide_path.read_bytes()).hexdigest(),
    }

def main():
    session = requests.Session()
    session.headers.update(HEADERS)
    results = []
    for series in ("NFCI", "KCFSI", "DRTSCILM", "DRTSCIS"):
        results.append(acquire_series(session, series))
        time.sleep(DELAY_SECONDS)
    manifest = {
        "retrieved_utc": datetime.now(timezone.utc).isoformat(),
        "endpoint": f"{BASE}/graph/alfredgraph.csv",
        "method": "Listed ALFRED vintage dates; validated 12-vintage batches; reconstructed real-time periods",
        "series": results,
        "caveat": "Independently validate reconstructed intervals against ALFRED's official Observations by Real-Time Period export before event analysis.",
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(json.dumps(manifest, indent=2))

if __name__ == "__main__":
    main()
