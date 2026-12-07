import csv, hashlib, io, json, re, sys, urllib.request, zipfile
from collections import defaultdict, Counter
from datetime import datetime, timezone
from urllib.parse import urlsplit

URL = "https://data.gdeltproject.org/gdeltv2/20261207210000.gkg.csv.zip"
EXPECTED_MD5 = "b219f9a28213a451135fd761945651a9"
EXPECTED_BYTES = 6170892
EXPECTED_RECORDS = 1428
GCAM_RE = re.compile(r"((?:c|v)\d+\.\d+|wc):(-?\d+(?:\.\d+)?)")
TARGET = ["c3.1", "c3.2", "c4.16", "c5.33", "c5.34", "c5.35", "c6.4", "c6.5", "c6.6"]

def density(row, key):
    vals = dict(GCAM_RE.findall(row[17] or ""))
    wc = float(vals.get("wc", 0) or 0)
    return (float(vals.get(key, 0) or 0) / wc) if wc > 0 else 0.0

req = urllib.request.Request(URL, headers={"User-Agent": "ChatGPT-Sentiment-Indicator/0.1"})
with urllib.request.urlopen(req, timeout=240) as response:
    blob = response.read()
md5 = hashlib.md5(blob).hexdigest()
if len(blob) != EXPECTED_BYTES or md5 != EXPECTED_MD5:
    raise RuntimeError(f"Archive integrity failure: bytes={len(blob)}, md5={md5}")
with zipfile.ZipFile(io.BytesIO(blob)) as z:
    names = z.namelist()
    if len(names) != 1:
        raise RuntimeError(f"Expected one member, got {names}")
    raw = z.read(names[0]).decode("utf-8", "replace")

csv.field_size_limit(sys.maxsize)
rows = list(csv.reader(io.StringIO(raw), delimiter="\t"))
if len(rows) != EXPECTED_RECORDS:
    raise RuntimeError(f"Expected {EXPECTED_RECORDS} records, got {len(rows)}")
if any(len(r) != 27 for r in rows):
    raise RuntimeError("GKG 2.1 schema mismatch")
if any(not r[0].startswith("20261207210000") for r in rows):
    raise RuntimeError("Batch timestamp mismatch")

def calc(sample):
    n = len(sample)
    if not n:
        return {"documents": 0}
    tones, publishers, domains = [], set(), set()
    by_publisher = defaultdict(list)
    sums = Counter()
    for r in sample:
        if r[3]: publishers.add(r[3])
        host = urlsplit(r[4]).netloc.lower() if r[4] else ""
        if host: domains.add(host)
        if r[15]:
            try:
                tone = float(r[15].split(",")[0])
                tones.append(tone)
                if r[3]: by_publisher[r[3]].append(tone)
            except (ValueError, IndexError):
                pass
        for k in TARGET:
            sums[k] += density(r, k)
    means = {k: sums[k] / n for k in TARGET}
    pub_net = defaultdict(list)
    for r in sample:
        if r[3]:
            pub_net[r[3]].append(density(r, "c6.5") - density(r, "c6.4"))
    publisher_net = {p: sum(v)/len(v) for p,v in pub_net.items() if v}
    neg_pubs = sum(v < 0 for v in publisher_net.values())
    return {
        "documents": n,
        "mean_tone": sum(tones)/len(tones) if tones else None,
        "tone_observations": len(tones),
        "mean_gcam_density_all_documents_zero_included": means,
        "loughran_mcdonald_net_density_positive_minus_negative": means["c6.5"] - means["c6.4"],
        "lexicoder_net_density_positive_minus_negative": means["c3.2"] - means["c3.1"],
        "publisher_count": len(publishers),
        "domain_count": len(domains),
        "publishers_with_negative_mean_financial_net_density": neg_pubs,
        "share_publishers_with_negative_mean_financial_net_density": neg_pubs/len(publisher_net) if publisher_net else None,
        "publisher_net_density_median": sorted(publisher_net.values())[len(publisher_net)//2] if publisher_net else None
    }

market, macro, finance = [], [], []
for r in rows:
    themes = set(t for t in r[7].split(";") if t)
    vals = dict(GCAM_RE.findall(r[17] or ""))
    is_market = "ECON_STOCKMARKET" in themes
    is_finance = "c4.16" in vals
    is_macro = bool(themes & {"ECON_INTEREST_RATES", "ECON_INFLATION", "ECON_DEBT"})
    if is_market or is_finance: market.append(r)
    if is_macro: macro.append(r)
    if is_market: finance.append(r)

out = {
    "retrieved_utc": datetime.now(timezone.utc).isoformat(),
    "source_url": URL,
    "archive_bytes": len(blob),
    "archive_md5": md5,
    "batch_available_timestamp_utc": "2026-12-07T21:00:00Z",
    "schema_columns": 27,
    "records": len(rows),
    "cohort_definition": "Market-core = ECON_STOCKMARKET theme OR presence of GCAM c4.16 finance-topic dimension. Macro context uses only ECON_INTEREST_RATES, ECON_INFLATION and ECON_DEBT themes seen in the archive; these remain diagnostic categories.",
    "all_documents": calc(rows),
    "market_core": calc(market),
    "stockmarket_theme_only": calc(finance),
    "macro_context": calc(macro),
    "market_core_share_of_all_documents": len(market)/len(rows),
    "limitation": "One 15-minute snapshot, not a daily time series. Use next trading session for any forward test. This is a descriptive reading, not a validated forecast."
}
with open("gkg_current_snapshot.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
print(json.dumps(out, indent=2))

# Re-run the latest available GKG 2.1 snapshot for the CSI pilot.
