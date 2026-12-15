from pathlib import Path
import hashlib, json
import duckdb
import pandas as pd

INPUT=Path("input"); OUT=Path("output"); OUT.mkdir(exist_ok=True)
members=str(INPUT/"members.parquet").replace("'","''")
intervals=str(INPUT/"membership_intervals.parquet").replace("'","''")
con=duckdb.connect()
# Confirm the frozen source state before applying the correction.
old=con.execute(f"""
 SELECT ticker,start,"end" FROM read_parquet('{intervals}')
 WHERE ticker='BHF' ORDER BY start
""").df()
assert len(old)==1, old
assert str(old.iloc[0]["end"])[:10]=="2019-04-02", old
old_day=con.execute(f"""
 SELECT count(*) FROM read_parquet('{members}')
 WHERE date=DATE '2019-04-02' AND ticker='BHF'
""").fetchone()[0]
assert old_day==0, old_day

# The S&P DJI release says DOW was added before the Apr 2 open and BHF
# removed before the Apr 3 open. Preserve the original and add only BHF/Apr 2.
con.execute(f"""
 CREATE TEMP TABLE cal AS
 SELECT date, row_number() OVER (ORDER BY date) AS day_id
 FROM (SELECT DISTINCT date FROM read_parquet('{members}'))
""")
con.execute(f"""
 CREATE TEMP TABLE corrected_members AS
 SELECT DISTINCT date,ticker FROM (
   SELECT date,ticker FROM read_parquet('{members}')
   UNION ALL
   SELECT DATE '2019-04-02' AS date, 'BHF' AS ticker
 )
""")
# Assert that exactly one row was added and no source row was removed.
delta=con.execute(f"""
 (SELECT date,ticker FROM corrected_members
  EXCEPT SELECT date,ticker FROM read_parquet('{members}'))
 UNION ALL
 (SELECT date,ticker FROM read_parquet('{members}')
  EXCEPT SELECT date,ticker FROM corrected_members)
""").df()
assert len(delta)==1 and str(delta.iloc[0].ticker)=="BHF" and str(delta.iloc[0].date)[:10]=="2019-04-02", delta
delta.to_csv(OUT/"membership_correction_delta.csv",index=False)

# Rebuild contiguous membership intervals using the dataset's actual trading
# calendar; interval end is the next market session after the last member day.
con.execute("""
 CREATE TEMP TABLE corrected_intervals AS
 WITH numbered AS (
   SELECT m.date,m.ticker,c.day_id,
          c.day_id - row_number() OVER (PARTITION BY m.ticker ORDER BY c.day_id) AS grp
   FROM corrected_members m JOIN cal c USING(date)
 ), spans AS (
   SELECT ticker,grp,min(date) AS start,max(day_id) AS last_day_id
   FROM numbered GROUP BY ticker,grp
 )
 SELECT s.ticker,s.start,c2.date AS end
 FROM spans s
 LEFT JOIN cal c2 ON c2.day_id=s.last_day_id+1
 ORDER BY s.ticker,s.start
""")
con.execute(f"COPY corrected_members TO '{OUT/'members_corrected_v1.parquet'}' (FORMAT PARQUET, COMPRESSION ZSTD)")
con.execute(f"COPY corrected_intervals TO '{OUT/'membership_intervals_corrected_v1.parquet'}' (FORMAT PARQUET, COMPRESSION ZSTD)")
new=con.execute("""
 SELECT ticker,start,"end" FROM corrected_intervals
 WHERE ticker='BHF' ORDER BY start
""").df()
assert len(new)==1 and str(new.iloc[0]["end"])[:10]=="2019-04-03", new
counts=con.execute("""
 SELECT count(*) AS total_rows,
        count(DISTINCT date) AS dates,
        count(DISTINCT ticker) AS tickers
 FROM corrected_members
""").df().to_dict(orient="records")[0]
date_counts=con.execute("""
 SELECT date,count(*) AS members FROM corrected_members
 WHERE date BETWEEN DATE '2019-04-01' AND DATE '2019-04-04'
 GROUP BY date ORDER BY date
""").df()
date_counts.to_csv(OUT/"corrected_april_2019_member_counts.csv",index=False)
new.to_csv(OUT/"corrected_bhf_interval.csv",index=False)

manifest={
 "correction_id":"MEMBERSHIP_FIX_2019_04_02_BHF_V1",
 "source_release":"Johnbrick123/sp500-data release tag data",
 "source_snapshot":"December 15, 2026 published release",
 "source_files":{},
 "correction":{"date":"2019-04-02","ticker":"BHF","action":"add one membership snapshot row",
               "reason":"S&P DJI effective-date announcement: DOW added Apr 2; BHF removed Apr 3",
               "source_url":"https://press.spglobal.com/2019-03-26-Dow-Set-to-Join-S-P-500-and-S-P-100-Brighthouse-Financial-and-Trex-Company-to-Join-S-P-MidCap-400-Pitney-Bowes-and-Xenia-Hotels-Resorts-to-Join-S-P-SmallCap-600"},
 "old_bhf_interval":old.to_dict(orient="records"),
 "new_bhf_interval":new.to_dict(orient="records"),
 "daily_member_counts":date_counts.to_dict(orient="records"),
 "corrected_membership_summary":counts,
 "scope":"Exactly one row added; no original membership row removed; all other membership rows unchanged.",
 "outputs":{}
}
for p in sorted(INPUT.iterdir()):
 manifest["source_files"][p.name]={"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"bytes":p.stat().st_size}
for p in sorted(OUT.iterdir()):
 if p.is_file() and p.name!="manifest.json":
  manifest["outputs"][p.name]={"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"bytes":p.stat().st_size}
(OUT/"manifest.json").write_text(json.dumps(manifest,indent=2,default=str))
print(json.dumps(manifest,indent=2,default=str))
