from pathlib import Path
import hashlib, json
import duckdb
import pandas as pd

INPUT=Path("input"); OUT=Path("output"); OUT.mkdir(exist_ok=True)
members=str(INPUT/"members.parquet").replace("'","''")
intervals=str(INPUT/"membership_intervals.parquet").replace("'","''")
con=duckdb.connect()
old=con.execute(f"""
 SELECT ticker,start,"end" FROM read_parquet('{intervals}')
 WHERE ticker='BHF' ORDER BY start
""").df()
assert len(old)==1 and str(old.iloc[0]["end"])[:10]=="2019-04-02", old
assert con.execute(f"""
 SELECT count(*) FROM read_parquet('{members}')
 WHERE date=DATE '2019-04-02' AND ticker='BHF'
""").fetchone()[0]==0
assert con.execute(f"""
 SELECT count(*) FROM (SELECT DISTINCT date FROM read_parquet('{members}')
 WHERE date=DATE '2019-04-03')
""").fetchone()[0]==0, "Unexpected existing April 3 snapshot"

# members.parquet is a SPARSE EVENT-SNAPSHOT table, not daily membership.
# Reproduce build_intervals(): interval end is the next snapshot date.
apr2_count=con.execute(f"""
 SELECT count(*) FROM read_parquet('{members}') WHERE date=DATE '2019-04-02'
""").fetchone()[0]
assert apr2_count>0
con.execute(f"""
 CREATE TEMP TABLE corrected_members AS
 SELECT date,ticker FROM read_parquet('{members}')
 UNION ALL
 SELECT DATE '2019-04-02','BHF'
 UNION ALL
 SELECT DATE '2019-04-03',ticker
 FROM read_parquet('{members}')
 WHERE date=DATE '2019-04-02' AND ticker<>'BHF'
""")
assert con.execute("""
 SELECT count(*) FROM corrected_members
 WHERE date=DATE '2019-04-02' AND ticker='BHF'
""").fetchone()[0]==1
assert con.execute("""
 SELECT count(*) FROM corrected_members WHERE date=DATE '2019-04-03'
""").fetchone()[0]==apr2_count

con.execute("""
 CREATE TEMP TABLE snapshot_calendar AS
 SELECT date,row_number() OVER (ORDER BY date) AS snap_id
 FROM (SELECT DISTINCT date FROM corrected_members)
""")
con.execute("""
 CREATE TEMP TABLE corrected_intervals AS
 WITH numbered AS (
   SELECT m.ticker,m.date,c.snap_id,
          c.snap_id-row_number() OVER (PARTITION BY m.ticker ORDER BY c.snap_id) AS grp
   FROM corrected_members m JOIN snapshot_calendar c USING(date)
 ), spans AS (
   SELECT ticker,grp,min(date) AS start,max(snap_id) AS last_snap_id
   FROM numbered GROUP BY ticker,grp
 )
 SELECT s.ticker,s.start,n.date AS end
 FROM spans s
 LEFT JOIN snapshot_calendar n ON n.snap_id=s.last_snap_id+1
 ORDER BY s.ticker,s.start
""")
new=con.execute("""
 SELECT ticker,start,"end" FROM corrected_intervals
 WHERE ticker='BHF' ORDER BY start
""").df()
assert len(new)==1 and str(new.iloc[0]["end"])[:10]=="2019-04-03", new

diff=con.execute(f"""
 (SELECT ticker,start,"end" FROM corrected_intervals
  EXCEPT SELECT ticker,start,"end" FROM read_parquet('{intervals}'))
 UNION ALL
 (SELECT ticker,start,"end" FROM read_parquet('{intervals}')
  EXCEPT SELECT ticker,start,"end" FROM corrected_intervals)
""").df()
assert len(diff)==2 and set(diff.ticker)=={"BHF"}, diff
diff.to_csv(OUT/"membership_interval_delta.csv",index=False)
new.to_csv(OUT/"corrected_bhf_interval.csv",index=False)

con.execute(f"COPY corrected_members TO '{OUT/'members_corrected_v1.parquet'}' (FORMAT PARQUET, COMPRESSION ZSTD)")
con.execute(f"COPY corrected_intervals TO '{OUT/'membership_intervals_corrected_v1.parquet'}' (FORMAT PARQUET, COMPRESSION ZSTD)")
con.execute("""
 SELECT date,count(*) AS members FROM corrected_members
 WHERE date BETWEEN DATE '2019-04-02' AND DATE '2019-04-03'
 GROUP BY date ORDER BY date
""").df().to_csv(OUT/"corrected_snapshot_member_counts.csv",index=False)
pd.DataFrame([
 {"date":"2019-04-02","ticker":"BHF","action":"add BHF to the April 2 event snapshot"},
 {"date":"2019-04-03","ticker":"BHF","action":"insert next event snapshot without BHF"}
]).to_csv(OUT/"correction_patch.csv",index=False)

manifest={
 "correction_id":"MEMBERSHIP_FIX_2019_04_02_BHF_V1",
 "source_release":"Johnbrick123/sp500-data release tag data",
 "source_snapshot":"December 15, 2026 published release",
 "source_files":{},
 "correction":{
   "add_member":"BHF on 2019-04-02",
   "insert_snapshot":"2019-04-03, copied from April 2 composition without BHF",
   "reason":"S&P DJI announced DOW addition before Apr 2 open and BHF deletion before Apr 3 open",
   "source_url":"https://press.spglobal.com/2019-03-26-Dow-Set-to-Join-S-P-500-and-S-P-100-Brighthouse-Financial-and-Trex-Company-to-Join-S-P-MidCap-400-Pitney-Bowes-and-Xenia-Hotels-Resorts-to-Join-S-P-SmallCap-600"
 },
 "source_members_is_sparse_event_snapshots":True,
 "interval_semantics":"[start,end), where end is the next snapshot date; replicated from bridge_membership.py build_intervals()",
 "old_bhf_interval":old.to_dict(orient="records"),
 "new_bhf_interval":new.to_dict(orient="records"),
 "interval_difference_rows":diff.to_dict(orient="records"),
 "original_intervals_changed":False,
 "only_membership_interval_changed":"BHF",
 "outputs":{}
}
for p in sorted(INPUT.iterdir()):
 manifest["source_files"][p.name]={"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"bytes":p.stat().st_size}
for p in sorted(OUT.iterdir()):
 if p.is_file() and p.name!="manifest.json":
  manifest["outputs"][p.name]={"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"bytes":p.stat().st_size}
(OUT/"manifest.json").write_text(json.dumps(manifest,indent=2,default=str))
print(json.dumps(manifest,indent=2,default=str))
