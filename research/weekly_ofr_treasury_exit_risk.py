#!/usr/bin/env python3
"""Weekly SPY forward-drawdown model using OFR FSI and U.S. Treasury primary-source data.

No FRED or Chicago Fed series are used. Candidate A remains frozen. This is a
predictive diagnostic, not a portfolio backtest or live allocation rule.
"""
import argparse, hashlib, json, re, xml.etree.ElementTree as ET
from pathlib import Path
import duckdb
import numpy as np
import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import brier_score_loss, roc_auc_score, average_precision_score

PRICE_FEATURES = [
    "ret_1w", "ret_4w", "ret_13w", "ret_26w",
    "gap_sma10w", "gap_sma40w", "rv_4w", "rv_13w",
    "dd_13w", "dd_52w"
]
CURVE_FEATURES = ["curve_level", "curve_chg4w", "curve_chg13w"]
FSI_FEATURES = ["ofr_fsi_level", "ofr_fsi_chg5d", "ofr_fsi_chg20d", "ofr_fsi_z60d"]
OFR_COMPONENTS = ["credit", "equity_valuation", "funding", "safe_assets", "volatility"]
OFR_COMPONENT_FEATURES = [f"ofr_{c}_{s}" for c in OFR_COMPONENTS for s in ("level", "chg20d")]
ARMS = {
    "price_plus_treasury_curve": CURVE_FEATURES,
    "price_plus_ofr_fsi": FSI_FEATURES,
    "price_plus_ofr_components": OFR_COMPONENT_FEATURES,
    "price_plus_curve_and_fsi": CURVE_FEATURES + FSI_FEATURES,
    "price_plus_curve_and_ofr_components": CURVE_FEATURES + OFR_COMPONENT_FEATURES,
}

def sha256(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""): h.update(block)
    return h.hexdigest()

def norm(s):
    return re.sub(r"[^a-z0-9]+","",str(s).lower())

def read_ofr(path):
    x=pd.read_csv(path)
    date_col=next((c for c in x.columns if "date" in norm(c)),x.columns[0])
    x[date_col]=pd.to_datetime(x[date_col],errors="coerce")
    x=x.dropna(subset=[date_col]).set_index(date_col).sort_index()
    cols={norm(c):c for c in x.columns}
    def pick(candidates, contains=None):
        for c in candidates:
            if norm(c) in cols: return cols[norm(c)]
        if contains:
            for k,v in cols.items():
                if contains in k: return v
        return None
    total=pick(["fsi","ofr_fsi","financial_stress_index"],"stressindex") or pick(["fsi","ofr_fsi"],"fsi")
    if total is None: raise RuntimeError(f"OFR total FSI column not found; columns={list(x.columns)}")
    out=pd.DataFrame(index=x.index)
    out["ofr_fsi"]=pd.to_numeric(x[total],errors="coerce")
    for c in OFR_COMPONENTS:
        col=pick([c,f"ofr_{c}"],c)
        if col is None: raise RuntimeError(f"OFR component '{c}' not found; columns={list(x.columns)}")
        out[f"ofr_{c}"]=pd.to_numeric(x[col],errors="coerce")
    return out.dropna(subset=["ofr_fsi"])

def parse_treasury_xml(path):
    root=ET.parse(path).getroot()
    rows=[]
    def local(tag): return tag.split("}")[-1].lower()
    for entry in root.iter():
        if local(entry.tag)!="entry": continue
        props=next((e for e in entry.iter() if local(e.tag)=="properties"),None)
        if props is None: continue
        d={local(e.tag):e.text for e in props}
        date_raw=next((v for k,v in d.items() if "date" in k and v),None)
        if not date_raw: continue
        m=re.search(r"datetime'([^']+)'",date_raw)
        date=pd.to_datetime(m.group(1) if m else date_raw,errors="coerce")
        if pd.isna(date): continue
        def find_yield(maturity):
            candidates=[]
            for k,v in d.items():
                kk=k.replace("_","")
                if maturity in kk and ("year" in kk or "yr" in kk):
                    candidates.append(v)
            for v in candidates:
                try:
                    if v not in (None,"null",""): return float(v)
                except Exception: pass
            return np.nan
        y2=find_yield("2")
        y10=find_yield("10")
        rows.append({"date":date,"2 Yr":y2,"10 Yr":y10})
    if not rows: raise RuntimeError(f"No Treasury rows parsed from {path}")
    return pd.DataFrame(rows).drop_duplicates("date").set_index("date").sort_index()

def read_treasury(archive_csv, xml_2025, xml_2026):
    x=pd.read_csv(archive_csv)
    date_col=next((c for c in x.columns if norm(c)=="date"),x.columns[0])
    cmap={norm(c):c for c in x.columns}
    c2=next((cmap[k] for k in ("2yr","2year","bc2year") if k in cmap),None)
    c10=next((cmap[k] for k in ("10yr","10year","bc10year") if k in cmap),None)
    if c2 is None or c10 is None: raise RuntimeError(f"Treasury archive columns not recognized: {list(x.columns)}")
    base=pd.DataFrame({"2 Yr":pd.to_numeric(x[c2],errors="coerce").to_numpy(),
                       "10 Yr":pd.to_numeric(x[c10],errors="coerce").to_numpy()},
                      index=pd.to_datetime(x[date_col].astype(str).str.strip(),format="%m/%d/%y",errors="coerce")).dropna(how="all")
    base.index.name="date"
    extra=pd.concat([parse_treasury_xml(xml_2025),parse_treasury_xml(xml_2026)])
    z=pd.concat([base,extra]).sort_index()
    z=z[~z.index.duplicated(keep="last")]
    z["curve"]=z["10 Yr"]-z["2 Yr"]
    return z[["curve"]].dropna()

def make_predictions(d, features, test_start, min_train=100):
    rows=[]
    x=d.dropna(subset=features+["risk60","label_end"]).copy().sort_index()
    test_dates=x.index[x.index>=test_start]
    for dt in test_dates:
        train=x[(x.index<dt)&(x.label_end<dt)]
        if len(train)<min_train or train.risk60.nunique()<2: continue
        model=make_pipeline(StandardScaler(),LogisticRegression(alpha=10,max_iter=2000,solver="lbfgs"))
        model.fit(train[features],train.risk60.astype(int))
        p=float(model.predict_proba(x.loc[[dt],features])[:,1][0])
        rows.append({"date":dt,"actual":int(x.loc[dt,"risk60"]),"probability":p,
                     "base_rate":float(train.risk60.mean()),"train_n":len(train),
                     "train_events":int(train.risk60.sum()),"label_end":x.loc[dt,"label_end"]})
    return pd.DataFrame(rows).set_index("date") if rows else pd.DataFrame()

def metrics(pred):
    if pred.empty: return {}
    y=pred.actual.astype(int); p=pred.probability.clip(1e-6,1-1e-6)
    base=pred.base_rate.clip(1e-6,1-1e-6)
    bs=brier_score_loss(y,p); bbase=brier_score_loss(y,base)
    return {"n":len(pred),"events":int(y.sum()),"event_rate":float(y.mean()),
            "brier":float(bs),"base_brier":float(bbase),
            "brier_skill":float(1-bs/bbase),
            "auc":float(roc_auc_score(y,p)) if y.nunique()>1 else None,
            "average_precision":float(average_precision_score(y,p)) if y.nunique()>1 else None}

def block_bootstrap_diff(a,b,reps=2000,block=52,seed=20261211):
    z=a[["actual","probability"]].join(b[["probability"]].rename(columns={"probability":"price_probability"}),how="inner")
    if len(z)<104: return {"paired_n":len(z),"brier_diff_ci95":None,"brier_diff_mean":None}
    y=z.actual.to_numpy(); p1=z.probability.to_numpy(); p0=z.price_probability.to_numpy()
    rng=np.random.default_rng(seed); n=len(z); diff=[]
    for _ in range(reps):
        ix=[]
        while len(ix)<n:
            s=int(rng.integers(0,n)); ix.extend([(s+j)%n for j in range(block)])
        ix=np.asarray(ix[:n])
        diff.append(np.mean((y[ix]-p1[ix])**2)-np.mean((y[ix]-p0[ix])**2))
    return {"paired_n":n,"brier_diff_ci95":[float(np.quantile(diff,.025)),float(np.quantile(diff,.975))],
            "brier_diff_mean":float(np.mean(diff))}

def spaced_robustness(a,b,step=12):
    z=a[["actual","probability"]].join(b[["probability"]].rename(columns={"probability":"price_probability"}),how="inner")
    bd=[]; ad=[]
    for off in range(step):
        q=z.iloc[off::step]
        if len(q)<30 or q.actual.nunique()<2: continue
        bd.append(brier_score_loss(q.actual,q.probability)-brier_score_loss(q.actual,q.price_probability))
        ad.append(roc_auc_score(q.actual,q.probability)-roc_auc_score(q.actual,q.price_probability))
    return {"median_brier_diff_12w":float(np.median(bd)) if bd else None,
            "min_brier_diff_12w":float(np.min(bd)) if bd else None,
            "max_brier_diff_12w":float(np.max(bd)) if bd else None,
            "median_auc_diff_12w":float(np.median(ad)) if ad else None,
            "min_auc_diff_12w":float(np.min(ad)) if ad else None,
            "max_auc_diff_12w":float(np.max(ad)) if ad else None}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--prices",required=True); ap.add_argument("--ofr",required=True)
    ap.add_argument("--treasury-archive",required=True); ap.add_argument("--treasury-2025",required=True)
    ap.add_argument("--treasury-2026",required=True); ap.add_argument("--out",required=True)
    ap.add_argument("--start",default="2007-01-01"); ap.add_argument("--end",default="2026-12-03")
    a=ap.parse_args()
    out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
    con=duckdb.connect(); pth=Path(a.prices).resolve().as_posix().replace("'","''")
    raw=con.execute(f"""SELECT CAST(date AS DATE) AS date, adj_close FROM read_parquet('{pth}')
      WHERE ticker='SPY' AND date >= DATE '1999-01-01' AND date <= DATE '{a.end}' ORDER BY date""").df()
    raw["date"]=pd.to_datetime(raw.date)
    if raw.empty or raw.date.duplicated().any() or raw.adj_close.isna().any(): raise RuntimeError("SPY price input failed QA")
    spy=raw.set_index("date").adj_close.astype(float).sort_index()
    weekly_dates=pd.DatetimeIndex(pd.Series(spy.index,index=spy.index).groupby(spy.index.to_period("W-FRI")).last().values)
    w=spy.reindex(weekly_dates).to_frame("spy"); r=w.spy.pct_change()
    w["ret_1w"]=w.spy.pct_change(1); w["ret_4w"]=w.spy.pct_change(4)
    w["ret_13w"]=w.spy.pct_change(13); w["ret_26w"]=w.spy.pct_change(26)
    w["gap_sma10w"]=w.spy/w.spy.rolling(10).mean()-1; w["gap_sma40w"]=w.spy/w.spy.rolling(40).mean()-1
    w["rv_4w"]=r.rolling(4).std(ddof=1)*np.sqrt(52); w["rv_13w"]=r.rolling(13).std(ddof=1)*np.sqrt(52)
    w["dd_13w"]=w.spy/w.spy.rolling(13).max()-1; w["dd_52w"]=w.spy/w.spy.rolling(52).max()-1
    # Treasury primary-source curve: previous XNYS session avoids same-close timing ambiguity.
    tr=read_treasury(a.treasury_archive,a.treasury_2025,a.treasury_2026)
    curve=tr.curve.reindex(spy.index).ffill(limit=5).shift(1)
    curve_coverage=float(curve.loc[pd.Timestamp("2007-01-01"):pd.Timestamp(a.end)].notna().mean())
    if curve_coverage < 0.95: raise RuntimeError(f"Treasury curve coverage below 95%: {curve_coverage:.3%}")
    cw=curve.reindex(weekly_dates)
    w["curve_level"]=cw.to_numpy(); w["curve_chg4w"]=w.curve_level-w.curve_level.shift(4)
    w["curve_chg13w"]=w.curve_level-w.curve_level.shift(13)
    # OFR says the public feed is current through two business days before publication.
    # Shift by two XNYS sessions before using the observation at a Friday signal.
    ofr=read_ofr(a.ofr)
    ofr_daily=ofr.reindex(spy.index).ffill(limit=5).shift(2)
    ow=ofr_daily.reindex(weekly_dates)
    w["ofr_fsi_level"]=ow.ofr_fsi.to_numpy()
    w["ofr_fsi_chg5d"]=ofr_daily.ofr_fsi.diff(5).reindex(weekly_dates).to_numpy()
    w["ofr_fsi_chg20d"]=ofr_daily.ofr_fsi.diff(20).reindex(weekly_dates).to_numpy()
    w["ofr_fsi_z60d"]=((ofr_daily.ofr_fsi-ofr_daily.ofr_fsi.rolling(60).mean())/
                       ofr_daily.ofr_fsi.rolling(60).std()).reindex(weekly_dates).to_numpy()
    for c in OFR_COMPONENTS:
        col=f"ofr_{c}"
        w[f"{col}_level"]=ow[col].to_numpy()
        w[f"{col}_chg20d"]=ofr_daily[col].diff(20).reindex(weekly_dates).to_numpy()
    # Forward 60-session max drawdown target, from signal close through forward window.
    idx=spy.index; labels=[]
    for dt in weekly_dates:
        i=idx.get_indexer([dt])[0]
        if i<0 or i+60>=len(idx): continue
        path=spy.iloc[i:i+61].to_numpy()
        mdd=float((path/np.maximum.accumulate(path)-1).min())
        labels.append({"date":dt,"future_mdd60":-mdd,"risk60":int(-mdd>=.08),"label_end":idx[i+60]})
    d=w.join(pd.DataFrame(labels).set_index("date"),how="inner")
    d=d[d.index>=pd.Timestamp("2000-01-01")]
    summary=[]; allpred=[]
    for arm,macro_cols in ARMS.items():
        feat=PRICE_FEATURES+macro_cols
        eligible=d.dropna(subset=feat+["risk60","label_end"]).copy()
        p=make_predictions(eligible,PRICE_FEATURES,pd.Timestamp(a.start))
        q=make_predictions(eligible,feat,pd.Timestamp(a.start))
        if p.empty or q.empty: continue
        pm=metrics(p); qm=metrics(q); boot=block_bootstrap_diff(q,p); robust=spaced_robustness(q,p)
        row={"arm":arm,"features":len(feat),"start":str(q.index.min().date()),"end":str(q.index.max().date()),
             "n":qm["n"],"events":qm["events"],"event_rate":qm["event_rate"],
             "price_only_brier":pm["brier"],"enhanced_brier":qm["brier"],
             "price_only_auc":pm["auc"],"enhanced_auc":qm["auc"],
             "price_only_base_brier":pm["base_brier"],"enhanced_base_brier":qm["base_brier"],
             "price_only_brier_skill":pm["brier_skill"],"enhanced_brier_skill":qm["brier_skill"],
             "paired_brier_diff_enhanced_minus_price":boot["brier_diff_mean"],
             "paired_brier_diff_ci95":json.dumps(boot["brier_diff_ci95"]),
             "paired_n":boot["paired_n"],**robust}
        summary.append(row)
        for name,pred in [("price_only",p),("enhanced",q)]:
            z=pred.copy(); z["arm"]=arm; z["model"]=name; allpred.append(z.reset_index())
    pd.DataFrame(summary).to_csv(out/"weekly_ofr_treasury_exit_risk_summary.csv",index=False)
    pd.concat(allpred,ignore_index=True).to_csv(out/"weekly_ofr_treasury_exit_risk_predictions.csv",index=False)
    provenance={}
    for label,path in [("ofr_fsi",a.ofr),("treasury_archive",a.treasury_archive),
                       ("treasury_2025",a.treasury_2025),("treasury_2026",a.treasury_2026)]:
        provenance[label]={"file":Path(path).name,"sha256":sha256(path),"bytes":Path(path).stat().st_size}
    manifest={"sample_start":a.start,"sample_end":a.end,"signal_frequency":"last SPY trading session of W-FRI week",
      "target":"future 60-session maximum close-to-close SPY drawdown >= 8%",
      "label_purge":"training observation included only after full 60-session forward label_end is strictly before test date",
      "training":"expanding chronological; history from 2000; score from requested start; min 100 matured rows",
      "model":"StandardScaler + LogisticRegression(alpha=10), fixed/no tuning",
      "treasury_timing":"direct U.S. Treasury par-yield data; 10Y minus 2Y; lagged one XNYS session",
      "ofr_timing":"OFR states published feed is current through two business days prior; OFR features lagged two XNYS sessions",
      "ofr_revision_caveat":"latest OFR file snapshot; OFR posts corrections/revision history. No historical point-in-time file vintages reconstructed.",
      "data_sources":"Direct U.S. Treasury CSV archive/XML feed and direct U.S. Treasury Office of Financial Research FSI CSV. No FRED or Chicago Fed series used.",
      "excluded":"BAA10Y excluded due Moody's proprietary data restrictions. FRED/Chicago Fed macro series excluded from this model because their source-use/reuse terms were not appropriate for this model-training workflow.",
      "frozen_baseline":"Leading Candidate A unchanged; this is predictive diagnostic only",
      "inputs":{"prices_sha256":sha256(a.prices),"macro":provenance},
      "weekly_rows":int(len(d)),"treasury_curve_coverage":curve_coverage,
      "treasury_observations":int(tr.curve.notna().sum()),"treasury_first_date":str(tr.index.min().date()),
      "treasury_last_date":str(tr.index.max().date())}
    (out/"weekly_ofr_treasury_exit_risk_manifest.json").write_text(json.dumps(manifest,indent=2))
    print(pd.DataFrame(summary).to_string(index=False))
    print(json.dumps(manifest,indent=2))

if __name__=="__main__": main()
