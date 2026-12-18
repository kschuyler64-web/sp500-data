#!/usr/bin/env python3
"""Build and audit CBOE equity put/call history from pinned official source snapshots."""
import hashlib,json
from pathlib import Path
import pandas as pd
import exchange_calendars as xcals

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 import argparse
 ap=argparse.ArgumentParser();ap.add_argument("--legacy",required=True);ap.add_argument("--daily-jsonl",required=True);ap.add_argument("--out",required=True)
 a=ap.parse_args();out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
 legacy_path=Path(a.legacy); raw_path=Path(a.daily_jsonl)
 if sha(legacy_path)!="2e73b05586b558d6763c8ab110edf9ee8bc1989384bd2b568da93dc80aa29349": raise ValueError("Legacy CBOE equity CSV hash mismatch")
 if sha(raw_path)!="c3ea9f51efcabd0da0ac04d00569d47f1130f054883dfc56755e781b8f880219": raise ValueError("CBOE daily raw JSONL hash mismatch")
 legacy=pd.read_csv(legacy_path,skiprows=2)
 if not {"DATE","P/C Ratio"}.issubset(legacy.columns): raise ValueError(f"Unexpected legacy equity CSV columns {list(legacy.columns)}")
 l=pd.DataFrame({"date":pd.to_datetime(legacy.DATE,errors="coerce").dt.normalize(),"equity_pc":pd.to_numeric(legacy["P/C Ratio"],errors="coerce")})
 l=l[l.date.notna()].sort_values("date")
 if len(l)!=3253 or str(l.date.min().date())!="2006-11-01" or str(l.date.max().date())!="2019-10-04": raise ValueError("Legacy equity CSV coverage changed")
 if l.date.duplicated().any() or l.equity_pc.isna().any() or (l.equity_pc<=0).any(): raise ValueError("Legacy equity data integrity failure")
 api=[]
 with raw_path.open(encoding="utf-8") as f:
  for line in f:
   item=json.loads(line); payload=item["payload"]
   ratios={x.get("name"):x.get("value") for x in payload.get("ratios",[])}
   value=ratios.get("EQUITY PUT/CALL RATIO")
   if value is None: raise ValueError(f"Daily CBOE payload missing equity ratio on {item.get('date')}")
   api.append({"date":pd.Timestamp(item["date"]).normalize(),"equity_pc":float(value)})
 c=pd.DataFrame(api).sort_values("date")
 if len(c)!=1808 or str(c.date.min().date())!="2019-10-07" or str(c.date.max().date())!="2026-12-15": raise ValueError("Daily CBOE API equity coverage changed")
 if c.date.duplicated().any() or c.equity_pc.isna().any() or (c.equity_pc<=0).any(): raise ValueError("Daily API equity ratio integrity failure")
 combined=pd.concat([l[l.date<pd.Timestamp("2019-10-07")],c],ignore_index=True).sort_values("date").reset_index(drop=True)
 if combined.date.duplicated().any(): raise ValueError("Duplicate dates across legacy and current CBOE sources")
 if len(combined)!=5061 or str(combined.date.min().date())!="2006-11-01" or str(combined.date.max().date())!="2026-12-15": raise ValueError("Combined CBOE equity history coverage changed")
 cal=xcals.get_calendar("XNYS",start="2006-11-01",end="2026-12-31")
 expected=pd.DatetimeIndex(cal.sessions_in_range(pd.Timestamp("2006-11-01"),pd.Timestamp("2026-12-15"))).tz_localize(None).normalize()
 missing=expected.difference(pd.DatetimeIndex(combined.date));extra=pd.DatetimeIndex(combined.date).difference(expected)
 if len(missing) or len(extra): raise ValueError(f"XNYS coverage mismatch: missing={list(missing)}, extra={list(extra)}")
 p=out/"cboe_equity_put_call_daily.csv";combined.to_csv(p,index=False)
 main=combined[combined.date>=pd.Timestamp("2012-06-11")]
 result={"status":"PASS","legacy_source":{"rows":len(l),"first_date":str(l.date.min().date()),"last_date":str(l.date.max().date()),"sha256":sha(legacy_path)},
  "daily_api_source":{"rows":len(c),"first_date":str(c.date.min().date()),"last_date":str(c.date.max().date()),"sha256":sha(raw_path)},
  "combined":{"rows":len(combined),"first_date":str(combined.date.min().date()),"last_date":str(combined.date.max().date()),
   "missing_xnys_dates":[],"extra_dates":[],"min_ratio":float(combined.equity_pc.min()),"max_ratio":float(combined.equity_pc.max()),"sha256":sha(p)},
  "model_sample":{"start_date":str(main.date.min().date()),"end_date":str(main.date.max().date()),"rows":len(main),
   "methodology_break":"CBOE legacy equity file notes that from 2012-06-11 Equity Volume includes only equity option products and excludes exchange-traded products; model sample excludes pre-break data."},
  "availability":"Daily ratio becomes available at next XNYS session open after trade date.",
  "limitations":["Legacy CSV ends 2019-10-04 and daily JSON starts 2019-10-07; no overlapping business date for source reconciliation.",
   "CBOE states its convenience volume/put-call data are not guaranteed accurate.",
   "CBOE current daily JSON archive is reused from the separately audited index put/call source; only the EQUITY PUT/CALL RATIO field is extracted."]}
 (out/"validation_summary.json").write_text(json.dumps(result,indent=2))
 print(json.dumps(result,indent=2))
if __name__=="__main__":main()
