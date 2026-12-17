#!/usr/bin/env python3
"""Retrieve and audit CBOE Index Options put/call ratio history."""
from __future__ import annotations
import concurrent.futures, csv, hashlib, json, time
from pathlib import Path
import pandas as pd
import requests
import exchange_calendars as xcals

OUT=Path("research_output/cboe_index_put_call"); OUT.mkdir(parents=True,exist_ok=True)
LEGACY_URL="https://cdn.cboe.com/resources/options/volume_and_call_put_ratios/indexpc.csv"
DAILY_BASE="https://cdn.cboe.com/data/us/options/market_statistics/daily/"
START=pd.Timestamp("2019-10-07")
END=pd.Timestamp("2026-12-15")

def sha(path):
 h=hashlib.sha256()
 with Path(path).open("rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
 return h.hexdigest()

def get_legacy():
 s=requests.Session()
 s.headers.update({"User-Agent":"Mozilla/5.0 (compatible; SP500Research/1.0)","Accept":"text/csv,*/*"})
 r=s.get(LEGACY_URL,timeout=90); r.raise_for_status()
 p=OUT/"cboe_indexpc_legacy.csv"; p.write_bytes(r.content)
 if len(r.content)<10000 or b"DATE,CALL,PUT" not in r.content.upper():
  raise ValueError("Legacy CBOE indexpc.csv does not match expected CSV structure")
 # CBOE legacy file has two explanatory rows, then the header row.
 df=pd.read_csv(p,skiprows=2)
 date_col=next((c for c in df.columns if str(c).strip().upper()=="DATE"),None)
 ratio_col=next((c for c in df.columns if "P/C" in str(c).upper()),None)
 if date_col is None or ratio_col is None: raise ValueError(f"Unexpected legacy columns: {list(df.columns)}")
 df["date"]=pd.to_datetime(df[date_col],errors="coerce").dt.normalize()
 df["index_pc"]=pd.to_numeric(df[ratio_col],errors="coerce")
 df=df[df.date.notna()].sort_values("date")
 if df.date.duplicated().any() or df.index_pc.isna().any() or (df.index_pc<=0).any():
  raise ValueError("Legacy CBOE indexpc data integrity failure")
 return df[["date","index_pc"]].copy(),{"url":LEGACY_URL,"bytes":len(r.content),"sha256":sha(p),"first":str(df.date.min().date()),"last":str(df.date.max().date()),"rows":len(df),"columns":list(df.columns)}

def fetch_one(dt):
 url=DAILY_BASE+dt.strftime("%Y-%m-%d")+"_daily_options"
 headers={"User-Agent":"Mozilla/5.0 (compatible; SP500Research/1.0)","Accept":"application/json"}
 last=None
 for attempt in range(4):
  try:
   r=requests.get(url,headers=headers,timeout=45)
   if r.status_code in (429,500,502,503,504):
    time.sleep(2**attempt); continue
   if r.status_code!=200:
    return {"date":dt.strftime("%Y-%m-%d"),"status":r.status_code,"url":url,"error":r.text[:160]}
   data=r.json()
   ratios={x.get("name"):x.get("value") for x in data.get("ratios",[])}
   value=ratios.get("INDEX PUT/CALL RATIO")
   if value is None:
    return {"date":dt.strftime("%Y-%m-%d"),"status":200,"url":url,"error":"missing INDEX PUT/CALL RATIO field"}
   value=float(value)
   if not (value>0 and value<20):
    return {"date":dt.strftime("%Y-%m-%d"),"status":200,"url":url,"error":f"implausible ratio {value}"}
   ixvol=next((x for x in data.get("INDEX OPTIONS",[]) if x.get("name")=="VOLUME"),{})
   time.sleep(0.15)
   return {"date":dt.strftime("%Y-%m-%d"),"status":200,"index_pc":value,
           "index_call_volume":ixvol.get("call"),"index_put_volume":ixvol.get("put"),
           "url":url,"raw_payload":data}
  except Exception as e:
   last=str(e); time.sleep(2**attempt)
 return {"date":dt.strftime("%Y-%m-%d"),"status":None,"url":url,"error":last}

def main():
 legacy,legacy_meta=get_legacy()
 cal=xcals.get_calendar("XNYS",start="2006-11-01",end="2026-12-31")
 sessions=cal.sessions_in_range(START,END)
 dates=pd.DatetimeIndex(sessions).tz_localize(None).normalize()
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
  daily=list(pool.map(fetch_one,list(dates)))
 ok=[x for x in daily if x.get("status")==200 and x.get("index_pc") is not None]
 bad=[x for x in daily if x not in ok]
 # Preserve every successful source JSON response in a compact line-oriented raw archive.
 with (OUT/"cboe_daily_api_raw.jsonl").open("w",encoding="utf-8") as f:
  for item in ok:
   f.write(json.dumps({"date":item["date"],"url":item["url"],"payload":item["raw_payload"]},separators=(",",":"))+"\\n")
 current=pd.DataFrame(ok)
 current["date"]=pd.to_datetime(current.date)
 current=current[["date","index_pc","index_call_volume","index_put_volume"]].sort_values("date")
 if current.date.duplicated().any(): raise ValueError("Duplicate dates in CBOE daily API")
 combined=pd.concat([legacy[legacy.date<pd.Timestamp("2019-10-07")],current],ignore_index=True).sort_values("date")
 combined=combined[combined.date>=pd.Timestamp("2006-11-01")]
 if combined.date.duplicated().any(): raise ValueError("Duplicate dates across legacy/current CBOE sources")
 combined.to_csv(OUT/"cboe_index_put_call_daily.csv",index=False)
 # Expected XNYS sessions over the complete series; legacy data can have a documented methodology break in 2012.
 full_sessions=cal.sessions_in_range(pd.Timestamp("2006-11-01"),END)
 expected=pd.DatetimeIndex(full_sessions).tz_localize(None).normalize()
 observed=pd.DatetimeIndex(combined.date)
 missing=expected.difference(observed)
 extra=observed.difference(expected)
 # Do not require pre-2019 full history to include weekends or dates without trading; XNYS calendar is the reference.
 summary={
  "status":"PASS" if len(bad)==0 and len(missing)==0 and len(extra)==0 else "REVIEW",
  "source":"CBOE official Index Volume and Put/Call Ratios CSV + CBOE dated daily options JSON",
  "legacy":legacy_meta,
  "current_api":{"start":str(START.date()),"end":str(END.date()),"expected_xnys_sessions":len(dates),"successful_records":len(ok),
    "failed_or_missing_records":len(bad),"failures":bad[:100]},
  "combined":{"rows":len(combined),"first_date":str(combined.date.min().date()),"last_date":str(combined.date.max().date()),
    "missing_xnys_dates":[str(x.date()) for x in missing],"extra_dates":[str(x.date()) for x in extra],
    "min_ratio":float(combined.index_pc.min()),"max_ratio":float(combined.index_pc.max()),
    "zero_values":int((combined.index_pc==0).sum()),
    "normalized_csv_sha256":sha(OUT/"cboe_index_put_call_daily.csv"),
    "raw_daily_jsonl_sha256":sha(OUT/"cboe_daily_api_raw.jsonl")},
  "methodology_break":{"date":"2012-06-01","description":"CBOE legacy file notes index volume through 2012-05-31 is based on cleared OCC volume; after 2012-05-31 it is preliminary reported volume. Main model sample begins 2012-06-01."},
  "availability":"Daily ratio is treated as known only at the next XNYS session open after its trade date.",
  "limitations":["CBOE says the convenience volume/put-call data are not guaranteed accurate.",
    "The legacy-to-daily API transition is joined at 2019-10-07 after the legacy file ends 2019-10-04; there is no overlapping business day for cross-source reconciliation.",
    "CBOE index options are a CBOE exchange subset, not necessarily all U.S. index option trading.",
    "The legacy volume methodology changed on 2012-06-01; model sample excludes earlier data."]
 }
 (OUT/"cboe_index_put_call_validation.json").write_text(json.dumps(summary,indent=2))
 print(json.dumps(summary,indent=2))
 if summary["status"]!="PASS": raise SystemExit("CBOE index put/call history has missing/invalid dates; do not model.")
if __name__=="__main__": main()
