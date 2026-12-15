from pathlib import Path
import duckdb,pandas as pd
I=Path("input");O=Path("output");O.mkdir(exist_ok=True)
p=str(I/"prices.parquet").replace("'","''")
iv=str(I/"membership_intervals.parquet").replace("'","''")
con=duckdb.connect()
targets=["AEE","FE","HWM","MCO","VYLR","HONA","FDXF","SW"]
sql=",".join("'"+x+"'" for x in targets)
d=con.execute(f"""
 SELECT ticker,source,count(*) n,min(date) first_date,max(date) last_date,
        count(*) FILTER(WHERE date>=DATE '2025-12-14') AS rows_since_2025_12_14,
        count(*) FILTER(WHERE date>=DATE '2026-06-01') AS rows_since_2026_06_01
 FROM read_parquet('{p}') WHERE ticker IN ({sql})
 GROUP BY ticker,source ORDER BY ticker,source
""").df()
d.to_csv(O/"targeted_source_date_summary.csv",index=False)
ivd=con.execute(f"""
 SELECT ticker,start,"end" FROM read_parquet('{iv}')
 WHERE ticker IN ({sql}) ORDER BY ticker,start
""").df()
ivd.to_csv(O/"targeted_membership_intervals.csv",index=False)
latest=con.execute(f"""
 SELECT date,ticker,source,close,adj_close
 FROM read_parquet('{p}') WHERE ticker IN ({sql})
 AND date>=DATE '2026-06-01'
 ORDER BY ticker,date,source
""").df()
latest.to_csv(O/"targeted_recent_price_rows.csv",index=False)
print(d.to_string(index=False))
print(ivd.to_string(index=False))
print(latest.groupby('ticker').tail(5).to_string(index=False))
