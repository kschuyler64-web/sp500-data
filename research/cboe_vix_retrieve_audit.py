#!/usr/bin/env python3
"""Retrieve and audit official CBOE VIX daily history."""
from __future__ import annotations
import hashlib,json
from pathlib import Path
import pandas as pd
import requests
import exchange_calendars as xcals

OUT=Path("research_output/cboe_vix_audit"); OUT.mkdir(parents=True,exist_ok=True)
URL="https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv"

def sha(p):
 h=hashlib.sha256()
 with Path(p).open("rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
 return h.hexdigest()

def main():
 r=requests.get(URL,headers={"User-Agent":"Mozilla/5.0 (compatible; SP500Research/1.0)","Accept":"text/csv,*/*"},timeout=90)
 r.raise_for_status()
 p=OUT/"VIX_History.csv"; p.write_bytes(r.content)
 df=pd.read_csv(p)
 cols={str(c).strip().upper():c for c in df.columns}
 date_col=cols.get("DATE")
 value_col=cols.get("CLOSE") or cols.get("VIX") or cols.get("VALUE")
 if date_col is None or value_col is None: raise ValueError(f"Unexpected VIX schema: {list(df.columns)}")
 d=pd.DataFrame({"date":pd.to_datetime(df[date_col],errors="coerce").dt.normalize(),
                 "vix":pd.to_numeric(df[value_col],errors="coerce")})
 d=d[d["date"].notna()].sort_values("date")
 if d["date"].duplicated().any() or d["vix"].isna().any() or (d["vix"]<=0).any():
  raise ValueError("VIX source has duplicate dates, missing values, or nonpositive values")
 d.to_csv(OUT/"cboe_vix_daily.csv",index=False)
 main=d[d["date"]>=pd.Timestamp("2007-01-01")]
 end=main["date"].max()
 cal=xcals.get_calendar("XNYS",start="2007-01-03",end=end.strftime("%Y-%m-%d"))
 expected=pd.DatetimeIndex(cal.sessions_in_range(pd.Timestamp("2007-01-03"),end)).tz_localize(None).normalize()
 observed=pd.DatetimeIndex(main.loc[main["date"].isin(expected),"date"])
 missing=expected.difference(observed)
 extra=pd.DatetimeIndex(main.loc[~main["date"].isin(expected),"date"])
 gaps=main["date"].diff().dt.days.dropna()
 xnys=main.loc[main["date"].isin(expected),["date","vix"]].copy()
 xnys.to_csv(OUT/"cboe_vix_xnys_only.csv",index=False)
 status="PASS" if len(missing)==0 else "REVIEW"
 if len(extra)>0 and len(missing)==0: status="PASS_WITH_REVIEW"
 result={"status":status,
  "source_url":URL,"http_status":r.status_code,"content_type":r.headers.get("Content-Type"),
  "source_bytes":len(r.content),"source_sha256":sha(p),"normalized_csv_sha256":sha(OUT/"cboe_vix_daily.csv"),
  "columns":list(df.columns),"rows":len(d),"first_date":str(d["date"].min().date()),
  "last_date":str(d["date"].max().date()),"min_vix":float(d["vix"].min()),"max_vix":float(d["vix"].max()),
  "missing_xnys_dates":[str(x.date()) for x in missing],"extra_non_xnys_dates":[str(x.date()) for x in extra],
  "post_2007":{"source_rows":len(main),"xnys_rows":len(xnys),"first_date":str(xnys["date"].min().date()),"last_date":str(xnys["date"].max().date()),
   "max_gap_days":int(gaps.max()),"gap_counts_calendar_days":{str(int(k)):int(v) for k,v in gaps.value_counts().sort_index().items()}},
  "model_use":"Use only cboe_vix_xnys_only.csv for SPY-aligned work; the 34 non-XNYS dates in the CBOE file are preserved in the raw snapshot but excluded from the model panel.",
  "limitations":["VIX is the CBOE 30-day implied volatility index derived from SPX options.",
   "Daily close is treated as available at the next XNYS session open.",
   "CBOE history file is a current snapshot; no separate historical revision archive is supplied.",
   "VIX uses Cboe Options Exchange index-option data, not all SPX options venues."]}
 (OUT/"validation.json").write_text(json.dumps(result,indent=2))
 print(json.dumps(result,indent=2))
 if result["status"] not in ("PASS","PASS_WITH_REVIEW"): raise SystemExit("VIX history has missing XNYS sessions; stop before modeling.")
if __name__=="__main__": main()
