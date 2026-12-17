#!/usr/bin/env python3
"""Retrieve and audit CFTC TFF Futures Only E-mini S&P 500 positioning data."""
from __future__ import annotations
import csv, hashlib, json, re, sys, time
from datetime import date
from pathlib import Path
import requests

VIEW_ID="gpe5-46if"; BASE="https://publicreporting.cftc.gov"
CONTRACT_CODE="13874A"; CONTRACT_NAME="E-MINI S&P 500"
START="2010-07-22"; END="2026-12-09"; PAGE=50000
OUT=Path(sys.argv[1] if len(sys.argv)>1 else "research_output/cftc_tff")
OUT.mkdir(parents=True,exist_ok=True)
S=requests.Session()
S.headers.update({"User-Agent":"sp500-capital-allocation-research/1.0"})
def get_json(url,params=None):
    for attempt in range(5):
        r=S.get(url,params=params,timeout=90)
        if r.status_code in (429,500,502,503,504):
            time.sleep(2**attempt); continue
        r.raise_for_status(); return r.json(),r.url
    r.raise_for_status()
def norm(s): return re.sub(r"[^a-z0-9]+","",str(s).lower())
def sha(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for b in iter(lambda:f.read(8*1024*1024),b""): h.update(b)
    return h.hexdigest()
def main():
    meta,_=get_json(f"{BASE}/api/views/{VIEW_ID}.json")
    (OUT/"cftc_tff_futures_only_metadata.json").write_text(json.dumps(meta,indent=2))
    cols=meta.get("columns",[]); by={}
    for c in cols:
        for k in ("name","fieldName","field_name","displayName"):
            if c.get(k): by[norm(c[k])]=c.get("fieldName") or c.get("field_name") or c.get("name")
    aliases={
      "report_date":["reportdateasyyyymmdd","reportdateasof","reportdate"],
      "contract_name":["contractmarketname"],"contract_code":["cftccontractmarketcode"],
      "open_interest":["openinterestall"],
      "am_long":["assetmgrpositionslong","assetmanagerpositionslong","assetmgrpositionslongall"],
      "am_short":["assetmgrpositionsshort","assetmanagerpositionsshort","assetmgrpositionsshortall"],
      "lm_long":["levmoneypositionslong","leveragedmoneypositionslong","levmoneypositionslongall"],
      "lm_short":["levmoneypositionsshort","leveragedmoneypositionsshort","levmoneypositionsshortall"]}
    resolved={}
    for k,choices in aliases.items():
        for choice in choices:
            if choice in by and by[choice]: resolved[k]=by[choice]; break
    missing=[k for k in aliases if k not in resolved]
    if missing:
        (OUT/"metadata_field_resolution_failure.json").write_text(json.dumps({
          "missing":missing,"available":[{k:c.get(k) for k in ("name","fieldName","displayName")} for c in cols]},indent=2))
        raise RuntimeError(f"Could not resolve required CFTC fields: {missing}")
    where=f"{resolved['contract_code']}='{CONTRACT_CODE}' AND {resolved['report_date']} >= '{START}T00:00:00.000' AND {resolved['report_date']} <= '{END}T23:59:59.999'"
    rows_all=[]; offset=0; urls=[]
    while True:
        params={"$select":",".join(dict.fromkeys(resolved.values())),"$where":where,
                "$order":f"{resolved['report_date']} ASC","$limit":PAGE,"$offset":offset}
        rows,url=get_json(f"{BASE}/resource/{VIEW_ID}.json",params)
        urls.append(url); rows_all.extend(rows)
        if len(rows)<PAGE: break
        offset+=PAGE
        if offset>500000: raise RuntimeError("Pagination safety stop")
    raw=OUT/"cftc_tff_futures_only_raw.json"
    raw.write_text(json.dumps(rows_all,separators=(",",":"),ensure_ascii=False))
    normcsv=OUT/"cftc_tff_futures_only_normalized.csv"
    with normcsv.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(resolved)); w.writeheader()
        for r in rows_all: w.writerow({k:r.get(v) for k,v in resolved.items()})
    def number(x):
        return None if x is None or x=="" else float(str(x).replace(",",""))
    parsed=[]
    for r in rows_all:
        q={k:r.get(v) for k,v in resolved.items()}; q["date"]=str(q["report_date"])[:10]
        for k in ("open_interest","am_long","am_short","lm_long","lm_short"): q[k]=number(q[k])
        parsed.append(q)
    dates=[x["date"] for x in parsed]; unique=sorted(set(dates))
    from collections import Counter
    duplicates=sorted(d for d,n in Counter(dates).items() if n>1)
    gaps=[]
    for a,b in zip(unique,unique[1:]):
        delta=(date.fromisoformat(b)-date.fromisoformat(a)).days
        if delta>7: gaps.append({"from":a,"to":b,"calendar_days":delta})
    invalid=[]
    for x in parsed:
        if x["contract_code"]!=CONTRACT_CODE or x["contract_name"]!=CONTRACT_NAME:
            invalid.append({"date":x["date"],"issue":"contract identity mismatch","name":x["contract_name"],"code":x["contract_code"]})
        if x["open_interest"] is None or x["open_interest"]<=0: invalid.append({"date":x["date"],"issue":"nonpositive/missing OI"})
        for k in ("am_long","am_short","lm_long","lm_short"):
            if x[k] is None or x[k]<0: invalid.append({"date":x["date"],"issue":f"negative/missing {k}"})
    gaps14=[g for g in gaps if g["calendar_days"]>14]
    summary={
      "status":"PASS_WITH_REVIEW" if parsed and not duplicates and not invalid and not gaps14 else "FAIL",
      "dataset_id":VIEW_ID,"dataset_name":meta.get("name"),"dataset_updated_at":meta.get("rowsUpdatedAt"),
      "contract_code_expected":CONTRACT_CODE,"contract_name_expected":CONTRACT_NAME,
      "resolved_fields":resolved,"query_urls":urls,"sample_start_expected":START,"sample_end_expected":END,
      "row_count":len(parsed),"unique_report_dates":len(unique),
      "first_report_date":unique[0] if unique else None,"last_report_date":unique[-1] if unique else None,
      "duplicate_dates":duplicates,"gaps_over_7_calendar_days":gaps,"gaps_over_14_calendar_days":gaps14,
      "invalid_rows":invalid[:100],"invalid_row_count":len(invalid),
      "missing_value_counts":{k:sum(x[k] is None for x in parsed) for k in ("open_interest","am_long","am_short","lm_long","lm_short")},
      "availability_convention":"report date + 7 calendar days, then next XNYS session open (fixed conservative proxy)",
      "sha256_raw_json":sha(raw),"sha256_normalized_csv":sha(normcsv),"raw_json_bytes":raw.stat().st_size,
      "notes":["No zero fill or forward fill applied.","TFF backcast dates before 2010-07-22 excluded.",
       "Dates on/after 2026-12-14 excluded to avoid semiweekly regime contamination.",
       "8-14 day gaps require calendar/source review; gaps over 14 days fail."]}
    (OUT/"cftc_tff_validation_summary.json").write_text(json.dumps(summary,indent=2))
    print(json.dumps(summary,indent=2))
    if summary["status"]=="FAIL": raise SystemExit("Validation failed; do not model.")
if __name__=="__main__": main()
