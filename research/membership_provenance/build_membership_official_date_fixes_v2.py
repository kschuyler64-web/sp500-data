from pathlib import Path
import hashlib,json
import duckdb,pandas as pd

I=Path("input"); O=Path("output"); O.mkdir(exist_ok=True)
members=str(I/"members.parquet").replace("'","''")
intervals=str(I/"membership_intervals.parquet").replace("'","''")
con=duckdb.connect()
old=con.execute(f"""
 SELECT ticker,start,"end" FROM read_parquet('{intervals}')
 WHERE ticker IN ('BHF','FLR') ORDER BY ticker,start
""").df()
old_map={r.ticker:str(r["end"])[:10] for _,r in old.iterrows()}
assert old_map.get("BHF")=="2019-04-02",old
assert old_map.get("FLR")=="2019-06-03",old
for d in ["2019-04-03","2019-06-04"]:
 n=con.execute(f"SELECT count(*) FROM (SELECT DISTINCT date FROM read_parquet('{members}') WHERE date=DATE '{d}')").fetchone()[0]
 assert n==0,(d,n)
for d,t in [("2019-04-02","BHF"),("2019-06-03","FLR")]:
 n=con.execute(f"SELECT count(*) FROM read_parquet('{members}') WHERE date=DATE '{d}' AND ticker='{t}'").fetchone()[0]
 assert n==0,(d,t,n)
 n=con.execute(f"SELECT count(*) FROM read_parquet('{members}') WHERE date=DATE '{d}'").fetchone()[0]
 assert n>0,(d,n)

# members.parquet is a sparse event-snapshot table. Add each member on the
# addition date, then insert the next-day snapshot with the later deletion.
con.execute(f"""
 CREATE TEMP TABLE corrected_members AS
 SELECT date,ticker FROM read_parquet('{members}')
 UNION ALL
 SELECT DATE '2019-04-02','BHF'
 UNION ALL
 SELECT DATE '2019-04-03',ticker FROM read_parquet('{members}')
 WHERE date=DATE '2019-04-02' AND ticker<>'BHF'
 UNION ALL
 SELECT DATE '2019-06-03','FLR'
 UNION ALL
 SELECT DATE '2019-06-04',ticker FROM read_parquet('{members}')
 WHERE date=DATE '2019-06-03' AND ticker<>'FLR'
""")
for d,t in [("2019-04-02","BHF"),("2019-06-03","FLR")]:
 assert con.execute(f"SELECT count(*) FROM corrected_members WHERE date=DATE '{d}' AND ticker='{t}'").fetchone()[0]==1
for d in ["2019-04-03","2019-06-04"]:
 assert con.execute(f"SELECT count(*) FROM corrected_members WHERE date=DATE '{d}'").fetchone()[0]>0

con.execute("""
 CREATE TEMP TABLE snapshot_calendar AS
 SELECT date,row_number() OVER(ORDER BY date) snap_id
 FROM (SELECT DISTINCT date FROM corrected_members)
""")
con.execute("""
 CREATE TEMP TABLE corrected_intervals AS
 WITH numbered AS (
  SELECT m.ticker,m.date,c.snap_id,
   c.snap_id-row_number() OVER(PARTITION BY m.ticker ORDER BY c.snap_id) grp
  FROM corrected_members m JOIN snapshot_calendar c USING(date)
 ), spans AS (
  SELECT ticker,grp,min(date) start,max(snap_id) last_snap_id
  FROM numbered GROUP BY ticker,grp
 )
 SELECT s.ticker,s.start,n.date AS end FROM spans s
 LEFT JOIN snapshot_calendar n ON n.snap_id=s.last_snap_id+1
 ORDER BY s.ticker,s.start
""")
new=con.execute("""
 SELECT ticker,start,"end" FROM corrected_intervals
 WHERE ticker IN ('BHF','FLR') ORDER BY ticker,start
""").df()
new_map={r.ticker:str(r["end"])[:10] for _,r in new.iterrows()}
assert new_map.get("BHF")=="2019-04-03",new
assert new_map.get("FLR")=="2019-06-04",new

diff=con.execute(f"""
 (SELECT ticker,start,"end" FROM corrected_intervals
  EXCEPT SELECT ticker,start,"end" FROM read_parquet('{intervals}'))
 UNION ALL
 (SELECT ticker,start,"end" FROM read_parquet('{intervals}')
  EXCEPT SELECT ticker,start,"end" FROM corrected_intervals)
""").df()
assert len(diff)==4 and set(diff.ticker)=={"BHF","FLR"},diff
diff.to_csv(O/"membership_interval_delta.csv",index=False)
new.to_csv(O/"corrected_intervals_BHF_FLR.csv",index=False)
con.execute(f"COPY corrected_members TO '{O/'members_corrected_v2.parquet'}' (FORMAT PARQUET,COMPRESSION ZSTD)")
con.execute(f"COPY corrected_intervals TO '{O/'membership_intervals_corrected_v2.parquet'}' (FORMAT PARQUET,COMPRESSION ZSTD)")
con.execute("""
 SELECT date,count(*) members FROM corrected_members
 WHERE date IN (DATE '2019-04-02',DATE '2019-04-03',DATE '2019-06-03',DATE '2019-06-04')
 GROUP BY date ORDER BY date
""").df().to_csv(O/"corrected_snapshot_member_counts.csv",index=False)
pd.DataFrame([
 {"effective_member_date":"2019-04-02","ticker":"BHF","source_url":"https://press.spglobal.com/2019-03-26-Dow-Set-to-Join-S-P-500-and-S-P-100-Brighthouse-Financial-and-Trex-Company-to-Join-S-P-MidCap-400-Pitney-Bowes-and-Xenia-Hotels-Resorts-to-Join-S-P-SmallCap-600"},
 {"effective_member_date":"2019-06-03","ticker":"FLR","source_url":"https://press.spglobal.com/2019-05-28-Corteva-Set-to-Join-S-P-500-Fluor-to-Join-S-P-MidCap-400-and-Realogy-and-Bloomin'-Brands-to-Join-S-P-SmallCap-600"}
]).to_csv(O/"official_effective_date_overrides_v2.csv",index=False)

manifest={
 "correction_id":"MEMBERSHIP_OFFICIAL_DATE_FIXES_V2_2019",
 "source_release":"Johnbrick123/sp500-data release tag data",
 "source_files":{},
 "source_members_is_sparse_event_snapshots":True,
 "interval_semantics":"[start,end), end equals next snapshot date, replicating bridge_membership.py build_intervals()",
 "corrections":[
  {"ticker":"BHF","added_to_snapshot":"2019-04-02","removal_effective_date":"2019-04-03","official_source":"https://press.spglobal.com/2019-03-26-Dow-Set-to-Join-S-P-500-and-S-P-100-Brighthouse-Financial-and-Trex-Company-to-Join-S-P-MidCap-400-Pitney-Bowes-and-Xenia-Hotels-Resorts-to-Join-S-P-SmallCap-600"},
  {"ticker":"FLR","added_to_snapshot":"2019-06-03","removal_effective_date":"2019-06-04","official_source":"https://press.spglobal.com/2019-05-28-Corteva-Set-to-Join-S-P-500-Fluor-to-Join-S-P-MidCap-400-and-Realogy-and-Bloomin'-Brands-to-Join-S-P-SmallCap-600"}
 ],
 "old_intervals":old.to_dict(orient="records"),
 "new_intervals":new.to_dict(orient="records"),
 "only_changed_tickers":sorted(set(diff.ticker)),
 "interval_difference_rows":diff.to_dict(orient="records"),
 "outputs":{}
}
for p in sorted(I.iterdir()):
 manifest["source_files"][p.name]={"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"bytes":p.stat().st_size}
for p in sorted(O.iterdir()):
 if p.is_file() and p.name!="manifest.json":
  manifest["outputs"][p.name]={"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"bytes":p.stat().st_size}
(O/"manifest.json").write_text(json.dumps(manifest,indent=2,default=str))
print(json.dumps(manifest,indent=2,default=str))
