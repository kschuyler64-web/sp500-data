#!/usr/bin/env python3
"""Probe AAII public historical sentiment download access; no login or paid access."""
import hashlib, json, time
from pathlib import Path
import requests

OUT=Path("research_output/aaii_probe"); OUT.mkdir(parents=True,exist_ok=True)
URL="https://www.aaii.com/files/surveys/sentiment.xls"
PAGE="https://www.aaii.com/sentimentsurvey/sent_results"
S=requests.Session()
S.headers.update({
 "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36",
 "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
 "Referer":"https://www.aaii.com/sentimentsurvey/"
})
def digest(p):
 h=hashlib.sha256()
 with open(p,"rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
 return h.hexdigest()
def fetch(url,path):
 last=None
 for i in range(4):
  try:
   r=S.get(url,timeout=60)
   last=r
   if r.status_code in (429,500,502,503,504):
    time.sleep(2**i); continue
   p=OUT/path
   p.write_bytes(r.content)
   return {"url":r.url,"status":r.status_code,"content_type":r.headers.get("Content-Type"),
     "content_length_header":r.headers.get("Content-Length"),"bytes":len(r.content),
     "sha256":digest(p),"saved_path":str(p),"preview":r.text[:500] if "text" in r.headers.get("Content-Type","") or "html" in r.headers.get("Content-Type","") else r.content[:16].hex()}
  except Exception as e:
   last=e; time.sleep(2**i)
 return {"url":url,"error":str(last)}
def main():
 page=fetch(PAGE,"aaii_historical_results.html")
 xls=fetch(URL,"sentiment.xls")
 result={"historical_results_page":page,"direct_xls_download":xls,
  "decision":"ACCESSIBLE" if xls.get("status")==200 and xls.get("bytes",0)>10000 and xls.get("content_type","").lower().find("html")<0 else "BLOCKED_OR_NOT_A_VALID_XLS",
  "notes":["No credentials, cookies from a user account, or paid membership were used.",
   "A successful response must still be parsed and audited before any backtest."]}
 (OUT/"probe_manifest.json").write_text(json.dumps(result,indent=2))
 print(json.dumps(result,indent=2))
 if result["decision"]!="ACCESSIBLE": raise SystemExit("AAII historical XLS not publicly retrievable in this environment.")
if __name__=="__main__": main()
