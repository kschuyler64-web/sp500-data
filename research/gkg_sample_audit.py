import csv, hashlib, io, json, re, sys, urllib.request, zipfile
from datetime import datetime, timezone
from collections import Counter, defaultdict
from urllib.parse import urlsplit

MASTER = "https://data.gdeltproject.org/gdeltv2/masterfilelist.txt"
OUT = "gkg_sample_audit.json"
terms = re.compile(r"\b(stock market|S&P 500|equities|Wall Street|Federal Reserve|recession|credit market|bond market|financial market|market volatility)\b", re.I)

req=urllib.request.Request(MASTER, headers={"User-Agent":"public-sentiment-research/0.1"})
with urllib.request.urlopen(req, timeout=60) as r:
    master=r.read().decode("utf-8","replace")
files=[]
for line in master.splitlines():
    parts=line.split()
    if len(parts)>=3 and ".gkg.csv.zip" in parts[-1] and "translation" not in parts[-1]:
        url_token = next((p for p in parts if ".gkg.csv.zip" in p), None)
        md5_token = next((p for p in parts if re.fullmatch(r"[0-9a-fA-F]{32}", p)), None)
        size_token = next((p for p in parts if p.isdigit()), None)
        if url_token and md5_token and size_token:
            files.append((url_token, md5_token, int(size_token)))
if not files:
    raise RuntimeError("No GKG files found in master file list")
blob=None
url=expected_md5=None
expected_bytes=None
last_error=None
# Newest master-list entries can briefly precede publication of their ZIP.
for candidate in reversed(files):
    candidate_url, candidate_md5, candidate_bytes = candidate
    try:
        print("Trying GKG file:", candidate_url)
        req=urllib.request.Request(candidate_url.replace("http://","https://"), headers={"User-Agent":"public-sentiment-research/0.1"})
        with urllib.request.urlopen(req, timeout=180) as r:
            candidate_blob=r.read()
        actual=hashlib.md5(candidate_blob).hexdigest()
        if len(candidate_blob)!=candidate_bytes or actual.lower()!=candidate_md5.lower():
            raise RuntimeError("Integrity mismatch")
        url,expected_md5,expected_bytes=candidate_url,candidate_md5,candidate_bytes
        blob=candidate_blob
        break
    except Exception as exc:
        last_error=exc
        print("Candidate unavailable or invalid; falling back:",repr(exc))
if blob is None:
    raise RuntimeError("No downloadable verified GKG file: "+str(last_error))
print("Selected verified GKG file:",url,"bytes:",expected_bytes,"md5:",expected_md5)
actual_md5=hashlib.md5(blob).hexdigest()
with zipfile.ZipFile(io.BytesIO(blob)) as z:
    names=z.namelist()
    if len(names)!=1:
        print("ZIP members:", names)
    raw=z.read(names[0]).decode("utf-8","replace")
lines=raw.splitlines()
if not lines:
    raise RuntimeError("Empty GKG file")
sample=next(csv.reader([lines[0]], delimiter="\t"))
print("Columns:",len(sample))
print("First record fields (truncated):",json.dumps([x[:180] for x in sample],ensure_ascii=False))
print("First record full field lengths:", json.dumps([len(x) for x in sample]))
counts={"records":0,"web_records":0,"with_tone":0,"with_gcam":0,"with_themes":0,"market_keyword_url_only":0,"translated_records":0}
tone_values=[]
examples=[]
theme_counts=Counter()
domain_counts=Counter()
gcam_stats=defaultdict(lambda: {"present":0,"raw_count":0,"density_sum":0.0})
target_gcam=["c4.16","c6.4","c6.5","c6.6","c5.33"]
target_themes=["ECON_STOCKMARKET","ECON_FINANCIALMARKETS","ECON_BANKING","ECON_CURRENCY","ECON_INTEREST_RATES","ECON_INFLATION","ECON_DEBT"]
csv.field_size_limit(sys.maxsize)
for row in csv.reader(lines, delimiter="\t"):
    if not row: continue
    counts["records"]+=1
    if len(row)>7 and row[7]:
        counts["with_themes"]+=1
        theme_counts.update(t for t in row[7].split(";") if t)
    if len(row)>4 and row[4]:
        host=urlsplit(row[4]).netloc.lower()
        if host: domain_counts[host]+=1
    if len(row)>2 and row[2]=="1": counts["web_records"]+=1
    if len(row)>15 and row[15]:
        counts["with_tone"]+=1
        try: tone_values.append(float(row[15].split(",")[0]))
        except Exception: pass
    if len(row)>17 and row[17]:
        counts["with_gcam"]+=1
        vals=dict(re.findall(r"((?:c|v)\d+\.\d+|wc):(-?\d+(?:\.\d+)?)",row[17]))
        wc=float(vals.get("wc",0) or 0)
        for key in target_gcam:
            if key in vals:
                raw=float(vals[key])
                gcam_stats[key]["present"]+=1
                gcam_stats[key]["raw_count"]+=raw
                if key.startswith("c") and wc>0:
                    gcam_stats[key]["density_sum"]+=raw/wc
    if len(row)>4 and terms.search(row[4]):
        counts["market_keyword_url_only"]+=1
        
        if len(examples)<10: examples.append({"record_id":row[0] if row else "", "published":row[1] if len(row)>1 else "", "source":row[3] if len(row)>3 else "", "source_collection":row[2] if len(row)>2 else "", "url":row[4] if len(row)>4 else "", "themes":(row[7] if len(row)>7 else "")[:1000], "tone":row[15] if len(row)>15 else "", "gcam":(row[17] if len(row)>17 else "")[:1000]})
    if row and "-T" in row[0]: counts["translated_records"]+=1
result={"retrieved_utc":datetime.now(timezone.utc).isoformat(),"source_url":url,"zip_bytes":len(blob),"md5":actual_md5,"zip_member":names[0],"line_count":len(lines),"first_row_column_count":len(sample),"first_record_fields":sample,"counts":counts,"tone_sample_min":min(tone_values) if tone_values else None,"tone_sample_max":max(tone_values) if tone_values else None,"market_examples":examples,"gcam_target_stats":{k:{**v,"mean_density_among_matches":(v["density_sum"]/v["present"] if v["present"] else None),"mean_density_all_records":(v["density_sum"]/counts["records"] if counts["records"] else None)} for k,v in gcam_stats.items()},"target_theme_counts":{k:theme_counts.get(k,0) for k in target_themes},"top_25_themes":theme_counts.most_common(25),"unique_domains":len(domain_counts),"top_25_domains":domain_counts.most_common(25),"first_five_records":[row[:27] for row in list(csv.reader(lines[:5], delimiter="\t"))],"schema_warning":"Field indexes follow official GKG 2.1 ordering; the daily V2.1DATE is file-level publication metadata, while GKGRECORDID prefix is batch availability time. Validate row count and values before measures.", "field_map":{"0":"GKGRECORDID","1":"V2.1DATE","2":"V2SOURCECOLLECTIONIDENTIFIER","3":"V2SOURCECOMMONNAME","4":"V2DOCUMENTIDENTIFIER","7":"V1THEMES","15":"V1.5TONE","17":"V2GCAM"}}
with open(OUT,"w",encoding="utf-8") as f: json.dump(result,f,indent=2)
print(json.dumps(result,indent=2))
