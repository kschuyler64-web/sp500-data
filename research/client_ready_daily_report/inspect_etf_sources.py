from pathlib import Path
import duckdb,pandas as pd,json,hashlib
I=Path("input");O=Path("output");O.mkdir(exist_ok=True)
p=str(I/"prices.parquet").replace("'","''")
con=duckdb.connect()
d=con.execute(f"""
 SELECT ticker,source,count(*) n,min(date) first_date,max(date) last_date,
        count(*) FILTER(WHERE high>0 AND low>0) valid_ohlc,
        count(*) FILTER(WHERE date>=DATE '2026-12-01' AND high>0 AND low>0) recent_valid
 FROM read_parquet('{p}')
 WHERE ticker IN ('SPY','XLU','QQQ','IEF','XLP')
 GROUP BY ticker,source ORDER BY ticker,n DESC,source
""").df()
d.to_csv(O/"etf_source_summary.csv",index=False)
for f in I.iterdir():
 print(f.name,hashlib.sha256(f.read_bytes()).hexdigest())
print(d.to_string(index=False))
