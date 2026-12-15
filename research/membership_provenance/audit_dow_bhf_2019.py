from pathlib import Path
import hashlib,json
import duckdb,pandas as pd
I=Path("input"); O=Path("output"); O.mkdir(exist_ok=True)
m=str(I/"members.parquet").replace("'","''")
iv=str(I/"membership_intervals.parquet").replace("'","''")
p=str(I/"prices.parquet").replace("'","''")
con=duckdb.connect()
queries={
"dow_bhf_daily_membership.csv":f"""
 SELECT date,ticker FROM read_parquet('{m}')
 WHERE date BETWEEN DATE '2019-04-01' AND DATE '2019-04-04'
 AND ticker IN ('DOW','BHF') ORDER BY date,ticker""",
"dow_bhf_intervals.csv":f"""
 SELECT ticker,start,"end" FROM read_parquet('{iv}')
 WHERE ticker IN ('DOW','BHF') ORDER BY ticker,start""",
"dow_bhf_prices.csv":f"""
 SELECT date,ticker,open,high,low,close,adj_close,source
 FROM read_parquet('{p}')
 WHERE date BETWEEN DATE '2019-04-01' AND DATE '2019-04-04'
 AND ticker IN ('DOW','BHF') ORDER BY ticker,date,source"""
}
for n,q in queries.items():
 d=con.execute(q).df(); d.to_csv(O/n,index=False); print(n,len(d)); print(d.to_string(index=False))
manifest={}
for f in sorted(I.iterdir()):
 manifest[f.name]={"sha256":hashlib.sha256(f.read_bytes()).hexdigest(),"bytes":f.stat().st_size}
(O/"input_manifest.json").write_text(json.dumps(manifest,indent=2))
