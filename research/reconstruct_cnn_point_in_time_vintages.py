#!/usr/bin/env python3
"""Reconstruct CNN Fear & Greed values from immutable daily Git snapshots as known before next XNYS open."""
import hashlib
import io
import json
import subprocess
from datetime import UTC
from pathlib import Path

import pandas as pd
import pandas_market_calendars as mcal
import requests

START = "2021-02-01"
END = "2026-12-28"
SOURCE_REPO = "https://github.com/whit3rabbit/fear-greed-data.git"
API_URL = f"https://production.dataviz.cnn.io/index/fearandgreed/graphdata/{START}"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Origin": "https://www.cnn.com",
    "Referer": "https://www.cnn.com/",
}

def git(repo, *args, check=True):
    return subprocess.run(["git", "-C", str(repo), *args], check=check, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout

def main():
    out = Path("cnn_point_in_time_vintage")
    out.mkdir(exist_ok=True)
    repo = Path("cnn-vintage-source")
    if not repo.exists():
        subprocess.run(["git", "clone", "--quiet", SOURCE_REPO, str(repo)], check=True)

    log = git(repo, "log", "--all", "--format=%H%x09%cI", "--", "fear-greed.csv", "datasets/cnn_fear_greed.csv").decode().splitlines()
    commits = []
    for line in log:
        sha, ts = line.split("\t", 1)
        timestamp = pd.Timestamp(ts).tz_convert("UTC")
        if timestamp < pd.Timestamp(START, tz="UTC"):
            continue
        commits.append((sha, timestamp))
    commits.sort(key=lambda x: x[1])

    snapshots = []
    parsed_cache = {}
    for sha, timestamp in commits:
        blob = None
        path = None
        for candidate in ("fear-greed.csv", "datasets/cnn_fear_greed.csv"):
            result = subprocess.run(["git", "-C", str(repo), "show", f"{sha}:{candidate}"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
            if result.returncode == 0:
                blob, path = result.stdout, candidate
                break
        if blob is None:
            continue
        digest = hashlib.sha256(blob).hexdigest()
        try:
            df = pd.read_csv(io.BytesIO(blob))
            date_col = next(c for c in df.columns if c.strip().lower() == "date")
            score_col = next(c for c in df.columns if c.strip().lower().replace("_", " ") == "fear greed")
            rating_col = next((c for c in df.columns if c.strip().lower() == "rating"), None)
            df["session_date"] = pd.to_datetime(df[date_col], errors="coerce").dt.normalize()
            df["score"] = pd.to_numeric(df[score_col], errors="coerce")
            df["rating"] = df[rating_col].fillna("").astype(str) if rating_col else ""
            df = df.dropna(subset=["session_date", "score"])
            df = df[df.session_date >= pd.Timestamp(START)]
            if df.session_date.duplicated().any():
                # Only exact duplicate rows are safe to collapse.
                if df.groupby("session_date").apply(lambda g: g[["score", "rating"]].drop_duplicates().shape[0] > 1, include_groups=False).any():
                    continue
                df = df.drop_duplicates(["session_date", "score", "rating"])
            parsed_cache[sha] = df.set_index("session_date")[["score", "rating"]].to_dict("index")
            snapshots.append({"sha": sha, "timestamp_utc": timestamp, "path": path, "file_sha256": digest, "data": parsed_cache[sha]})
        except Exception:
            continue

    if not snapshots:
        raise RuntimeError("No usable CNN archive snapshots found in Git history")

    cal = mcal.get_calendar("NYSE")
    schedule = cal.schedule(start_date=START, end_date=(pd.Timestamp(END) + pd.Timedelta(days=10)).date().isoformat())
    sessions = pd.DataFrame({
        "session_date": pd.to_datetime(schedule.index).tz_localize(None).normalize(),
        "market_close_utc": pd.to_datetime(schedule.market_close, utc=True).to_numpy(),
        "next_open_utc": pd.to_datetime(schedule.market_open, utc=True).shift(-1).to_numpy(),
    })
    sessions = sessions.dropna(subset=["next_open_utc"])
    sessions = sessions[sessions.session_date <= pd.Timestamp(END)]

    records = []
    for row in sessions.itertuples(index=False):
        d = row.session_date
        close = pd.Timestamp(row.market_close_utc)
        next_open = pd.Timestamp(row.next_open_utc)
        eligible = [s for s in snapshots if close < s["timestamp_utc"] < next_open and d in s["data"]]
        if not eligible:
            records.append({
                "session_date": d.date().isoformat(),
                "market_close_utc": close.isoformat(),
                "next_open_utc": next_open.isoformat(),
                "status": "missing_no_eligible_post_close_snapshot",
            })
            continue
        chosen = eligible[-1]
        value = chosen["data"][d]
        records.append({
            "session_date": d.date().isoformat(),
            "market_close_utc": close.isoformat(),
            "next_open_utc": next_open.isoformat(),
            "status": "ok",
            "vintage_score": float(value["score"]),
            "vintage_rating": str(value["rating"]),
            "vintage_commit_sha": chosen["sha"],
            "vintage_commit_timestamp_utc": chosen["timestamp_utc"].isoformat(),
            "vintage_file_path": chosen["path"],
            "vintage_file_sha256": chosen["file_sha256"],
            "eligible_snapshot_count": len(eligible),
        })

    vintage = pd.DataFrame(records)
    vintage.to_csv(out / "point_in_time_vintage_by_session.csv", index=False)

    api_resp = requests.get(API_URL, headers=HEADERS, timeout=60)
    api_resp.raise_for_status()
    api_bytes = api_resp.content
    (out / "cnn_official_api_raw.json").write_bytes(api_bytes)
    payload = api_resp.json()
    hist = (payload.get("fear_and_greed_historical") or {}).get("data") or []
    if not hist:
        raise RuntimeError("CNN official endpoint returned no historical data")
    api = pd.DataFrame([
        {"date": pd.Timestamp.fromtimestamp(float(p["x"]) / 1000, tz="UTC").tz_localize(None).normalize(),
         "api_score": float(p["y"]), "api_rating": str(p.get("rating", ""))}
        for p in hist
    ]).sort_values("date").drop_duplicates("date", keep="last")
    comp = vintage[vintage.status == "ok"].copy()
    comp["session_date"] = pd.to_datetime(comp.session_date)
    comp = comp.merge(api, left_on="session_date", right_on="date", how="left")
    comp["revision_vs_current_api"] = comp.vintage_score - comp.api_score
    comp["abs_revision"] = comp.revision_vs_current_api.abs()
    comp["threshold_flip_vs_current_api"] = (comp.vintage_score <= 25) != (comp.api_score <= 25)
    comp.to_csv(out / "vintage_vs_current_official_api.csv", index=False)

    ok = vintage[vintage.status == "ok"]
    summary = {
        "source_repo": SOURCE_REPO,
        "official_api_url": API_URL,
        "window": {"start": START, "end": END},
        "snapshot_history": {
            "commit_count_after_start": len(commits),
            "usable_snapshot_count": len(snapshots),
            "unique_snapshot_file_hashes": len({s["file_sha256"] for s in snapshots}),
        },
        "coverage": {
            "xnys_sessions": len(sessions),
            "sessions_with_eligible_snapshot": len(ok),
            "coverage_pct": round(100 * len(ok) / len(sessions), 4) if len(sessions) else None,
            "missing_session_dates": vintage.loc[vintage.status != "ok", "session_date"].tolist(),
            "selected_unique_commits": int(ok.vintage_commit_sha.nunique()) if len(ok) else 0,
        },
        "revision_vs_current_api": {
            "matched_sessions": int(comp.api_score.notna().sum()),
            "exact_matches_1e_8": int((comp.abs_revision <= 1e-8).sum()),
            "max_abs_revision": float(comp.abs_revision.max()) if len(comp) else None,
            "mean_abs_revision": float(comp.abs_revision.mean()) if len(comp) else None,
            "threshold_flips_at_25": int(comp.threshold_flip_vs_current_api.sum()),
        },
        "known_2026_12_11": comp[comp.session_date == pd.Timestamp("2026-12-11")][
            ["vintage_score", "vintage_rating", "vintage_commit_sha", "vintage_commit_timestamp_utc", "api_score", "api_rating", "threshold_flip_vs_current_api"]
        ].to_dict("records"),
        "known_2026_12_28": comp[comp.session_date == pd.Timestamp("2026-12-28")][
            ["vintage_score", "vintage_rating", "vintage_commit_sha", "vintage_commit_timestamp_utc", "api_score", "api_rating", "threshold_flip_vs_current_api"]
        ].to_dict("records"),
        "official_api_response_sha256": hashlib.sha256(api_bytes).hexdigest(),
    }
    (out / "vintage_reconstruction_summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
