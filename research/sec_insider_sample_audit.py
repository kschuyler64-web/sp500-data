#!/usr/bin/env python3
"""Inspect SEC quarterly Insider Transactions Data Set structure using two sample quarters."""
from __future__ import annotations
import hashlib,json,zipfile,io
from pathlib import Path
import pandas as pd
import requests

OUT=Path("research_output/sec_insider_sample_audit"); OUT.mkdir(parents=True,exist_ok=True)
BASE="https://www.sec.gov/files/datastandardsinnovation/data/insider-transactions-data-sets"
QUARTERS=["2007q1","2026q3"]
HEADERS={"User-Agent":"SP500CapitalAllocationResearch/1.0 (https://github.com/kschuyler64-web/sp500-data)","Accept":"application/zip,application/octet-stream,*/*"}

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def main():
 out={}
 for q in QUARTERS:
  url=f"{BASE}/{q}_form345.zip"
  r=requests.get(url,headers=HEADERS,timeout=120)
  r.raise_for_status()
  zpath=OUT/f"{q}_form345.zip"; zpath.write_bytes(r.content)
  with zipfile.ZipFile(io.BytesIO(r.content)) as z:
   names=z.namelist()
   sub=next((n for n in names if "SUBMISSION" in n.upper() and n.lower().endswith((".tsv",".txt"))),None)
   ndt=next((n for n in names if "NONDERIV_TRANS" in n.upper() and n.lower().endswith((".tsv",".txt"))),None)
   if not sub or not ndt: raise ValueError(f"Expected SEC tables missing in {q}: {names}")
   with z.open(sub) as f: sub_head=pd.read_csv(f,sep="\\t",dtype=str,nrows=10)
   with z.open(ndt) as f: ndt_head=pd.read_csv(f,sep="\\t",dtype=str,nrows=10)
   with z.open(sub) as f: sub_all=pd.read_csv(f,sep="\\t",dtype=str)
   with z.open(ndt) as f: ndt_all=pd.read_csv(f,sep="\\t",dtype=str)
   joined=ndt_all.merge(sub_all[["ACCESSION_NUMBER","FILING_DATE","DOCUMENT_TYPE","ISSUERCIK","ISSUERTRADINGSYMBOL"]],on="ACCESSION_NUMBER",how="left",validate="many_to_one")
   out[q]={"url":url,"http_status":r.status_code,"zip_bytes":len(r.content),"zip_sha256":sha_bytes(r.content),
    "zip_files":names,"submission_file":sub,"nonderiv_trans_file":ndt,
    "submission_rows":len(sub_all),"nonderiv_trans_rows":len(ndt_all),
    "submission_columns":list(sub_head.columns),"nonderiv_trans_columns":list(ndt_head.columns),
    "document_types":sub_all["DOCUMENT_TYPE"].value_counts(dropna=False).to_dict(),
    "transaction_codes":ndt_all["TRANS_CODE"].value_counts(dropna=False).to_dict(),
    "join_unmatched_rows":int(joined["FILING_DATE"].isna().sum()),
    "filing_date_min":str(pd.to_datetime(joined.FILING_DATE,errors="coerce").min()),
    "filing_date_max":str(pd.to_datetime(joined.FILING_DATE,errors="coerce").max()),
    "transaction_date_min":str(pd.to_datetime(joined.TRANS_DATE,errors="coerce").min()),
    "transaction_date_max":str(pd.to_datetime(joined.TRANS_DATE,errors="coerce").max())}
  (OUT/f"{q}_submission_sample.csv").write_text(sub_head.to_csv(index=False))
  (OUT/f"{q}_nonderiv_sample.csv").write_text(ndt_head.to_csv(index=False))
 result={"status":"PASS","quarters":out,
  "SEC_data_page":"https://www.sec.gov/data-research/sec-markets-data/insider-transactions-data-sets",
  "methodology_note":"SEC quarterly tables are as-filed. FILING_DATE is the information availability date; transaction date is not the availability date. Initial screen will use original Form 4 filings only and P/S non-derivative transaction codes, with filing date as the as-of timestamp.",
  "limitations":["SEC quarterly bulk datasets may contain as-filed errors and redundancies; amendments must not rewrite historical signals.",
   "The full historical extraction requires downloading quarterly files from 2007 Q1 through 2026 Q3.",
   "No paid data source is used."]}
 (OUT/"validation.json").write_text(json.dumps(result,indent=2))
 print(json.dumps(result,indent=2))
if __name__=="__main__": main()
