#!/usr/bin/env python3
"""Retrieve and audit official CBOE VVIX daily history."""
from __future__ import annotations
import hashlib,json
from pathlib import Path
import pandas as pd
import requests
import exchange_calendars as xcals

OUT=Path("research_output/cboe_vvix_audit"); OUT.mkdir(parents=True,exist_ok=True)
URL="https://cdn.cboe.com/api/global/us_indices/daily_prices/VVIX_History.csv"

def sha(p):
 h=hashlib.sha256()
 with Path(p).open("rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
 return h.hexdigest()

def main():
 r=requests.get(URL,headers={"User-Agent":"Mozilla/5.0 (compatible; SP500Research/1.0)","Accept":"text/csv,*/*"},timeout=90)
 r.raise_for_status()
 p=OUT/"VVIX_History.csv"; p.write_bytes(r.content)
 df=pd.read_csv(p)
 cols={str(c).strip().upper():c for c in df.columns}
 date_col=cols.get("DATE")
 value_col=cols.get("CLOSE") or cols.get("VVIX") or cols.get("VALUE")
 if date_col is None or value_col is None: raise ValueError(f"Unexpected VVIX schema: {list(df.columns)}")
 d=pd.DataFrame({"date":pd.to_datetime(df[date_col],errors="coerce").dt.normalize(),
                 "vvix":pd.to_numeric(df[value_col],errors="coerce")})
 d=d[d["date"].notna()].sort_values("date")
 if d["date"].duplicated().any() or d["vvix"].isna().any() or (d["vvix"]<=0).any():
  raise ValueError("VVIX source has duplicate dates, missing values, or nonpositive values")
 d.to_csv(OUT/"cboe_vvix_daily.csv",index=False)
 main=d[d["date"]>=pd.Timestamp("2007-01-01")]
 end=main["date"].max()
 cal=xcals.get_calendar("XNYS",start="2007-01-03",end=end.strftime("%Y-%m-%d"))
 expected=pd.DatetimeIndex(cal.sessions_in_range(pd.Timestamp("2007-01-03"),end)).tz_localize(None).normalize()
 observed=pd.DatetimeIndex(main["date"])
 missing=expected.difference(observed); extra=observed.difference(expected)
 known_missing=pd.DatetimeIndex(pd.to_datetime(["2010-11-11","2013-05-13"]))
 status="PASS" if len(missing)==0 and len(extra)==0 else ("PASS_WITH_REVIEW" if set(missing)==set(known_missing) and len(extra)==0 else "REVIEW")
 gaps=d["date"].diff().dt.days.dropna()
 main_gaps=main["date"].diff().dt.days.dropna()
 result={"status":status,
  "source_url":URL,"http_status":r.status_code,"content_type":r.headers.get("Content-Type"),
  "source_bytes":len(r.content),"source_sha256":sha(p),"normalized_csv_sha256":sha(OUT/"cboe_vvix_daily.csv"),
  "columns":list(df.columns),"rows":len(d),"first_date":str(d["date"].min().date()),
  "last_date":str(d["date"].max().date()),"min_vvix":float(d["vvix"].min()),"max_vvix":float(d["vvix"].max()),
  "missing_xnys_dates":[str(x.date()) for x in missing],"extra_dates":[str(x.date()) for x in extra],
  "known_missing_post_2007_dates":["2010-11-11","2013-05-13"],
  "post_2007":{"rows":len(main),"first_date":str(main["date"].min().date()),"last_date":str(main["date"].max().date()),
   "max_gap_days":int(main_gaps.max())},
  "missing_date_handling":"Raw source remains unchanged. The daily as-of panel may carry forward the last published close for exactly these two isolated missing sessions, with a stale flag.",
  "gap_counts_calendar_days":{str(int(k)):int(v) for k,v in gaps.value_counts().sort_index().items()},
  "limitations":["VVIX is the CBOE expected volatility of the 30-day forward price of VIX, derived from VIX options.",
   "Daily close is treated as available at the next XNYS session open.",
   "CBOE history file is a current snapshot; no separate historical revision archive is supplied.",
   "VVIX uses Cboe Options Exchange (C1) market data, not all VIX options venues."]}
 (OUT/"validation.json").write_text(json.dumps(result,indent=2))
 print(json.dumps(result,indent=2))
 if result["status"] not in ("PASS","PASS_WITH_REVIEW"): raise SystemExit("VVIX history has unexpected missing/extra XNYS sessions; stop before modeling.")
if __name__=="__main__": main()
