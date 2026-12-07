import csv, hashlib, io, json, re, sys, urllib.request, zipfile
from collections import Counter, defaultdict
from datetime import datetime, timezone
from urllib.parse import urlsplit

INDEX="https://data.gdeltproject.org/gkg/index.html"
LOOKUP="https://data.gdeltproject.org/api/v2/guides/LOOKUP-GKGTHEMES.TXT"
DATES=["20261205","20261130","20261013","20250331"]
TARGET_GCAM=["c4.16","c6.4","c6.5","c6.6","c5.33"]
TARGET_THEMES=["ECON_STOCKMARKET","ECON_FINANCIALMARKETS","ECON_BANKING","ECON_CURRENCY","ECON_INTEREST_RATES","ECON_INFLATION","ECON_DEBT"]
req=urllib.request.Request(INDEX,headers={"User-Agent":"public-sentiment-research/0.1"})
with urllib.request.urlopen(req,timeout=90) as r: html=r.read().decode("utf-8","replace")
entries={}
for line in html.splitlines():
    if ".gkg.csv.zip" not in line or "MD5:" not in line: continue
    dm=re.search(r'(\\d{8})\\.gkg\\.csv\\.zip',line)
    mm=re.search(r'MD5:\\s*([0-9a-fA-F]{32})',line)
    sm=re.search(r'\\(([0-9.]+)(MB|KB)\\)',line)
    hm=re.search(r'href="([^"]+)"',line)
    if not (dm and mm and sm and hm): continue
    date,md5=dm.group(1),mm.group(1)
    size,unit=sm.group(1),sm.group(2)
    href=hm.group(1)
    url=href if href.startswith("http") else "https://data.gdeltproject.org/gkg/"+href.lstrip("/")
    entries[date]=(url,md5,int(float(size)*(1024*1024 if unit=="MB" else 1024)))
if not entries:
    raise RuntimeError("Could not parse daily GKG archive index")
lookup_req=urllib.request.Request(LOOKUP,headers={"User-Agent":"public-sentiment-research/0.1"})
with urllib.request.urlopen(lookup_req,timeout=60) as r: lookup_text=r.read().decode("utf-8","replace")
lookup_lines=[x for x in lookup_text.splitlines() if x.strip() and not x.lstrip().startswith("#")]
target_lookup=[x for x in lookup_lines if any(t in x.upper() for t in ["STOCK","FINANC","BANK","CURRENC","INTEREST","INFLATION","DEBT","ECON"])]
results=[]
for date in DATES:
    if date not in entries:
        results.append({"date":date,"status":"not present in current archive index"})
        continue
    url,expected_md5,expected_bytes=entries[date]
    if url.startswith("/"): url="https://data.gdeltproject.org"+url
    elif url.startswith("http://"): url=url.replace("http://","https://")
    req=urllib.request.Request(url,headers={"User-Agent":"public-sentiment-research/0.1"})
    with urllib.request.urlopen(req,timeout=240) as r: blob=r.read()
    md5=hashlib.md5(blob).hexdigest()
    if md5.lower()!=expected_md5.lower(): raise RuntimeError("MD5 mismatch for "+date)
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        name=z.namelist()[0]
        raw=z.read(name).decode("utf-8","replace")
    csv.field_size_limit(sys.maxsize)
    rows=csv.reader(io.StringIO(raw),delimiter="\t")
    n=0; web=0; theme_n=0; tone_n=0; gcam_n=0
    themes=Counter(); domains=Counter()
    gcam=defaultdict(lambda:{"present":0,"density_sum":0.0,"raw":0.0})
    doc_urls=set()
    for row in rows:
        if len(row)<18: continue
        n+=1
        if row[2]=="1": web+=1
        if row[4]: 
            host=urlsplit(row[4]).netloc.lower()
            if host: domains[host]+=1
            doc_urls.add(row[4].split("?")[0].rstrip("/").lower())
        if row[7]:
            theme_n+=1; themes.update(t for t in row[7].split(";") if t)
        if row[15]: tone_n+=1
        if row[17]:
            gcam_n+=1
            vals=dict(re.findall(r"((?:c|v)\d+\.\d+|wc):(-?\d+(?:\.\d+)?)",row[17]))
            wc=float(vals.get("wc",0) or 0)
            for k in TARGET_GCAM:
                if k in vals:
                    gcam[k]["present"]+=1
                    gcam[k]["raw"]+=float(vals[k])
                    if k.startswith("c") and wc>0: gcam[k]["density_sum"]+=float(vals[k])/wc
    results.append({"date":date,"status":"verified","bytes":len(blob),"md5":md5,"records":n,"web_records":web,"with_themes":theme_n,"with_tone":tone_n,"with_gcam":gcam_n,"unique_urls":len(doc_urls),"unique_domains":len(domains),"target_theme_counts":{k:themes.get(k,0) for k in TARGET_THEMES},"gcam":{k:{"present":v["present"],"mean_density_all_records":v["density_sum"]/n if n else None,"mean_density_among_matches":v["density_sum"]/v["present"] if v["present"] else None} for k,v in gcam.items()},"top_domains":domains.most_common(10),"top_themes":themes.most_common(15)})
out={"retrieved_utc":datetime.now(timezone.utc).isoformat(),"dates":DATES,"theme_lookup_lines":len(lookup_lines),"financial_theme_lookup_matches":target_lookup,"daily_results":results,"method":"Daily GKG 2.1 archives; verify MD5; parse tab-delimited records; unique URL count is a simple normalized-URL proxy, not full semantic deduplication."}
with open("gkg_multiday_coverage.json","w") as f: json.dump(out,f,indent=2)
print(json.dumps(out,indent=2))
