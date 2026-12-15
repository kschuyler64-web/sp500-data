from pathlib import Path
import hashlib, json
import duckdb
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
INPUT, OUT = ROOT / "input", ROOT / "output"
OUT.mkdir(exist_ok=True)
con = duckdb.connect()
members = str(INPUT / "members.parquet").replace("'", "''")
intervals = str(INPUT / "membership_intervals.parquet").replace("'", "''")
prices = str(INPUT / "prices.parquet").replace("'", "''")

audits = [
    ("fox_2019", "2019-03-14", "2019-03-22",
     ["FOX","FOXA","FOX-201903","FOXA-201903","TFCF","TFCFA"]),
    ("arconic_2020", "2020-03-30", "2020-04-08",
     ["ARNC-202308","HWM","WLL"]),
    ("airc_2020", "2020-12-11", "2020-12-23",
     ["AIRC","AIV","TSLA","DNKN"])
]
manifest = {"audit":"Targeted S&P DJI corporate-action membership checks",
            "input_files":{}, "outputs":{}, "windows":[]}
for name,start,end,tickers in audits:
    target_sql=",".join("'" + x + "'" for x in tickers)
    manifest["windows"].append({"name":name,"start":start,"end":end,"tickers":tickers})
    q = {
      f"{name}_membership.csv": f"""
        SELECT date,ticker FROM read_parquet('{members}')
        WHERE date BETWEEN DATE '{start}' AND DATE '{end}'
          AND ticker IN ({target_sql}) ORDER BY date,ticker""",
      f"{name}_intervals.csv": f"""
        SELECT ticker,start,"end" FROM read_parquet('{intervals}')
        WHERE ticker IN ({target_sql}) ORDER BY ticker,start""",
      f"{name}_prices.csv": f"""
        SELECT date,ticker,open,high,low,close,adj_close,dividends,stock_splits,source
        FROM read_parquet('{prices}')
        WHERE date BETWEEN DATE '{start}' AND DATE '{end}'
          AND ticker IN ({target_sql}) ORDER BY ticker,date,source"""
    }
    for filename,sql in q.items():
        df=con.execute(sql).df()
        df.to_csv(OUT/filename,index=False)
        manifest["outputs"][filename]={"rows":len(df),"sha256":hashlib.sha256((OUT/filename).read_bytes()).hexdigest()}
for p in sorted(INPUT.iterdir()):
    manifest["input_files"][p.name]={"bytes":p.stat().st_size,"sha256":hashlib.sha256(p.read_bytes()).hexdigest()}
(OUT/"manifest.json").write_text(json.dumps(manifest,indent=2))
print(json.dumps(manifest,indent=2))
