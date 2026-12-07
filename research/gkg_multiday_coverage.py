import csv, hashlib, io, json, re, sys, time, urllib.request, urllib.error, zipfile
from collections import Counter, defaultdict
from datetime import datetime, timezone
from urllib.parse import urlsplit, urlunsplit

MASTER = "https://data.gdeltproject.org/gdeltv2/masterfilelist.txt"
DATES = ["20261205", "20261130", "20261013", "20250331"]
HOURS_UTC = ["000000", "060000", "120000", "180000", "210000"]

# Codes checked against the GDELT GCAM codebook.
GCAM_LABELS = {
    "c3.1": "Lexicoder negative",
    "c3.2": "Lexicoder positive",
    "c4.16": "Lexicoder finance topic",
    "c5.33": "LIWC anxiety",
    "c5.34": "LIWC negative emotion",
    "c5.35": "LIWC positive emotion",
    "c5.36": "LIWC affect",
    "c6.4": "Loughran-McDonald financial negative",
    "c6.5": "Loughran-McDonald financial positive",
    "c6.6": "Loughran-McDonald uncertainty"
}
TARGET_GCAM = list(GCAM_LABELS)
MARKET_CORE_THEMES = {"ECON_STOCKMARKET"}
MACRO_CONTEXT_THEMES = {
    "ECON_INTEREST_RATES", "ECON_INFLATION", "ECON_DEBT",
    "ECON_CENTRALBANK", "ECON_CURRENCY_EXCHANGE_RATE",
    "ECON_BANKRUPTCY", "ECON_SOVEREIGN_DEBT", "ECON_WORLDCURRENCIES"
}
TARGET_THEMES = sorted(MARKET_CORE_THEMES | MACRO_CONTEXT_THEMES)
GCAM_RE = re.compile(r"((?:c|v)\d+\.\d+|wc):(-?\d+(?:\.\d+)?)")

def get_bytes(url, attempts=5):
    last = None
    for attempt in range(attempts):
        req = urllib.request.Request(url, headers={"User-Agent": "public-sentiment-research/0.3"})
        try:
            with urllib.request.urlopen(req, timeout=240) as response:
                return response.read()
        except urllib.error.HTTPError as exc:
            last = exc
            if exc.code not in (429, 500, 502, 503, 504):
                raise
        except Exception as exc:
            last = exc
        time.sleep(min(60, 3 * (2 ** attempt)))
    raise RuntimeError(f"Download failed after retries: {url}: {last}")

def normalized_url(raw):
    if not raw:
        return ""
    p = urlsplit(raw.strip())
    if not p.scheme or not p.netloc:
        return raw.strip()
    return urlunsplit((p.scheme.lower(), p.netloc.lower(), p.path.rstrip("/"), "", ""))

def new_stats():
    return {
        "records": 0, "web_records": 0, "with_themes": 0,
        "with_tone": 0, "tone_sum": 0.0, "tone_n": 0,
        "themes": Counter(), "target_theme_documents_any": 0,
        "domains": Counter(), "publishers": Counter(), "collections": Counter(),
        "gcam": defaultdict(lambda: {"present": 0, "density_sum": 0.0, "raw_sum": 0.0}),
        "lm_net_density_sum": 0.0, "lexicoder_net_density_sum": 0.0,
        "valid_wc": 0
    }

def add_record(stats, row):
    stats["records"] += 1
    collection = row[2]
    stats["collections"][collection] += 1
    if collection == "1":
        stats["web_records"] += 1
    publisher = row[3].strip()
    if publisher:
        stats["publishers"][publisher] += 1
    doc_url = row[4].strip()
    host = urlsplit(doc_url).netloc.lower() if doc_url else ""
    if host:
        stats["domains"][host] += 1

    themes = set(t for t in row[7].split(";") if t)
    if themes:
        stats["with_themes"] += 1
        stats["themes"].update(themes)
    if themes & set(TARGET_THEMES):
        stats["target_theme_documents_any"] += 1

    tone = None
    if row[15]:
        try:
            tone = float(row[15].split(",")[0])
            stats["tone_sum"] += tone
            stats["tone_n"] += 1
        except (ValueError, IndexError):
            pass

    vals = dict(GCAM_RE.findall(row[17] or ""))
    wc = float(vals.get("wc", 0) or 0)
    if wc > 0:
        stats["valid_wc"] += 1
    densities = {}
    for key in TARGET_GCAM:
        raw = float(vals.get(key, 0) or 0)
        density = raw / wc if wc > 0 else 0.0
        densities[key] = density
        if key in vals:
            stats["gcam"][key]["present"] += 1
            stats["gcam"][key]["raw_sum"] += raw
            stats["gcam"][key]["density_sum"] += density
    stats["lm_net_density_sum"] += densities.get("c6.5", 0) - densities.get("c6.4", 0)
    stats["lexicoder_net_density_sum"] += densities.get("c3.2", 0) - densities.get("c3.1", 0)

def summarize_rows(rows):
    all_stats = new_stats()
    core_stats = new_stats()
    macro_stats = new_stats()
    broad_stats = new_stats()
    for row in rows:
        if len(row) != 27:
            raise RuntimeError(f"Expected 27 GKG 2.1 fields, received {len(row)}")
        add_record(all_stats, row)
        themes = set(t for t in row[7].split(";") if t)
        vals = dict(GCAM_RE.findall(row[17] or ""))
        is_core = bool(themes & MARKET_CORE_THEMES) or "c4.16" in vals
        is_macro = bool(themes & MACRO_CONTEXT_THEMES)
        if is_core:
            add_record(core_stats, row)
        if is_macro:
            add_record(macro_stats, row)
        if is_core or is_macro:
            add_record(broad_stats, row)

    def finish(s):
        n = s["records"]
        gcam = {}
        for key in TARGET_GCAM:
            val = s["gcam"][key]
            gcam[key] = {
                "label": GCAM_LABELS[key],
                "documents_with_dimension": val["present"],
                "mean_density_all_documents_zero_included": val["density_sum"] / n if n else None,
                "mean_density_among_matches": val["density_sum"] / val["present"] if val["present"] else None,
                "raw_dictionary_word_matches": val["raw_sum"]
            }
        return {
            "documents": n,
            "web_documents": s["web_records"],
            "documents_with_themes": s["with_themes"],
            "documents_with_any_target_macro_or_market_theme": s["target_theme_documents_any"],
            "mean_document_tone": s["tone_sum"] / s["tone_n"] if s["tone_n"] else None,
            "tone_observations": s["tone_n"],
            "mean_loughran_mcdonald_net_density_positive_minus_negative": s["lm_net_density_sum"] / n if n else None,
            "mean_lexicoder_net_density_positive_minus_negative": s["lexicoder_net_density_sum"] / n if n else None,
            "documents_with_valid_gcam_word_count": s["valid_wc"],
            "unique_publishers": len(s["publishers"]),
            "unique_domains": len(s["domains"]),
            "target_theme_document_counts": {k: s["themes"].get(k, 0) for k in TARGET_THEMES},
            "gcam": gcam,
            "top_publishers": s["publishers"].most_common(15),
            "top_domains": s["domains"].most_common(15),
            "source_collection_counts": dict(s["collections"])
        }
    return {
        "all_documents": finish(all_stats),
        "market_core_documents": finish(core_stats),
        "macro_context_documents": finish(macro_stats),
        "broad_financial_or_market_documents": finish(broad_stats)
    }

# The GDELT 2.1 master list supplies the exact archive URL, byte count and MD5.
master_blob = get_bytes(MASTER)
master_text = master_blob.decode("utf-8", "replace")
archive_by_timestamp = {}
for line in master_text.splitlines():
    parts = line.split()
    url = next((p for p in parts if re.search(r"\d{14}\.gkg\.csv\.zip$", p)), None)
    md5 = next((p for p in parts if re.fullmatch(r"[0-9a-fA-F]{32}", p)), None)
    size = next((p for p in parts if p.isdigit()), None)
    if url and md5 and size:
        match = re.search(r"(\d{14})\.gkg\.csv\.zip$", url)
        archive_by_timestamp[match.group(1)] = {
            "url": url.replace("http://", "https://"),
            "md5": md5.lower(),
            "bytes": int(size)
        }

requested = [date + hour for date in DATES for hour in HOURS_UTC]
missing = [ts for ts in requested if ts not in archive_by_timestamp]
if missing:
    raise RuntimeError(
        "The GDELT 2.1 master file list does not contain the requested historical "
        f"intervals: {missing}. Do not substitute GKG 1.0 daily archives."
    )

interval_results = []
daily_docs = {date: {} for date in DATES}
for ts in requested:
    meta = archive_by_timestamp[ts]
    blob = get_bytes(meta["url"])
    actual_md5 = hashlib.md5(blob).hexdigest()
    if len(blob) != meta["bytes"]:
        raise RuntimeError(f"Size mismatch for {ts}: {len(blob)} != {meta['bytes']}")
    if actual_md5 != meta["md5"]:
        raise RuntimeError(f"MD5 mismatch for {ts}: {actual_md5} != {meta['md5']}")
    with zipfile.ZipFile(io.BytesIO(blob)) as archive:
        names = archive.namelist()
        if len(names) != 1:
            raise RuntimeError(f"Expected one ZIP member for {ts}, got {names}")
        raw = archive.read(names[0]).decode("utf-8", "replace")
    csv.field_size_limit(sys.maxsize)
    rows = []
    for row in csv.reader(io.StringIO(raw), delimiter="\t"):
        if not row:
            continue
        if len(row) != 27:
            raise RuntimeError(f"{ts}: schema mismatch: {len(row)} columns")
        if not row[0].startswith(ts):
            raise RuntimeError(f"{ts}: GKGRECORDID batch timestamp mismatch: {row[0]}")
        rows.append(row)
        key = normalized_url(row[4]) or row[0]
        daily_docs[ts[:8]].setdefault(key, row)
    if not rows:
        raise RuntimeError(f"{ts}: zero parsed GKG 2.1 documents")
    interval_results.append({
        "batch_timestamp_utc": ts,
        "archive_url": meta["url"],
        "archive_bytes": len(blob),
        "archive_md5": actual_md5,
        "zip_member": names[0],
        "schema_columns": 27,
        "parsed_documents": len(rows),
        "metrics": summarize_rows(rows)
    })
    print(f"{ts}: {len(rows)} GKG 2.1 documents; MD5 verified")
    time.sleep(2)

daily_results = []
for date in DATES:
    rows = list(daily_docs[date].values())
    daily_results.append({
        "date": date,
        "sampled_batch_intervals_utc": [date + h for h in HOURS_UTC],
        "unique_documents_across_sampled_intervals": len(rows),
        "metrics": summarize_rows(rows)
    })

out = {
    "retrieved_utc": datetime.now(timezone.utc).isoformat(),
    "dataset": "GDELT 2.1 GKG 15-minute document-level archives",
    "master_file_list": MASTER,
    "requested_dates": DATES,
    "sampled_hours_utc": HOURS_UTC,
    "interval_count": len(interval_results),
    "interval_results": interval_results,
    "daily_deduplicated_sample_results": daily_results,
    "methodology": {
        "archive_integrity": "Every archive byte count and MD5 must match the GDELT 2.1 master file list.",
        "schema": "Exactly 27 tab-delimited GKG 2.1 fields; GKGRECORDID batch prefix must match archive timestamp.",
        "availability_time": "Use the 15-minute batch timestamp as the earliest GDELT availability proxy; retain article publication time separately.",
        "deduplication": "Across sampled intervals within a date, normalize document URLs and retain the earliest batch record. This is not a full-day census.",
        "gcam_density": "For count dimensions, per-document density = dictionary word matches / document wc. Report both conditional mean among documents with the dimension and overall mean across all sampled documents with absent dimensions treated as zero.",
        "financial_filter": "Report three non-exclusive diagnostic groups: market-core (ECON_STOCKMARKET theme or Lexicoder Finance c4.16), macro-context (validated macro-financial themes), and their union. These are candidate filters, not a finalized classifier.",
        "theme_counts": "Each theme count is per document; theme counts are not additive because a document can carry multiple themes.",
        "limitation": "Four six-hourly snapshots per date are a coverage pilot, not a complete daily sentiment series. No predictive test or trading rule is implied."
    }
}
with open("gkg_multiday_coverage.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
print(json.dumps({
    "retrieved_utc": out["retrieved_utc"],
    "interval_count": out["interval_count"],
    "daily_results": daily_results,
    "methodology": out["methodology"]
}, indent=2))

# Add 21:00 UTC snapshots to align historical samples with the current after-close CSI reading.
