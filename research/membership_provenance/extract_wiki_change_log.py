from pathlib import Path
import io, json, re, urllib.request
import pandas as pd
from bs4 import BeautifulSoup

OUT = Path("output")
OUT.mkdir(exist_ok=True)
headers = {"User-Agent":"S&P500 membership research audit (GitHub Actions)"}
page = "List_of_S%26P_500_companies"
candidates = ["2026-09-01","2026-07-01","2026-05-01","2026-03-01",
              "2026-01-01","2025-11-01","2025-09-01","2025-06-01"]
df = None
revision = None
for ts in candidates:
    api = (f"https://en.wikipedia.org/w/api.php?action=query&prop=revisions"
           f"&titles={page}&rvlimit=1&rvdir=older&rvstart={ts}T00:00:00Z"
           f"&rvprop=ids|timestamp&format=json")
    req=urllib.request.Request(api,headers=headers)
    payload=json.load(urllib.request.urlopen(req,timeout=30))
    rev=list(payload["query"]["pages"].values())[0]["revisions"][0]
    url=f"https://en.wikipedia.org/w/index.php?title={page}&oldid={rev['revid']}"
    html=urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=60).read().decode()
    table=BeautifulSoup(html,"lxml").find("table",id="changes")
    if table is not None:
        df=pd.read_html(io.StringIO(str(table)))[0]
        df.columns=["date","added_ticker","added_name","removed_ticker","removed_name","reason"]
        df["date"]=pd.to_datetime(df["date"],errors="coerce")
        df=df.dropna(subset=["date"]).sort_values(["date","added_ticker","removed_ticker"])
        revision=rev
        break
if df is None:
    raise RuntimeError("Could not retrieve a Wikipedia revision with changes table")
df.to_csv(OUT/"wiki_change_log_full.csv",index=False)
(OUT/"wiki_revision.json").write_text(json.dumps(revision,indent=2))
# Isolate only changes after the historical snapshot cutoff.
df[df.date > pd.Timestamp("2019-01-11")].to_csv(OUT/"wiki_change_log_post_2019.csv",index=False)
print(f"revision={revision}; total_rows={len(df)}; post_2019_rows={(df.date > pd.Timestamp('2019-01-11')).sum()}; through={df.date.max()}")
