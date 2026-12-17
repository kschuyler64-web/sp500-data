#!/usr/bin/env python3
"""Probe CBOE official put/call history and dated daily API endpoints."""
import hashlib, json, time
from pathlib import Path
import requests

OUT=Path("research_output/cboe_put_call_probe"); OUT.mkdir(parents=True,exist_ok=True)
BASE="https://cdn.cboe.com/data/us/options/market_statistics/daily/"
DATES=["2019-10-03","2019-10-07","2020-01-02","2021-01-04","2023-01-03","2024-01-02","2025-01-02","2026-03-27","2026-12-15"]
URLS={"legacy_equity_csv":"https://cdn.cboe.com/resources/options/volume_and_call_put_ratios/equitypc.csv"}
S=requests.Session(); S.headers.update({"User-Agent":"Mozilla/5.0 (compatible; SP500Research/1.0)","Accept":"application/json,text/csv,*/*"})
def sha(p):
 h=hashlib.sha256()
 with open(p,"rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
 return h.hexdigest()
def get(url,name):
 last=None
 for i in range(4):
  try:
   r=S.get(url,timeout=60); last=r
   if r.status_code in (429,500,502,503,504): time.sleep(2**i); continue
   p=OUT/name; p.write_bytes(r.content)
   result={"url":url,"status":r.status_code,"content_type":r.headers.get("Content-Type"),
           "bytes":len(r.content),"sha256":sha(p),"file":p.name}
   if r.status_code==200 and "json" in r.headers.get("Content-Type","").lower():
    try:
     d=r.json(); ratios={x.get("name"):x.get("value") for x in d.get("ratios",[])}
     result["equity_put_call_ratio"]=ratios.get("EQUITY PUT/CALL RATIO")
     result["total_put_call_ratio"]=ratios.get("TOTAL PUT/CALL RATIO")
     result["index_put_call_ratio"]=ratios.get("INDEX PUT/CALL RATIO")
    except Exception as e: result["json_error"]=str(e)
   else: result["preview"]=r.text[:160] if len(r.content) else ""
   return result
  except Exception as e: last=e; time.sleep(2**i)
 return {"url":url,"error":str(last)}
def main():
 results=[get(URLS["legacy_equity_csv"],"legacy_equitypc.csv")]
 for dt in DATES:
  results.append(get(BASE+dt+"_daily_options","daily_"+dt+".json"))
 out={"results":results,"historical_coverage_note":"CBOE official page lists the legacy Equity Volume and Put/Call Ratio CSV from 2006-11-01 to 2019-10-04; this probe checks whether the dated JSON endpoint fills the post-2019 history.",
      "decision":"CONTIGUOUS" if all(x.get("status")==200 and x.get("equity_put_call_ratio") is not None for x in results[1:]) else "GAPPED_OR_UNAVAILABLE",
      "notes":["No paid CBOE DataShop data or third-party paid data used.","A 200 response must contain a valid equity put/call ratio; an error body is not treated as a valid observation."]}
 (OUT/"probe_manifest.json").write_text(json.dumps(out,indent=2)); print(json.dumps(out,indent=2))
if __name__=="__main__": main()
