#!/usr/bin/env python3
"""Point-in-time integrity comparison of CNN graphdata and current third-party archive."""
import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path

import pandas as pd
import requests

START = "2021-02-01"
API_URL = f"https://production.dataviz.cnn.io/index/fearandgreed/graphdata/{START}"
ARCHIVE_URL = "https://raw.githubusercontent.com/whit3rabbit/fear-greed-data/main/datasets/cnn_fear_greed.csv"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Origin": "https://www.cnn.com",
    "Referer": "https://www.cnn.com/",
}

def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def main():
    out = Path("cnn_archive_api_audit")
    out.mkdir(exist_ok=True)

    ar = requests.get(ARCHIVE_URL, timeout=60)
    ar.raise_for_status()
    archive_bytes = ar.content
    (out / "cnn_archive_raw.csv").write_bytes(archive_bytes)

    resp = requests.get(API_URL, headers=HEADERS, timeout=60)
    resp.raise_for_status()
    api_bytes = resp.content
    (out / "cnn_official_api_raw.json").write_bytes(api_bytes)
    payload = resp.json()

    hist = (payload.get("fear_and_greed_historical") or {}).get("data") or []
    if not hist:
        raise RuntimeError("CNN endpoint returned no historical headline data")

    api = pd.DataFrame([
        {
            "timestamp_utc": datetime.fromtimestamp(float(p["x"]) / 1000, tz=UTC),
            "date": datetime.fromtimestamp(float(p["x"]) / 1000, tz=UTC).date().isoformat(),
            "api_score": float(p["y"]),
            "api_rating": str(p.get("rating", "")),
        }
        for p in hist
    ])
    api["date"] = pd.to_datetime(api["date"])
    api_raw_count = len(api)
    api_dupes = api[api.duplicated("date", keep=False)].sort_values(["date", "timestamp_utc"])
    api_dupes.to_csv(out / "api_intraday_duplicate_points.csv", index=False)
    api_duplicate_date_count = int(api_dupes.date.nunique())
    api = api.sort_values(["date", "timestamp_utc"]).groupby("date", as_index=False).tail(1).sort_values("date")

    archive = pd.read_csv(out / "cnn_archive_raw.csv")
    date_col = next(c for c in archive.columns if c.strip().lower() == "date")
    score_col = next(c for c in archive.columns if c.strip().lower().replace("_", " ") == "fear greed")
    rating_col = next((c for c in archive.columns if c.strip().lower() == "rating"), None)
    archive["date"] = pd.to_datetime(archive[date_col], errors="coerce")
    archive["archive_score"] = pd.to_numeric(archive[score_col], errors="coerce")
    archive["archive_rating"] = archive[rating_col].fillna("").astype(str) if rating_col else ""
    archive = archive.dropna(subset=["date", "archive_score"])
    archive = archive[archive.date >= pd.Timestamp(START)]
    raw_archive_rows = len(archive)

    duplicate_groups = archive[archive.duplicated("date", keep=False)].sort_values("date")
    conflicting = []
    for d, g in duplicate_groups.groupby("date"):
        if g[["archive_score", "archive_rating"]].drop_duplicates().shape[0] > 1:
            conflicting.append(str(d.date()))
    if conflicting:
        raise RuntimeError(f"Conflicting archive observations for dates: {conflicting}")
    archive = archive.drop_duplicates(["date", "archive_score", "archive_rating"])
    if archive.date.duplicated().any():
        raise RuntimeError("Archive still has duplicate dates after exact-duplicate removal")

    comp = archive[["date", "archive_score", "archive_rating"]].merge(api, on="date", how="outer", indicator=True).sort_values("date")
    comp["score_diff"] = comp.archive_score - comp.api_score
    comp["abs_score_diff"] = comp.score_diff.abs()
    comp["rating_match"] = comp.archive_rating.fillna("").str.lower().eq(comp.api_rating.fillna("").str.lower())
    comp.to_csv(out / "daily_archive_vs_official_api.csv", index=False)

    both = comp[comp._merge == "both"]
    dif = both.score_diff.dropna()
    special = both[both.date == pd.Timestamp("2026-12-11")]
    latest_api = api.sort_values("date").iloc[-1]
    latest_archive = archive.sort_values("date").iloc[-1]

    summary = {
        "source": {
            "official_api_url": API_URL,
            "archive_url": ARCHIVE_URL,
            "archive_sha256": sha256(archive_bytes),
            "official_api_response_sha256": sha256(api_bytes),
        },
        "coverage": {
            "api_raw_points": api_raw_count,
            "api_daily_rows": len(api),
            "api_duplicate_date_groups": api_duplicate_date_count,
            "archive_raw_rows": raw_archive_rows,
            "archive_rows_after_exact_duplicate_removal": len(archive),
            "archive_exact_duplicate_rows_removed": raw_archive_rows - len(archive),
            "matched_dates": len(both),
            "api_only_dates": [str(x.date()) for x in comp.loc[comp._merge == "right_only", "date"]],
            "archive_only_dates": [str(x.date()) for x in comp.loc[comp._merge == "left_only", "date"]],
            "api_start": str(api.date.min().date()),
            "api_end": str(api.date.max().date()),
            "archive_start": str(archive.date.min().date()),
            "archive_end": str(archive.date.max().date()),
        },
        "score_match": {
            "exact_matches_1e_8": int((dif.abs() <= 1e-8).sum()),
            "matches_1e_4": int((dif.abs() <= 1e-4).sum()),
            "max_abs_difference": float(dif.abs().max()) if len(dif) else None,
            "mean_abs_difference": float(dif.abs().mean()) if len(dif) else None,
            "p95_abs_difference": float(dif.abs().quantile(.95)) if len(dif) else None,
            "threshold_class_mismatches_at_25": int(((both.archive_score <= 25) != (both.api_score <= 25)).sum()),
            "rating_mismatches": int((~both.rating_match).sum()),
        },
        "known_discrepancy_2026_12_11": (
            special[["archive_score", "api_score", "score_diff", "archive_rating", "api_rating"]].to_dict("records")
            if len(special) else []
        ),
        "latest": {
            "api_date": str(latest_api.date.date()),
            "api_score": float(latest_api.api_score),
            "api_rating": latest_api.api_rating,
            "archive_date": str(latest_archive.date.date()),
            "archive_score": float(latest_archive.archive_score),
            "archive_rating": latest_archive.archive_rating,
        },
    }
    (out / "audit_summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
