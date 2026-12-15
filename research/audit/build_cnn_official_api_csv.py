#!/usr/bin/env python3
"""Fetch CNN's official Fear & Greed graphdata endpoint and build a daily CSV."""
import argparse, hashlib, json
from datetime import UTC, datetime
from pathlib import Path
import pandas as pd
import requests

URL="https://production.dataviz.cnn.io/index/fearandgreed/graphdata/2021-02-01"
HEADERS={"User-Agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
 "Accept":"application/json, text/plain, */*","Origin":"https://www.cnn.com","Referer":"https://www.cnn.com/"}

def main():
 ap=argparse.ArgumentParser()
 ap.add_argument("--csv-out",required=True);ap.add_argument("--json-out",required=True);ap.add_argument("--summary-out",required=True)
 a=ap.parse_args()
 resp=requests.get(URL,headers=HEADERS,timeout=60);resp.raise_for_status()
 raw=resp.content
 Path(a.json_out).parent.mkdir(parents=True,exist_ok=True)
 Path(a.json_out).write_bytes(raw)
 payload=resp.json()
 hist=(payload.get("fear_and_greed_historical") or {}).get("data") or []
 if not hist:raise ValueError("CNN official endpoint returned no historical headline data")
 rows=[]
 for item in hist:
  ts=datetime.fromtimestamp(item["x"]/1000,tz=UTC)
  rows.append({"timestamp_utc":ts.isoformat(),"date":ts.date().isoformat(),
    "fear greed":float(item["y"]),"rating":str(item.get("rating",""))})
 d=pd.DataFrame(rows).sort_values(["date","timestamp_utc"])
 raw_points=len(d)
 d=d.groupby("date",as_index=False).tail(1).sort_values("date").reset_index(drop=True)
 if d.date.duplicated().any():raise ValueError("CNN official daily deduplication failed")
 if (d["fear greed"].lt(0)|d["fear greed"].gt(100)).any():raise ValueError("CNN score outside 0-100")
 if d.date.iloc[0]!="2021-02-01":raise ValueError(f"Unexpected CNN first date {d.date.iloc[0]}")
 Path(a.csv_out).parent.mkdir(parents=True,exist_ok=True)
 d.to_csv(a.csv_out,index=False,float_format="%.15g")
 summary={"source_url":URL,"raw_response_sha256":hashlib.sha256(raw).hexdigest(),
  "csv_sha256":hashlib.sha256(Path(a.csv_out).read_bytes()).hexdigest(),
  "raw_points":raw_points,"daily_rows":len(d),"duplicate_date_groups":raw_points-len(d),
  "first_date":str(d.date.iloc[0]),"last_date":str(d.date.iloc[-1]),
  "latest_score":float(d["fear greed"].iloc[-1]),"latest_rating":str(d.rating.iloc[-1]),
  "latest_timestamp_utc":str(d.timestamp_utc.iloc[-1])}
 Path(a.summary_out).write_text(json.dumps(summary,indent=2))
 print(json.dumps(summary,indent=2))
if __name__=="__main__":main()
