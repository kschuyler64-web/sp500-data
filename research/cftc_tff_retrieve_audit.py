#!/usr/bin/env python3
"""Retrieve and audit official CFTC TFF Futures Only E-mini S&P 500 positioning."""
from __future__ import annotations
import hashlib, json, time
from pathlib import Path
import pandas as pd
import requests

OUT=Path("research_output/cftc_tff_audit")
OUT.mkdir(parents=True,exist_ok=True)
DATASET="gpe5-46if"
CODE="13874A"
START="2010-07-22"
END="2026-12-14"  # exclusive: keep weekly reporting regime only
BASE="https://publicreporting.cftc.gov"

def sha(path):
 h=hashlib.sha256()
 with Path(path).open("rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
 return h.hexdigest()

def get(url,params=None):
 s=requests.Session()
 s.headers.update({"User-Agent":"SP500CapitalAllocationResearch/1.0 (public data audit)","Accept":"application/json"})
 last=None
 for attempt in range(5):
  try:
   r=s.get(url,params=params,timeout=90)
   if r.status_code in (429,500,502,503,504):
    time.sleep(2**attempt); continue
   r.raise_for_status()
   return r
  except Exception as e:
   last=e; time.sleep(2**attempt)
 raise RuntimeError(f"Request failed: {url}: {last}")

def main():
 meta_url=f"{BASE}/api/views/{DATASET}.json"
 meta_r=get(meta_url)
 metadata=meta_r.json()
 (OUT/"dataset_metadata.json").write_text(json.dumps(metadata,indent=2))
 fields={x.get("fieldName"):x for x in metadata.get("columns",[]) if x.get("fieldName")}
 required=["report_date_as_yyyy_mm_dd","contract_market_name","cftc_contract_market_code",
  "open_interest_all","asset_mgr_positions_long","asset_mgr_positions_short",
  "lev_money_positions_long","lev_money_positions_short"]
 missing=[x for x in required if x not in fields]
 if missing: raise ValueError(f"Official metadata lacks required API fields: {missing}")
 select=",".join(["id"]+required)
 where=(f"cftc_contract_market_code='{CODE}' "
        f"AND report_date_as_yyyy_mm_dd >= '{START}T00:00:00.000' "
        f"AND report_date_as_yyyy_mm_dd < '{END}T00:00:00.000'")
 params={"$select":select,"$where":where,"$order":"report_date_as_yyyy_mm_dd ASC","$limit":"5000"}
 url=f"{BASE}/resource/{DATASET}.json"
 data_r=get(url,params)
 rows=data_r.json()
 if not isinstance(rows,list) or len(rows)==0: raise ValueError("CFTC API returned no matching records")
 raw_path=OUT/"cftc_tff_eminisp500_raw.json"
 raw_path.write_text(json.dumps(rows,separators=(",",":")))
 d=pd.DataFrame(rows)
 d.to_csv(OUT/"cftc_tff_eminisp500_raw.csv",index=False)
 d["report_date"]=pd.to_datetime(d["report_date_as_yyyy_mm_dd"],errors="coerce").dt.normalize()
 if d.report_date.isna().any(): raise ValueError("Invalid report dates")
 if d.report_date.duplicated().any(): raise ValueError("Duplicate report dates for selected E-mini contract")
 if set(d["cftc_contract_market_code"].astype(str))!={CODE}: raise ValueError("Unexpected contract market code")
 names=sorted(d["contract_market_name"].dropna().astype(str).unique().tolist())
 if names!=["E-MINI S&P 500"]: raise ValueError(f"Unexpected contract names: {names}")
 numeric=["open_interest_all","asset_mgr_positions_long","asset_mgr_positions_short",
  "lev_money_positions_long","lev_money_positions_short"]
 for col in numeric: d[col]=pd.to_numeric(d[col],errors="coerce")
 nulls={c:int(d[c].isna().sum()) for c in numeric}
 if any(nulls.values()): raise ValueError(f"Null/non-numeric positions: {nulls}")
 if (d.open_interest_all<=0).any(): raise ValueError("Nonpositive open interest")
 if (d[numeric[1:]]<0).any().any(): raise ValueError("Negative long/short position count")
 if (d.report_date<pd.Timestamp(START)).any() or (d.report_date>=pd.Timestamp(END)).any():
  raise ValueError("Report dates outside frozen sample")
 d=d.sort_values("report_date").reset_index(drop=True)
 gaps=d.report_date.diff().dt.days.dropna()
 gap_counts={str(int(k)):int(v) for k,v in gaps.value_counts().sort_index().items()}
 # Flag gaps > 10 days for human review; > 14 days is a hard stop.
 long_gaps=d.loc[d.report_date.diff().dt.days>10,["report_date"]].copy()
 long_gaps["gap_days"]=d.report_date.diff().dt.days[d.report_date.diff().dt.days>10].to_numpy()
 if (gaps>14).any(): raise ValueError(f"Unexpected report-date gap >14 days: {long_gaps.to_dict('records')}")
 d["lev_money_net_oi"]=(d.lev_money_positions_long-d.lev_money_positions_short)/d.open_interest_all
 d["asset_mgr_net_oi"]=(d.asset_mgr_positions_long-d.asset_mgr_positions_short)/d.open_interest_all
 d["lev_money_net_oi_change4"]=d.lev_money_net_oi-d.lev_money_net_oi.shift(4)
 d["asset_mgr_net_oi_change4"]=d.asset_mgr_net_oi-d.asset_mgr_net_oi.shift(4)
 d.to_csv(OUT/"cftc_tff_eminisp500_audited.csv",index=False)
 result={"status":"PASS_WITH_REVIEW" if len(long_gaps)>0 else "PASS",
  "dataset_id":DATASET,"dataset_title":metadata.get("name"),
  "dataset_last_updated":metadata.get("rowsUpdatedAt"),
  "source_url":url,"query_parameters":params,
  "contract_market_name":names[0],"cftc_contract_market_code":CODE,
  "rows":len(d),"first_report_date":str(d.report_date.min().date()),"last_report_date":str(d.report_date.max().date()),
  "report_day_of_week_counts":{str(k):int(v) for k,v in d.report_date.dt.day_name().value_counts().items()},
  "gap_days_distribution":gap_counts,
  "gaps_over_10_days":long_gaps.assign(report_date=long_gaps.report_date.astype(str)).to_dict("records"),
  "max_gap_days":int(gaps.max()) if len(gaps) else None,
  "null_counts":nulls,"open_interest_min":int(d.open_interest_all.min()),
  "open_interest_max":int(d.open_interest_all.max()),
  "position_ranges":{c:{"min":int(d[c].min()),"max":int(d[c].max())} for c in numeric[1:]},
  "net_oi_ranges":{"leveraged_money":[float(d.lev_money_net_oi.min()),float(d.lev_money_net_oi.max())],
   "asset_manager":[float(d.asset_mgr_net_oi.min()),float(d.asset_mgr_net_oi.max())]},
  "raw_json_sha256":sha(raw_path),"raw_csv_sha256":sha(OUT/"cftc_tff_eminisp500_raw.csv"),
  "audited_csv_sha256":sha(OUT/"cftc_tff_eminisp500_audited.csv"),
  "metadata_sha256":sha(OUT/"dataset_metadata.json"),
  "limitations":["TFF live-era sample only; pre-2010 backcast excluded.",
   "Conservative report-date+7-calendar-day knowledge-date proxy; not actual historical release timestamps.",
   "CFTC TFF trader categories are imperfect classifications, not direct intent labels.",
   "No silent forward-fill or zero-fill; missing weekly reports are retained as gaps.",
   "Weekly report availability changes to semiweekly after 2026-12-14; excluded from this screen."]}
 (OUT/"validation_summary.json").write_text(json.dumps(result,indent=2))
 print(json.dumps(result,indent=2))
if __name__=="__main__": main()
