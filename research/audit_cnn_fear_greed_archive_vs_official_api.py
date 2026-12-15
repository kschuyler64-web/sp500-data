#!/usr/bin/env python3
"""Compare the pinned CNN Fear & Greed archive with CNN's own graphdata endpoint."""
import argparse, hashlib, json, os
from datetime import UTC, datetime
import pandas as pd
import requests

START="2021-02-01"
URL=f"https://production.dataviz.cnn.io/index/fearandgreed/graphdata/{START}"
HEADERS={
 "User-Agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
 "Accept":"application/json, text/plain, */*",
 "Origin":"https://www.cnn.com",
 "Referer":"https://www.cnn.com/"
}

def main():
 ap=argparse.ArgumentParser()
 ap.add_argument("--archive",required=True)
 ap.add_argument("--out",default="cnn_official_api_audit")
 a=ap.parse_args();os.makedirs(a.out,exist_ok=True)
 resp=requests.get(URL,headers=HEADERS,timeout=60)
 resp.raise_for_status()
 payload=resp.json()
 with open(os.path.join(a.out,"cnn_official_api_response.json"),"w") as f:json.dump(payload,f,separators=(",",":"))
 hist=(payload.get("fear_and_greed_historical") or {}).get("data") or []
 if not hist:raise ValueError("CNN endpoint returned no historical headline data")
 api=pd.DataFrame([{"timestamp_utc":datetime.fromtimestamp(x["x"]/1000,tz=UTC),
   "date":datetime.fromtimestamp(x["x"]/1000,tz=UTC).date().isoformat(),
   "api_score":float(x["y"]),"api_rating":str(x.get("rating",""))} for x in hist])
 api["date"]=pd.to_datetime(api.date)
 raw_points=len(api)
 duplicate_groups=api[api.duplicated("date",keep=False)].sort_values(["date","timestamp_utc"])
 duplicate_groups.to_csv(os.path.join(a.out,"cnn_api_duplicate_intraday_points.csv"),index=False)
 duplicate_date_count=int(duplicate_groups.date.nunique())
 api=api.sort_values(["date","timestamp_utc"]).groupby("date",as_index=False).tail(1).sort_values("date")
 if api.date.duplicated().any():raise ValueError("CNN daily deduplication failed")
 archive=pd.read_csv(a.archive)
 date_col=next(c for c in archive.columns if c.strip().lower()=="date")
 score_col=next(c for c in archive.columns if c.strip().lower().replace("_"," ")=="fear greed")
 rating_col=next((c for c in archive.columns if c.strip().lower()=="rating"),None)
 archive["date"]=pd.to_datetime(archive[date_col],errors="coerce")
 archive["archive_score"]=pd.to_numeric(archive[score_col],errors="coerce")
 archive["archive_rating"]=archive[rating_col].astype(str) if rating_col else ""
 archive=archive.dropna(subset=["date","archive_score"])
 archive=archive[archive.date>=pd.Timestamp(START)]
 if archive.date.duplicated().any():raise ValueError("Duplicate dates in pinned archive")
 comp=archive[["date","archive_score","archive_rating"]].merge(api,on="date",how="outer",indicator=True).sort_values("date")
 comp["score_diff"]=comp.archive_score-comp.api_score
 comp["abs_score_diff"]=comp.score_diff.abs()
 comp["rating_match"]=comp.archive_rating.fillna("").str.lower().eq(comp.api_rating.fillna("").str.lower())
 comp.to_csv(os.path.join(a.out,"daily_cnn_archive_vs_api.csv"),index=False)
 both=comp[comp._merge=="both"];dif=both.score_diff.dropna()
 latest_api=api.sort_values("date").iloc[-1];latest_arch=archive.sort_values("date").iloc[-1]
 summary={
  "source":{"url":URL,"archive_sha256":hashlib.sha256(open(a.archive,"rb").read()).hexdigest(),
    "official_api_response_sha256":hashlib.sha256(open(os.path.join(a.out,"cnn_official_api_response.json"),"rb").read()).hexdigest()},
  "coverage":{"api_raw_points":raw_points,"api_daily_rows_after_latest-per-date":len(api),"api_duplicate_date_groups":duplicate_date_count,"archive_rows_from_2021":len(archive),"matched_dates":len(both),
    "api_only_dates":[str(x.date()) for x in comp.loc[comp._merge=="right_only","date"]],
    "archive_only_dates":[str(x.date()) for x in comp.loc[comp._merge=="left_only","date"]],
    "api_start":str(api.date.min().date()),"api_end":str(api.date.max().date()),
    "archive_start":str(archive.date.min().date()),"archive_end":str(archive.date.max().date())},
  "score_match":{"exact_matches_1e_8":int((dif.abs()<=1e-8).sum()),
    "matches_1e_4":int((dif.abs()<=1e-4).sum()),"max_abs_difference":float(dif.abs().max()),
    "mean_abs_difference":float(dif.abs().mean()),"p95_abs_difference":float(dif.abs().quantile(.95)),
    "threshold_class_mismatches_at_25":int(((both.archive_score<=25)!=(both.api_score<=25)).sum()),
    "rating_matches":int(both.rating_match.sum()),"rating_mismatches":int((~both.rating_match).sum())},
  "latest":{"api_date":str(latest_api.date.date()),"api_score":float(latest_api.api_score),"api_rating":latest_api.api_rating,
    "archive_date":str(latest_arch.date.date()),"archive_score":float(latest_arch.archive_score),
    "archive_rating":latest_arch.archive_rating}}
 with open(os.path.join(a.out,"audit_summary.json"),"w") as f:json.dump(summary,f,indent=2)
 print(json.dumps(summary,indent=2))
if __name__=="__main__":main()
