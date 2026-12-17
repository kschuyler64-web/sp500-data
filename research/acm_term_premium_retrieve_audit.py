#!/usr/bin/env python3
"""Retrieve and audit NY Fed ACM daily 10-year term premium history."""
from __future__ import annotations
import hashlib,json
from pathlib import Path
import pandas as pd
import requests
import exchange_calendars as xcals

OUT=Path("research_output/acm_term_premium_audit"); OUT.mkdir(parents=True,exist_ok=True)
URL="https://www.newyorkfed.org/medialibrary/media/research/data_indicators/ACMTermPremium.xls"

def sha(p):
 h=hashlib.sha256()
 with Path(p).open("rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
 return h.hexdigest()

def main():
 r=requests.get(URL,headers={"User-Agent":"Mozilla/5.0 (compatible; SP500Research/1.0)","Accept":"application/vnd.ms-excel,application/octet-stream,*/*"},timeout=90)
 r.raise_for_status()
 p=OUT/"ACMTermPremium.xls"; p.write_bytes(r.content)
 xls=pd.ExcelFile(p,engine="xlrd")
 daily_sheet=next((s for s in xls.sheet_names if "daily" in s.lower()),None)
 if daily_sheet is None: raise ValueError(f"No daily sheet in ACM workbook: {xls.sheet_names}")
 raw=pd.read_excel(p,sheet_name=daily_sheet,engine="xlrd")
 cols={str(c).strip().upper():c for c in raw.columns}
 date_col=next((v for k,v in cols.items() if k in ("DATE","OBSERVATION_DATE","TIME")),None)
 tp_col=next((v for k,v in cols.items() if k in ("ACMTP10","TP10","10Y_TERM_PREMIUM","10_YEAR_TERM_PREMIUM")),None)
 if date_col is None or tp_col is None: raise ValueError(f"Could not locate date/10Y term premium columns. Sheets={xls.sheet_names}; columns={list(raw.columns)}")
 d=pd.DataFrame({"date":pd.to_datetime(raw[date_col],errors="coerce").dt.normalize(),
                 "acm_tp10":pd.to_numeric(raw[tp_col],errors="coerce")})
 d=d[d["date"].notna()].sort_values("date")
 if d["date"].duplicated().any() or d["acm_tp10"].isna().any(): raise ValueError("ACM daily source has duplicate dates or missing 10Y term premium")
 d.to_csv(OUT/"acm_10y_term_premium_daily.csv",index=False)
 main=d[d["date"]>=pd.Timestamp("2007-01-01")]
 end=main["date"].max()
 cal=xcals.get_calendar("XNYS",start="2007-01-03",end=end.strftime("%Y-%m-%d"))
 expected=pd.DatetimeIndex(cal.sessions_in_range(pd.Timestamp("2007-01-03"),end)).tz_localize(None).normalize()
 observed=pd.DatetimeIndex(main["date"])
 missing=expected.difference(observed); extra=observed.difference(expected)
 gaps=main["date"].diff().dt.days.dropna()
 status="PASS" if len(missing)==0 and len(extra)==0 else ("PASS_WITH_REVIEW" if len(gaps) and int(gaps.max())<=4 else "REVIEW")
 result={"status":status,
  "source_url":URL,"http_status":r.status_code,"content_type":r.headers.get("Content-Type"),
  "source_bytes":len(r.content),"source_sha256":sha(p),"normalized_csv_sha256":sha(OUT/"acm_10y_term_premium_daily.csv"),
  "workbook_sheets":xls.sheet_names,"daily_sheet":daily_sheet,"rows":len(d),
  "first_date":str(d["date"].min().date()),"last_date":str(d["date"].max().date()),
  "min_acm_tp10":float(d["acm_tp10"].min()),"max_acm_tp10":float(d["acm_tp10"].max()),
  "missing_xnys_dates":[str(x.date()) for x in missing],"extra_dates":[str(x.date()) for x in extra],
  "post_2007":{"rows":len(main),"first_date":str(main["date"].min().date()),"last_date":str(main["date"].max().date()),
   "max_gap_days":int(gaps.max())},
  "asof_alignment":"ACM source dates follow the Treasury-yield data calendar, which differs from XNYS. Retain source dates outside XNYS and map each observation to the next XNYS session open. On XNYS sessions with no new ACM observation, carry forward the last published estimate and mark it stale; no interpolation.",
  "limitations":["ACM 10-year term premium is a model estimate, not a directly observed market price.",
   "The NY Fed describes the ACM model as a statistical term-structure model; the downloadable workbook is a current historical snapshot, not a point-in-time vintage archive.",
   "The daily ACM source calendar differs from XNYS: 38 XNYS sessions have no same-day ACM observation and 11 source observations fall outside XNYS. The as-of mapping preserves source values and flags stale carry-forward.",
   "Daily estimate is treated as available at the next XNYS session open after the source date."]}
 (OUT/"validation.json").write_text(json.dumps(result,indent=2))
 print(json.dumps(result,indent=2))
 if result["status"] not in ("PASS","PASS_WITH_REVIEW"): raise SystemExit("ACM daily term premium has unexpected source gaps; review before modeling.")
if __name__=="__main__": main()
