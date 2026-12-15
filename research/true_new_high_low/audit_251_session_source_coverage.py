from pathlib import Path
import duckdb,hashlib,json
import pandas as pd
I=Path("input"); O=Path("output"); O.mkdir(exist_ok=True)
p=str(I/"prices.parquet").replace("'","''")
iv=str(I/"membership_intervals.parquet").replace("'","''")
con=duckdb.connect()
con.execute(f"""
 CREATE TEMP TABLE source_choice AS
 SELECT ticker,source,source_rows FROM (
  SELECT ticker,source,count(*) source_rows,
         row_number() OVER(PARTITION BY ticker ORDER BY count(*) DESC,source ASC) rn
  FROM read_parquet('{p}') WHERE high>0 AND low>0 GROUP BY ticker,source
 ) WHERE rn=1
""")
con.execute(f"""
 CREATE TEMP TABLE selected_prices AS
 SELECT p.date,p.ticker,p.source,c.source_rows
 FROM read_parquet('{p}') p
 JOIN source_choice c USING(ticker,source)
 WHERE p.high>0 AND p.low>0
""")
con.execute("""
 CREATE TEMP TABLE spy_calendar AS
 SELECT date,row_number() OVER(ORDER BY date) session_id
 FROM (SELECT DISTINCT date FROM selected_prices WHERE ticker='SPY')
""")
con.execute("""
 CREATE TEMP TABLE latest AS
 SELECT max(date) latest_date,
        max(session_id) latest_session_id
 FROM spy_calendar
""")
# Evaluate current constituents at the latest SPY session.
con.execute(f"""
 CREATE TEMP TABLE active AS
 SELECT ticker,start,"end"
 FROM read_parquet('{iv}')
 WHERE start<=(SELECT latest_date FROM latest)
   AND ("end" IS NULL OR "end">(SELECT latest_date FROM latest))
""")
con.execute("""
 CREATE TEMP TABLE selected_with_session AS
 SELECT p.ticker,p.date,c.session_id,p.source_rows
 FROM selected_prices p JOIN spy_calendar c USING(date)
""")
report=con.execute("""
 WITH history AS (
  SELECT a.ticker,
         count(*) FILTER (WHERE s.session_id < l.latest_session_id) AS total_prior_observations,
         count(DISTINCT s.session_id) FILTER (
           WHERE s.session_id BETWEEN l.latest_session_id-251 AND l.latest_session_id-1
         ) AS observations_in_prior_251_spy_sessions,
         min(s.date) FILTER (
           WHERE s.session_id BETWEEN (
             SELECT min(session_id) FROM (
               SELECT session_id FROM selected_with_session x
               WHERE x.ticker=a.ticker AND x.session_id<l.latest_session_id
               ORDER BY session_id DESC LIMIT 251
             )
           ) AND l.latest_session_id-1
         ) AS oldest_date_in_last_251_observations,
         max(s.source_rows) AS source_total_rows
  FROM active a
  CROSS JOIN latest l
  LEFT JOIN selected_with_session s ON s.ticker=a.ticker
  GROUP BY a.ticker,l.latest_session_id
 )
 SELECT *,251-observations_in_prior_251_spy_sessions AS missing_sessions_in_lookback,
        total_prior_observations>=251 AS builder_row_eligible,
        observations_in_prior_251_spy_sessions=251 AS calendar_session_eligible
 FROM history
 ORDER BY missing_sessions_in_lookback DESC,ticker
""").df()
report.to_csv(O/"current_member_251_session_source_coverage.csv",index=False)
summary={
 "latest_date":str(con.execute("SELECT latest_date FROM latest").fetchone()[0]),
 "current_members":len(report),
 "builder_row_eligible":int(report.builder_row_eligible.sum()),
 "calendar_session_eligible":int(report.calendar_session_eligible.sum()),
 "false_eligible_due_to_missing_sessions":int((report.builder_row_eligible & ~report.calendar_session_eligible).sum()),
 "members_with_any_missing_sessions":int((report.missing_sessions_in_lookback>0).sum()),
 "worst_missing_session_count":int(report.missing_sessions_in_lookback.max())
}
(O/"summary.json").write_text(json.dumps(summary,indent=2))
manifest={}
for f in sorted(I.iterdir()):
 manifest[f.name]={"sha256":hashlib.sha256(f.read_bytes()).hexdigest(),"bytes":f.stat().st_size}
(O/"input_manifest.json").write_text(json.dumps(manifest,indent=2))
print(json.dumps(summary,indent=2))
print(report.head(30).to_string(index=False))
