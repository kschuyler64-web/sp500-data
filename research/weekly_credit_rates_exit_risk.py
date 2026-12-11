#!/usr/bin/env python3
"""Weekly SPY forward-drawdown risk model with independent rates/financial-conditions features.

Exploratory diagnostic only. Candidate A is not modified. NFCI-family observations use
a conservative one-week publication lag, but the downloaded history is latest-vintage,
not ALFRED point-in-time vintages; these results cannot establish historical tradability.
"""
import argparse, hashlib, json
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
ARMS = {
    "price_plus_curve": ["curve_level", "curve_chg4w", "curve_chg13w"],
    "price_plus_nfci": ["nfci_level", "nfci_chg4w", "nfci_chg13w",
                        "anfci_level", "anfci_chg4w", "anfci_chg13w"],
    "price_plus_credit_risk_subindices": [
        "nfcicredit_level", "nfcicredit_chg4w", "nfcicredit_chg13w",
        "nfcirisk_level", "nfcirisk_chg4w", "nfcirisk_chg13w"
    ],
    "price_plus_curve_nfci": [
        "curve_level", "curve_chg4w", "curve_chg13w",
        "nfci_level", "nfci_chg4w", "nfci_chg13w",
        "anfci_level", "anfci_chg4w", "anfci_chg13w"
    ],
    "price_plus_curve_credit_risk": [
        "curve_level", "curve_chg4w", "curve_chg13w",
        "nfcicredit_level", "nfcicredit_chg4w", "nfcicredit_chg13w",
        "nfcirisk_level", "nfcirisk_chg4w", "nfcirisk_chg13w"
    ]
}

def sha256(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""): h.update(block)
    return h.hexdigest()

def read_fred(path, series):
    x=pd.read_csv(path)
    date_col=x.columns[0]
    value_col=series if series in x.columns else x.columns[1]
    z=pd.Series(pd.to_numeric(x[value_col],errors="coerce").values,
                index=pd.to_datetime(x[date_col]),name=series).dropna().sort_index()
    z=z[~z.index.duplicated(keep="last")]
    return z

def weekly_asof(signal_dates, series, name, delay_days):
    """Attach only observations whose conservative availability date has passed."""
    z=series.rename("value").rename_axis("obs_date").reset_index()
    z["available_date"]=z["obs_date"]+pd.to_timedelta(delay_days,unit="D")
    left=pd.DataFrame({"signal_date":pd.DatetimeIndex(signal_dates)}).sort_values("signal_date")
    merged=pd.merge_asof(left,z.sort_values("available_date"),
                         left_on="signal_date",right_on="available_date",direction="backward")
    out=pd.DataFrame(index=pd.DatetimeIndex(merged.signal_date))
    out[name+"_level"]=merged.value.to_numpy()
    out[name+"_chg4w"]=out[name+"_level"]-out[name+"_level"].shift(4)
    out[name+"_chg13w"]=out[name+"_level"]-out[name+"_level"].shift(13)
    return out

def make_predictions(d, features, test_start, min_train=100):
    rows=[]
    x=d.dropna(subset=features+["risk60","label_end"]).copy()
    x=x.sort_index()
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
    return {"n":len(pred),"events":int(y.sum()),"event_rate":float(y.mean()),
            "brier":float(brier_score_loss(y,p)),
            "base_brier":float(brier_score_loss(y,base)),
            "brier_skill_vs_expanding_base":float(1-brier_score_loss(y,p)/brier_score_loss(y,base)),
            "auc":float(roc_auc_score(y,p)) if y.nunique()>1 else None,
            "average_precision":float(average_precision_score(y,p)) if y.nunique()>1 else None}

def block_bootstrap_diff(a,b,reps=2000,block=52,seed=20261211):
    """Paired moving-block bootstrap of enhanced minus price-only Brier."""
    z=a[["actual","probability"]].join(
        b[["probability"]].rename(columns={"probability":"price_probability"}),
        how="inner")
    if len(z)<104: return {"paired_n":len(z),"brier_diff_ci95":None}
    z=z.reset_index(drop=True)
    y=z.actual.to_numpy()
    p1=z.probability.to_numpy()
    p0=z.price_probability.to_numpy()
    diff=[]
    rng=np.random.default_rng(seed)
    n=len(z)
    for _ in range(reps):
        ix=[]
        while len(ix)<n:
            s=int(rng.integers(0,n))
            ix.extend([(s+j)%n for j in range(block)])
        ix=np.asarray(ix[:n])
        diff.append(np.mean((y[ix]-p1[ix])**2)-np.mean((y[ix]-p0[ix])**2))
    return {"paired_n":n,"brier_diff_ci95":[float(np.quantile(diff,.025)),float(np.quantile(diff,.975))],
            "brier_diff_mean":float(np.mean(diff))}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--prices",required=True)
    ap.add_argument("--fred-dir",required=True)
    ap.add_argument("--out",required=True)
    ap.add_argument("--start",default="2007-01-01")
    ap.add_argument("--end",default="2026-12-03")
    a=ap.parse_args()
    out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
    fred=Path(a.fred_dir)
    con=duckdb.connect()
    pth=Path(a.prices).resolve().as_posix().replace("'","''")
    raw=con.execute(f"""SELECT CAST(date AS DATE) AS date, adj_close
       FROM read_parquet('{pth}') WHERE ticker='SPY'
       AND date >= DATE '1999-01-01' AND date <= DATE '{a.end}'
       ORDER BY date""").df()
    raw["date"]=pd.to_datetime(raw.date)
    if raw.empty or raw.date.duplicated().any() or raw.adj_close.isna().any():
        raise RuntimeError("SPY price input failed duplicate/null QA")
    spy=raw.set_index("date").adj_close.astype(float).sort_index()
    # Actual last SPY session in each Friday-ending week.
    weekly_dates=pd.Series(spy.index,index=spy.index).groupby(spy.index.to_period("W-FRI")).last().values
    weekly_dates=pd.DatetimeIndex(weekly_dates)
    w=spy.reindex(weekly_dates).to_frame("spy")
    r=w.spy.pct_change()
    w["ret_1w"]=w.spy.pct_change(1); w["ret_4w"]=w.spy.pct_change(4)
    w["ret_13w"]=w.spy.pct_change(13); w["ret_26w"]=w.spy.pct_change(26)
    w["gap_sma10w"]=w.spy/w.spy.rolling(10).mean()-1
    w["gap_sma40w"]=w.spy/w.spy.rolling(40).mean()-1
    w["rv_4w"]=r.rolling(4).std(ddof=1)*np.sqrt(52)
    w["rv_13w"]=r.rolling(13).std(ddof=1)*np.sqrt(52)
    w["dd_13w"]=w.spy/w.spy.rolling(13).max()-1
    w["dd_52w"]=w.spy/w.spy.rolling(52).max()-1
    # Daily Treasury curve data: use the prior XNYS session to avoid same-close timing ambiguity.
    curve=read_fred(fred/"T10Y2Y.csv","T10Y2Y")
    curve_daily=curve.reindex(spy.index).ffill(limit=5).shift(1)
    curve_w=curve_daily.reindex(weekly_dates)
    w["curve_level"]=curve_w.to_numpy()
    w["curve_chg4w"]=w.curve_level-w.curve_level.shift(4)
    w["curve_chg13w"]=w.curve_level-w.curve_level.shift(13)
    # Chicago Fed weekly indices are dated to the Friday they describe. Use a full
    # seven-calendar-day lag: a Friday observation is not assumed available until
    # the following Friday. Historical values are latest-vintage, not ALFRED vintages.
    macro_series={}
    for s in ["NFCI","ANFCI","NFCICREDIT","NFCIRISK"]:
        macro_series[s]=read_fred(fred/f"{s}.csv",s)
    macro=pd.DataFrame(index=weekly_dates)
    for s,ser in macro_series.items():
        f=weekly_asof(weekly_dates,ser,s.lower(),7)
        macro=macro.join(f,how="left")
    w=w.join(macro,how="left")
    # Label: >=8% maximum close-to-close drawdown from a running peak over next 60 SPY sessions.
    idx=spy.index
    labels=[]
    for dt in weekly_dates:
        i=idx.get_indexer([dt])[0]
        if i<0 or i+60>=len(idx): continue
        path=spy.iloc[i:i+61].to_numpy()
        mdd=float((path/np.maximum.accumulate(path)-1).min())
        labels.append({"date":dt,"future_mdd60":-mdd,"risk60":int(-mdd>=.08),
                       "label_end":idx[i+60]})
    lab=pd.DataFrame(labels).set_index("date")
    d=w.join(lab,how="inner")
    start=pd.Timestamp(a.start)
    # Include 2000 onward as expanding training history; score only from requested start.
    d=d[d.index>=pd.Timestamp("2000-01-01")]
    summary=[]; allpred=[]
    for arm,macro_cols in ARMS.items():
        feat=PRICE_FEATURES+macro_cols
        eligible=d.dropna(subset=feat+["risk60","label_end"]).copy()
        p=make_predictions(eligible,PRICE_FEATURES,start)
        q=make_predictions(eligible,feat,start)
        if p.empty or q.empty: continue
        pm=metrics(p); qm=metrics(q)
        boot=block_bootstrap_diff(q,p)
        summary.append({"arm":arm,"features":len(feat),"start":str(q.index.min().date()),
                        "end":str(q.index.max().date()),"price_only_n":pm.get("n"),
                        "enhanced_n":qm.get("n"),"price_only_brier":pm.get("brier"),
                        "enhanced_brier":qm.get("brier"),"price_only_base_brier":pm.get("base_brier"),
                        "enhanced_base_brier":qm.get("base_brier"),"price_only_auc":pm.get("auc"),
                        "enhanced_auc":qm.get("auc"),"price_only_brier_skill":pm.get("brier_skill_vs_expanding_base"),
                        "enhanced_brier_skill":qm.get("brier_skill_vs_expanding_base"),
                        "paired_brier_diff_enhanced_minus_price":boot.get("brier_diff_mean"),
                        "paired_brier_diff_ci95":json.dumps(boot.get("brier_diff_ci95")),
                        "paired_n":boot.get("paired_n")})
        for name,pred in [("price_only",p),("enhanced",q)]:
            z=pred.copy(); z["arm"]=arm; z["model"]=name; allpred.append(z.reset_index())
    pd.DataFrame(summary).to_csv(out/"weekly_credit_rates_exit_risk_summary.csv",index=False)
    pd.concat(allpred,ignore_index=True).to_csv(out/"weekly_credit_rates_exit_risk_predictions.csv",index=False)
    # Data provenance, coverage, hashes, and explicit caveats.
    provenance={}
    for s in ["T10Y2Y","NFCI","ANFCI","NFCICREDIT","NFCIRISK"]:
        p=fred/f"{s}.csv"; ser=read_fred(p,s)
        provenance[s]={"file":p.name,"sha256":sha256(p),"first_observation":str(ser.index.min().date()),
                       "last_observation":str(ser.index.max().date()),"observations":int(len(ser))}
    manifest={"sample_start":a.start,"sample_end":a.end,"signal_frequency":"last SPY session of W-FRI week",
      "target":"future 60-session maximum close-to-close drawdown >= 8%",
      "label_purge":"training row included only after its full 60-session forward label_end is strictly before test signal date",
      "training":"expanding chronological; training history from 2000; scoring from requested start",
      "model":"StandardScaler + LogisticRegression(alpha=10; equivalent to C=0.1 under prior sklearn API), fixed/no tuning; minimum 100 matured training rows",
      "curve_timing":"T10Y2Y lagged one XNYS session; series methodology/source notes should be reviewed across its 2019 source update",
      "chicago_timing":"weekly NFCI-family observation lagged seven calendar days",
      "chicago_vintage_caveat":"FRED latest-vintage history, not ALFRED real-time vintages; revised historical data can cause hindsight. Diagnostic only until vintage audit.",
      "excluded_series":"BAA10Y excluded from archived inputs because FRED series notes identify Moody's proprietary data and redistribution/storage restrictions.",
      "transaction_costs":"not applicable; predictive diagnostic, not a portfolio backtest",
      "frozen_baseline":"Leading Candidate A unchanged; this is a diagnostic challenger study",
      "inputs":{"prices_sha256":sha256(a.prices),"fred":provenance},
      "rows_weekly":int(len(d)),"rows_with_price_features":int(d.dropna(subset=PRICE_FEATURES).shape[0])}
    (out/"weekly_credit_rates_exit_risk_manifest.json").write_text(json.dumps(manifest,indent=2))
    print(pd.DataFrame(summary).to_string(index=False))
    print(json.dumps(manifest,indent=2))

if __name__=="__main__": main()
