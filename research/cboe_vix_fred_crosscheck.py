#!/usr/bin/env python3
"""Cross-check official CBOE VIX daily history against FRED VIXCLS."""
from __future__ import annotations
import hashlib,json
from pathlib import Path
import pandas as pd
import requests
import exchange_calendars as xcals

OUT=Path("research_output/cboe_vix_crosscheck"); OUT.mkdir(parents=True,exist_ok=True)
CBOE_URL="https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv"
FRED_URL="https://fred.stlouisfed.org/graph/fredgraph.csv?id=VIXCLS"

def sha(p):
 h=hashlib.sha256()
 with Path(p).open("rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
 return h.hexdigest()

def download(url,path):
 r=requests.get(url,headers={"User-Agent":"Mozilla/5.0 (compatible; SP500Research/1.0)","Accept":"text/csv,*/*"},timeout=90)
 r.raise_for_status(); Path(path).write_bytes(r.content); return r

def main():
 cr=download(CBOE_URL,OUT/"VIX_History.csv")
 fr=download(FRED_URL,OUT/"FRED_VIXCLS.csv")
 c0=pd.read_csv(OUT/"VIX_History.csv")
 f0=pd.read_csv(OUT/"FRED_VIXCLS.csv")
 c=pd.DataFrame({"date":pd.to_datetime(c0["DATE"],errors="coerce").dt.normalize(),
                 "vix_cboe":pd.to_numeric(c0["CLOSE"],errors="coerce")}).dropna().sort_values("date")
 fdate=next((x for x in f0.columns if str(x).lower() in ("observation_date","date")),None)
 if fdate is None: raise ValueError(f"Unexpected FRED schema: {list(f0.columns)}")
 fvalue=next((x for x in f0.columns if x!=fdate),None)
 if fvalue is None: raise ValueError(f"Unexpected FRED VIXCLS schema: {list(f0.columns)}")
 f=pd.DataFrame({"date":pd.to_datetime(f0[fdate],errors="coerce").dt.normalize(),
                 "vix_fred":pd.to_numeric(f0[fvalue],errors="coerce")}).dropna().sort_values("date")
 if c.date.duplicated().any() or f.date.duplicated().any(): raise ValueError("Duplicate VIX dates")
 start=pd.Timestamp("2007-01-03"); end=min(c.date.max(),f.date.max())
 cal=xcals.get_calendar("XNYS",start=start.strftime("%Y-%m-%d"),end=end.strftime("%Y-%m-%d"))
 expected=pd.DatetimeIndex(cal.sessions_in_range(start,end)).tz_localize(None).normalize()
 cmain=c[c.date>=start].copy(); fmain=f[f.date>=start].copy()
 csession=cmain[cmain.date.isin(expected)].copy()
 fsession=fmain[fmain.date.isin(expected)].copy()
 missing_c=expected.difference(pd.DatetimeIndex(csession.date))
 missing_f=expected.difference(pd.DatetimeIndex(fsession.date))
 extra_c=pd.DatetimeIndex(cmain.date).difference(expected)
 extra_f=pd.DatetimeIndex(fmain.date).difference(expected)
 m=csession.merge(fsession,on="date",how="inner")
 m["abs_diff"]=(m.vix_cboe-m.vix_fred).abs()
 mism=m[m.abs_diff>0.01]
 m.to_csv(OUT/"vix_cboe_fred_comparison.csv",index=False)
 csession[["date","vix_cboe"]].to_csv(OUT/"cboe_vix_xnys_only.csv",index=False)
 result={"status":"PASS" if len(missing_c)==0 and len(missing_f)==0 and len(extra_f)==0 and len(mism)==0 else "REVIEW",
  "cboe_source":{"url":CBOE_URL,"http_status":cr.status_code,"bytes":(OUT/"VIX_History.csv").stat().st_size,
    "sha256":sha(OUT/"VIX_History.csv"),"rows":len(c),"first_date":str(c.date.min().date()),"last_date":str(c.date.max().date()),
    "extra_non_xnys_dates":[str(x.date()) for x in extra_c]},
  "fred_source":{"url":FRED_URL,"http_status":fr.status_code,"bytes":(OUT/"FRED_VIXCLS.csv").stat().st_size,
    "sha256":sha(OUT/"FRED_VIXCLS.csv"),"rows":len(f),"first_date":str(f.date.min().date()),"last_date":str(f.date.max().date()),
    "extra_non_xnys_dates":[str(x.date()) for x in extra_f]},
  "comparison":{"start":str(start.date()),"end":str(end.date()),"expected_xnys_sessions":len(expected),
    "cboe_xnys_rows":len(csession),"fred_xnys_rows":len(fsession),"matched_rows":len(m),
    "missing_cboe_xnys_dates":[str(x.date()) for x in missing_c],
    "missing_fred_xnys_dates":[str(x.date()) for x in missing_f],
    "mismatch_count_gt_0_01":len(mism),"max_abs_difference":float(m.abs_diff.max()) if len(m) else None,
    "mean_abs_difference":float(m.abs_diff.mean()) if len(m) else None},
  "model_use_recommendation":"Use CBOE values restricted to XNYS sessions only if the CBOE and FRED values match on every XNYS session; ignore CBOE calendar dates outside XNYS for SPY-aligned modelling.",
  "limitations":["FRED VIXCLS is used only as an independent cross-check; CBOE remains the primary index source.",
    "Both series are current historical snapshots, not point-in-time archives."]}
 (OUT/"validation.json").write_text(json.dumps(result,indent=2))
 print(json.dumps(result,indent=2))
 if result["status"]!="PASS": raise SystemExit("CBOE/FRED VIX cross-check failed; do not model VRP.")
if __name__=="__main__": main()
