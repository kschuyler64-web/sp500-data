from pathlib import Path
import duckdb,hashlib,json
import pandas as pd
I=Path("input"); O=Path("output"); O.mkdir(exist_ok=True)
p=str(I/"prices.parquet").replace("'","''")
con=duckdb.connect()
summary=con.execute(f"""
 SELECT ticker,source,count(*) n,min(date) first_date,max(date) last_date
 FROM read_parquet('{p}') WHERE ticker IN ('SW','WRK')
 GROUP BY ticker,source ORDER BY ticker,source
""").df()
summary.to_csv(O/"sw_wrk_source_history_summary.csv",index=False)
rows=con.execute(f"""
 SELECT date,ticker,open,high,low,close,adj_close,dividends,stock_splits,source
 FROM read_parquet('{p}') WHERE ticker IN ('SW','WRK')
 AND date BETWEEN DATE '2023-01-01' AND DATE '2024-07-10'
 ORDER BY ticker,date,source
""").df()
rows.to_csv(O/"sw_wrk_price_history_2023_2024.csv",index=False)
post=con.execute(f"""
 SELECT date,ticker,open,high,low,close,adj_close,source
 FROM read_parquet('{p}') WHERE ticker IN ('SW','WRK')
 AND date BETWEEN DATE '2024-07-03' AND DATE '2024-07-10'
 ORDER BY ticker,date,source
""").df()
post.to_csv(O/"sw_wrk_merger_window_prices.csv",index=False)
# Measure the builder's 251-prior-row lookback for SW on its first membership
# date, and compare it with the actual SPY trading-session calendar.
lookback=con.execute(f"""
 WITH sw AS (
  SELECT date,ROW_NUMBER() OVER(ORDER BY date DESC) rn
  FROM read_parquet('{p}') WHERE ticker='SW' AND source='yahoo'
    AND date<DATE '2024-07-08'
 ), lb AS (
  SELECT min(date) first_date,max(date) last_date,count(*) observations
  FROM sw WHERE rn<=251
 ), cal AS (
  SELECT count(*) spy_sessions
  FROM (SELECT DISTINCT date FROM read_parquet('{p}') WHERE ticker='SPY')
  WHERE date>(SELECT first_date FROM lb) AND date<DATE '2024-07-08'
 )
 SELECT lb.*,cal.spy_sessions,
        date_diff('day',lb.first_date,DATE '2024-07-08') calendar_days
 FROM lb CROSS JOIN cal
""").df()
lookback.to_csv(O/"sw_251_observation_lookback_at_membership_start.csv",index=False)
print("SW 251-observation lookback:",lookback.to_dict(orient="records"))
manifest={}
for f in sorted(I.iterdir()):
 manifest[f.name]={"sha256":hashlib.sha256(f.read_bytes()).hexdigest(),"bytes":f.stat().st_size}
(O/"input_manifest.json").write_text(json.dumps(manifest,indent=2))
print(summary.to_string(index=False))
print(post.to_string(index=False))
