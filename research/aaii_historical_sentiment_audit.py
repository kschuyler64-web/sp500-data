#!/usr/bin/env python3
"""Retrieve and structurally audit AAII's public historical sentiment XLS."""
from __future__ import annotations
import hashlib, json, re, time
from pathlib import Path
import pandas as pd
import requests

OUT=Path("research_output/aaii_historical_audit"); OUT.mkdir(parents=True,exist_ok=True)
URL="https://www.aaii.com/files/surveys/sentiment.xls"
S=requests.Session()
S.headers.update({
 "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36",
 "Accept":"application/vnd.ms-excel,application/octet-stream,*/*",
 "Referer":"https://www.aaii.com/sentimentsurvey/"
})
def sha(p):
 h=hashlib.sha256()
 with Path(p).open("rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
 return h.hexdigest()
def main():
 r=None
 for i in range(4):
  r=S.get(URL,timeout=90)
  if r.status_code in (429,500,502,503,504):
   time.sleep(2**i); continue
  break
 if r is None: raise RuntimeError("No AAII response")
 r.raise_for_status()
 if "excel" not in r.headers.get("Content-Type","").lower() or not r.content.startswith(bytes.fromhex("d0cf11e0a1b11ae1")):
  raise RuntimeError(f"AAII download is not an XLS: status={r.status_code}, type={r.headers.get('Content-Type')}, prefix={r.content[:16].hex()}")
 xls=OUT/"sentiment.xls"; xls.write_bytes(r.content)
 book=pd.ExcelFile(xls,engine="xlrd")
 sheets={}; first_rows={}
 for name in book.sheet_names:
  df=pd.read_excel(xls,sheet_name=name,header=None,dtype=object,engine="xlrd")
  csv_path=OUT/((re.sub(r"[^A-Za-z0-9_-]+","_",name).strip("_") or "sheet")+".csv")
  df.to_csv(csv_path,index=False,header=False)
  rows=[]
  for _,row in df.head(30).iterrows():
   rows.append([None if pd.isna(v) else str(v) for v in row.tolist()])
  first_rows[name]=rows
  sheets[name]={"rows":int(len(df)),"columns":int(len(df.columns)),"csv":csv_path.name,"csv_sha256":sha(csv_path)}
 result={
  "source_url":URL,"http_status":r.status_code,"content_type":r.headers.get("Content-Type"),
  "bytes":len(r.content),"xls_sha256":sha(xls),"magic_bytes":r.content[:8].hex(),
  "sheet_names":book.sheet_names,"sheets":sheets,"first_30_rows":first_rows,
  "source_notes":["No account credentials, cookies, or paid membership used.",
   "This is a current downloadable historical workbook, not by itself proof of point-in-time publication vintages.",
   "Do not backtest until date/value columns, row continuity, publication timing, and historical revisions limitations are assessed."]
 }
 (OUT/"workbook_audit.json").write_text(json.dumps(result,indent=2))
 print(json.dumps(result,indent=2))
if __name__=="__main__": main()
