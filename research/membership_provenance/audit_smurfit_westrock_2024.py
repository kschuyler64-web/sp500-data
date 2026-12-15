from pathlib import Path
import duckdb,hashlib,json
import pandas as pd
I=Path("input"); O=Path("output"); O.mkdir(exist_ok=True)
m=str(I/"members.parquet").replace("'","''")
iv=str(I/"membership_intervals.parquet").replace("'","''")
p=str(I/"prices.parquet").replace("'","''")
con=duckdb.connect()
for name,sql in {
 "sw_wrk_intervals.csv":f"SELECT ticker,start,\"end\" FROM read_parquet('{iv}') WHERE ticker IN ('SW','WRK') ORDER BY ticker,start",
 "sw_wrk_snapshots.csv":f"SELECT date,ticker FROM read_parquet('{m}') WHERE date BETWEEN DATE '2024-07-05' AND DATE '2024-07-09' AND ticker IN ('SW','WRK') ORDER BY date,ticker",
 "sw_wrk_prices.csv":f"SELECT date,ticker,open,high,low,close,adj_close,stock_splits,source FROM read_parquet('{p}') WHERE date BETWEEN DATE '2024-07-03' AND DATE '2024-07-10' AND ticker IN ('SW','WRK') ORDER BY ticker,date,source"
}.items():
 d=con.execute(sql).df(); d.to_csv(O/name,index=False); print(name,len(d)); print(d.to_string(index=False))
manifest={}
for f in sorted(I.iterdir()):
 manifest[f.name]={"sha256":hashlib.sha256(f.read_bytes()).hexdigest(),"bytes":f.stat().st_size}
(O/"input_manifest.json").write_text(json.dumps(manifest,indent=2))
