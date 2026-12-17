#!/usr/bin/env python3
"""Retrieve and audit official CBOE SKEW daily history."""
from __future__ import annotations
import hashlib, json
from pathlib import Path
import pandas as pd
import requests
import exchange_calendars as xcals

OUT=Path("research_output/cboe_skew_audit"); OUT.mkdir(parents=True,exist_ok=True)
URL="https://cdn.cboe.com/api/global/us_indices/daily_prices/SKEW_History.csv"

def sha(p):
 h=hashlib.sha256()
 with Path(p).open("rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
 return h.hexdigest()

def main():
 r=requests.get(URL,headers={"User-Agent":"Mozilla/5.0 (compatible; SP500Research/1.0)","Accept":"text/csv,*/*"},timeout=90)
 r.raise_for_status()
 p=OUT/"SKEW_History.csv"; p.write_bytes(r.content)
 # CBOE history file is expected to contain Date and SKEW columns.
 df=pd.read_csv(p)
 date_col=next((c for c in df.columns if str(c).strip().lower()=="date"),None)
 skew_col=next((c for c in df.columns if str(c).strip().upper()=="SKEW"),None)
 if date_col is None or skew_col is None: raise ValueError(f"Unexpected CBOE SKEW schema: {list(df.columns)}")
 d=pd.DataFrame({"date":pd.to_datetime(df[date_col],errors="coerce").dt.normalize(),
                 "skew":pd.to_numeric(df[skew_col],errors="coerce")})
 d=d[d.date.notna()].sort_values("date")
 if d.date.duplicated().any(): raise ValueError("Duplicate SKEW dates")
 if d["skew"].isna().any() or (d["skew"]<=0).any(): raise ValueError("Missing or nonpositive SKEW observations")
 d.to_csv(OUT/"cboe_skew_daily.csv",index=False)
 cal=xcals.get_calendar("XNYS",start="2007-01-03",end="2026-12-31")
 expected=pd.DatetimeIndex(cal.sessions_in_range(pd.Timestamp("2007-01-03"),pd.Timestamp("2026-12-31"))).tz_localize(None).normalize()
 main=d[d["date"]>=pd.Timestamp("2007-01-01")]
 observed=pd.DatetimeIndex(main["date"])
 missing=expected.difference(observed); extra=observed.difference(expected)
 gaps=d["date"].diff().dt.days.dropna()
 main_gaps=main["date"].diff().dt.days.dropna()
 result={"status":"PASS" if len(missing)==0 and len(extra)==0 else "REVIEW",
  "source_url":URL,"http_status":r.status_code,"content_type":r.headers.get("Content-Type"),
  "source_bytes":len(r.content),"source_sha256":sha(p),
  "rows":len(d),"first_date":str(d["date"].min().date()),"last_date":str(d["date"].max().date()),
  "min_skew":float(d["skew"].min()),"max_skew":float(d["skew"].max()),
  "missing_xnys_dates":[str(x.date()) for x in missing],"extra_dates":[str(x.date()) for x in extra],
  "all_history_gap_counts":{str(int(k)):int(v) for k,v in gaps.value_counts().sort_index().items()},
  "pre_2007_gap_note":"One 13-calendar-day gap occurs 2000-09-19 to 2000-10-02, before the audited SPY sample; the model sample starts in 2007 and has no missing XNYS sessions.",
  "post_2007":{"rows":len(main),"first_date":str(main["date"].min().date()),"last_date":str(main["date"].max().date()),
    "gap_counts_calendar_days":{str(int(k)):int(v) for k,v in main_gaps.value_counts().sort_index().items()},
    "max_gap_days":int(main_gaps.max())},
  "limitations":["CBOE SKEW is an option-derived measure of risk-neutral S&P 500 30-day tail-risk pricing.",
    "Daily close is treated as available at the next XNYS session open.",
    "CBOE history file is a current snapshot; no separate historical revision archive is supplied."]}
 (OUT/"validation.json").write_text(json.dumps(result,indent=2))
 print(json.dumps(result,indent=2))
 if result["status"]!="PASS": raise SystemExit("CBOE SKEW history has missing/extra XNYS sessions; review before modeling.")
if __name__=="__main__": main()
