#!/usr/bin/env python3
"""Preregistered AAII retail sentiment incremental warning screen."""
from __future__ import annotations
import argparse, hashlib, json, time
from pathlib import Path
import numpy as np
import pandas as pd
import requests
import exchange_calendars as xcals
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, brier_score_loss

AAII_URL = "https://www.aaii.com/files/surveys/sentiment.xls"
EXPECTED_AAII_SHA = "e96051b03a7d8b1b46eef6b01b18cfffdd61062c0ed098524025a09c28fff02c"
EXPECTED_SPY_SHA = "7d3e87cdf7b94478e58737252c63c81740bed7a8792df8cd5a1f4a174c0537f6"
PRICE = ["spy_mom20", "spy_vol20", "spy_dist252_high", "spy_sma50_gap"]
SENTIMENT = ["aaii_bullish", "aaii_bearish", "aaii_bullish_change4", "aaii_bearish_change4"]
TRAIN_END = pd.Timestamp("2018-10-01")
TEST_START = pd.Timestamp("2019-01-02")
TEST_END = pd.Timestamp("2026-09-18")

def sha(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for b in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(b)
    return h.hexdigest()

def download_aaii(path):
    s = requests.Session()
    s.headers.update({
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36",
        "Accept": "application/vnd.ms-excel,application/octet-stream,*/*",
        "Referer": "https://www.aaii.com/sentimentsurvey/"
    })
    r = None
    for i in range(4):
        r = s.get(AAII_URL, timeout=90)
        if r.status_code in (429, 500, 502, 503, 504):
            time.sleep(2 ** i)
            continue
        break
    if r is None:
        raise RuntimeError("No AAII response")
    r.raise_for_status()
    if not r.content.startswith(bytes.fromhex("d0cf11e0a1b11ae1")):
        raise ValueError("AAII response is not a legacy XLS workbook")
    Path(path).write_bytes(r.content)
    actual = sha(path)
    if actual != EXPECTED_AAII_SHA:
        raise ValueError(f"AAII workbook snapshot changed: {actual}; require a separate version audit")
    return actual, r.headers.get("Content-Type")

def load_spy(path):
    actual = sha(path)
    if actual != EXPECTED_SPY_SHA:
        raise ValueError(f"SPY source hash mismatch: {actual}")
    d = pd.read_csv(path, parse_dates=["date"]).set_index("date").sort_index()
    if d.index.has_duplicates or d[["adj_close", "volume"]].isna().any().any():
        raise ValueError("SPY input has duplicate dates or missing values")
    if (d.adj_close <= 0).any() or (d.volume < 0).any():
        raise ValueError("SPY input has nonpositive prices or negative volume")
    if str(d.index.min().date()) != "2007-01-03" or str(d.index.max().date()) != "2026-12-14" or len(d) != 5019:
        raise ValueError("SPY panel dates/row count do not match the pinned audited snapshot")
    return d

def load_aaii(path):
    raw = pd.read_excel(path, sheet_name="SENTIMENT", header=3, engine="xlrd")
    date_col = "Date"
    if date_col not in raw.columns or not {"Bullish", "Neutral", "Bearish"}.issubset(raw.columns):
        raise ValueError(f"AAII sheet schema changed: {list(raw.columns)}")
    raw["report_date"] = pd.to_datetime(raw[date_col], errors="coerce").dt.normalize()
    raw = raw[raw.report_date.notna()].copy()
    for source, target in [("Bullish", "aaii_bullish"), ("Neutral", "aaii_neutral"), ("Bearish", "aaii_bearish")]:
        raw[target] = pd.to_numeric(raw[source], errors="coerce")
    raw = raw.sort_values("report_date")
    if raw.report_date.duplicated().any():
        raise ValueError("Duplicate AAII report dates")
    # Main test starts after the 2000 switch from mailed random sample to online member voting.
    c = raw.loc[raw.report_date >= pd.Timestamp("2000-01-01"),
                ["report_date", "aaii_bullish", "aaii_neutral", "aaii_bearish"]].copy()
    if c[["aaii_bullish", "aaii_neutral", "aaii_bearish"]].isna().any().any():
        raise ValueError("Missing sentiment percentages in post-2000 main sample")
    vals = c[["aaii_bullish", "aaii_neutral", "aaii_bearish"]]
    if (vals.lt(0).any().any() or vals.gt(1).any().any()):
        raise ValueError("AAII sentiment percentages outside [0,1]")
    if ((vals.sum(axis=1) - 1).abs() > 0.003).any():
        raise ValueError("AAII sentiment percentages do not sum to approximately 100%")
    # Build four-report changes with pre-2007 observations available as warm-up,
    # then limit the mapped panel to the SPY audited sample beginning in 2007.
    c["aaii_bullish_change4"] = c.aaii_bullish - c.aaii_bullish.shift(4)
    c["aaii_bearish_change4"] = c.aaii_bearish - c.aaii_bearish.shift(4)
    c = c.loc[c.report_date >= pd.Timestamp("2007-01-01")].copy()
    # Reported date is the release-date label. Use the next XNYS session strictly after it
    # to avoid assuming an exact intraday publication timestamp.
    cal = xcals.get_calendar("XNYS")
    sessions = cal.sessions_in_range(pd.Timestamp("2006-12-18"), pd.Timestamp("2026-12-31"))
    session_dates = pd.DatetimeIndex(sessions).tz_localize(None).normalize()
    available = []
    for dt in c.report_date:
        j = session_dates.searchsorted(dt, side="right")
        if j >= len(session_dates):
            raise ValueError("AAII availability date exceeds XNYS calendar")
        available.append(session_dates[j])
    c["available_date"] = available
    if c.available_date.duplicated().any():
        raise ValueError("Multiple AAII releases map to one availability session")
    return c, raw

def add_price_features(d):
    p = d.adj_close
    r = p.pct_change()
    d["spy_mom20"] = p / p.shift(20) - 1
    d["spy_vol20"] = r.rolling(20).std(ddof=1) * np.sqrt(252)
    d["spy_dist252_high"] = p / p.rolling(252).max() - 1
    d["spy_sma50_gap"] = p / p.rolling(50).mean() - 1
    a = p.to_numpy(float)
    n = len(d)
    dd20 = np.full(n, np.nan); dd60 = np.full(n, np.nan)
    ret20 = np.full(n, np.nan); ret60 = np.full(n, np.nan)
    for i in range(n - 60):
        dd20[i] = np.min(a[i+1:i+21]) / a[i] - 1
        dd60[i] = np.min(a[i+1:i+61]) / a[i] - 1
        ret20[i] = a[i+20] / a[i] - 1
        ret60[i] = a[i+60] / a[i] - 1
    d["fwd_min_dd20"] = dd20; d["fwd_min_dd60"] = dd60
    d["fwd_ret20"] = ret20; d["fwd_ret60"] = ret60
    d["event_dd5_20"] = (dd20 <= -0.05).astype(float)
    d["event_dd8_60"] = (dd60 <= -0.08).astype(float)
    d.loc[np.isnan(dd20), "event_dd5_20"] = np.nan
    d.loc[np.isnan(dd60), "event_dd8_60"] = np.nan
    return d.replace([np.inf, -np.inf], np.nan)

def score(train, test, features, target, name):
    model = make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=2000, solver="lbfgs"))
    model.fit(train[features], train[target].astype(int))
    prob = model.predict_proba(test[features])[:, 1]
    y = test[target].astype(int).to_numpy()
    cutoff = float(np.quantile(prob, 0.90))
    alert = prob >= cutoff
    tp = int((alert & (y == 1)).sum()); fp = int((alert & (y == 0)).sum())
    tn = int((~alert & (y == 0)).sum()); events = int(y.sum())
    base = float(y.mean())
    result = {
        "model": name, "target": target, "n": len(y), "events": events, "event_rate": base,
        "brier": float(brier_score_loss(y, prob)),
        "constant_rate_brier": float(brier_score_loss(y, np.full(len(y), base))),
        "auc": float(roc_auc_score(y, prob)) if len(np.unique(y)) == 2 else None,
        "top_decile_alerts": int(alert.sum()),
        "top_decile_event_rate_precision": float(tp / alert.sum()) if alert.any() else None,
        "top_decile_recall": float(tp / events) if events else None,
        "top_decile_false_positive_rate": float(fp / (fp + tn)) if fp + tn else None,
        "top_decile_threshold": cutoff,
        "top_decile_mean_min_dd20": float(test.fwd_min_dd20.to_numpy()[alert].mean()),
        "top_decile_mean_min_dd60": float(test.fwd_min_dd60.to_numpy()[alert].mean())
    }
    pred = pd.DataFrame({
        "date": test.index.strftime("%Y-%m-%d"), "target": target, "model": name,
        "probability": prob, "observed_event": y,
        "fwd_min_dd20": test.fwd_min_dd20.to_numpy(), "fwd_min_dd60": test.fwd_min_dd60.to_numpy(),
        "fwd_ret20": test.fwd_ret20.to_numpy(), "fwd_ret60": test.fwd_ret60.to_numpy()
    })
    return result, pred

def diagnostics(pred, test, target):
    rows = []
    month_last = ~test.index.to_period("M").duplicated(keep="last")
    month_dates = set(test.index[month_last].strftime("%Y-%m-%d"))
    for sample, lo, hi in [
        ("ALL_HOLDOUT", "2019-01-02", "2026-09-18"),
        ("MONTH_END", "2019-01-02", "2026-09-18"),
        ("2019-2022", "2019-01-02", "2022-12-31"),
        ("2023+", "2023-01-01", "2026-09-18")
    ]:
        for name, group0 in pred[pred.target.eq(target)].groupby("model"):
            group = group0.copy()
            if sample == "MONTH_END":
                group = group[group.date.isin(month_dates)]
            else:
                group = group[(group.date >= lo) & (group.date <= hi)]
            if len(group) < 20:
                continue
            y = group.observed_event.to_numpy(int); p = group.probability.to_numpy(float)
            rows.append({
                "sample": sample, "model": name, "target": target, "n": len(group),
                "events": int(y.sum()), "event_rate": float(y.mean()),
                "brier": float(brier_score_loss(y, p)),
                "auc": float(roc_auc_score(y, p)) if len(np.unique(y)) == 2 else None
            })
    return rows

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spy", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--xls", default=None)
    args = ap.parse_args()
    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
    xls = Path(args.xls) if args.xls else out / "sentiment.xls"
    if args.xls is None:
        aaii_sha, content_type = download_aaii(xls)
    else:
        aaii_sha = sha(xls); content_type = "provided local XLS"
        if aaii_sha != EXPECTED_AAII_SHA:
            raise ValueError(f"AAII workbook snapshot mismatch: {aaii_sha}")
    spy = load_spy(args.spy)
    cot, raw = load_aaii(xls)
    # Report-date gaps are disclosed. The 2021-01-13 missing week is documented by AAII
    # as a software error; carry forward the last published observation until the next release.
    daily = spy.join(cot.set_index("available_date")[SENTIMENT + ["report_date"]], how="left")
    daily[SENTIMENT] = daily[SENTIMENT].ffill()
    daily["aaii_report_date"] = daily.report_date.ffill()
    daily = daily.drop(columns=["report_date"])
    d = add_price_features(daily)
    d["aaii_age_calendar_days"] = pd.Series(d.index, index=d.index).sub(d.aaii_report_date).dt.days
    if (d.aaii_age_calendar_days.dropna() > 22).any():
        raise ValueError("AAII as-of age exceeds 22 days; unresolved reporting gap")
    needed = PRICE + SENTIMENT + ["event_dd5_20", "event_dd8_60", "fwd_min_dd20", "fwd_min_dd60", "fwd_ret20", "fwd_ret60"]
    d = d.dropna(subset=needed)
    train = d.loc[(d.index >= pd.Timestamp("2007-01-01")) & (d.index < TRAIN_END)].copy()
    test = d.loc[(d.index >= TEST_START) & (d.index <= TEST_END)].copy()
    if len(train) < 2000 or len(test) < 1000:
        raise ValueError(f"Insufficient matched sample: train={len(train)}, holdout={len(test)}")
    metrics=[]; predictions=[]; diag_rows=[]
    for target in ["event_dd5_20", "event_dd8_60"]:
        for name, features in [("PRICE_ONLY_MATCHED", PRICE), ("PRICE_PLUS_AAII", PRICE + SENTIMENT)]:
            m,p=score(train,test,features,target,name); metrics.append(m); predictions.append(p)
        diag_rows.extend(diagnostics(pd.concat(predictions[-2:],ignore_index=True),test,target))
    pred=pd.concat(predictions,ignore_index=True)
    calibration=[]
    for (target,model_name),group0 in pred.groupby(["target","model"]):
        group=group0.sort_values("probability").reset_index(drop=True).copy()
        group["probability_decile"]=pd.qcut(group.index+1,10,labels=False,duplicates="drop")+1
        for decile,bucket in group.groupby("probability_decile"):
            calibration.append({"target":target,"model":model_name,"probability_decile":int(decile),
                "n":len(bucket),"mean_predicted_probability":float(bucket.probability.mean()),
                "observed_event_rate":float(bucket.observed_event.mean())})
    pd.DataFrame(metrics).to_csv(out/"holdout_metrics.csv",index=False)
    pred.to_csv(out/"holdout_predictions.csv",index=False)
    pd.DataFrame(diag_rows).to_csv(out/"diagnostic_metrics.csv",index=False)
    pd.DataFrame(calibration).to_csv(out/"calibration_deciles.csv",index=False)
    cot.to_csv(out/"aaii_features_by_report.csv",index=False)
    daily_out=d.reset_index(names="date")
    daily_out[["date","aaii_report_date","aaii_age_calendar_days"]+PRICE+SENTIMENT+
              ["event_dd5_20","event_dd8_60","fwd_min_dd20","fwd_min_dd60"]].to_csv(
        out/"daily_aligned_features_and_labels.csv",index=False)
    report_dates=cot.report_date.sort_values()
    gaps=report_dates.diff().dt.days.dropna()
    raw_dates=raw.loc[raw.report_date.notna()].copy()
    raw_dates=raw_dates[raw_dates.report_date>=pd.Timestamp("2000-01-01")]
    manifest={
      "screen":"AAII weekly retail sentiment incremental warning screen",
      "sources":{"AAII_URL":AAII_URL,"AAII_xls_sha256":aaii_sha,"AAII_content_type":content_type,
                 "SPY_csv_sha256":sha(args.spy)},
      "AAII_sample":{"rows_used":len(cot),"first_report_date":str(cot.report_date.min().date()),
        "last_report_date":str(cot.report_date.max().date()),"weekday_counts":{str(k):int(v) for k,v in cot.report_date.dt.day_name().value_counts().items()},
        "gap_counts_calendar_days":{str(int(k)):int(v) for k,v in gaps.value_counts().sort_index().items()},
        "availability":"next XNYS session strictly after reported date; conservative one-session lag",
        "methodology_scope":"2000 onward only; AAII moved from mailed random sample to online voting in early 2000"},
      "features":SENTIMENT,
      "feature_definitions":"Bullish and bearish respondent shares; four-report absolute changes in each. Neutral omitted as redundant; workbook full-history averages/stddev fields ignored.",
      "sample":{"matched_train_start":str(train.index.min().date()),"matched_train_end":str(train.index.max().date()),
        "matched_train_n":len(train),"holdout_start":str(test.index.min().date()),
        "holdout_end":str(test.index.max().date()),"holdout_n":len(test)},
      "method":"Identical matched sample for PRICE_ONLY_MATCHED and PRICE_PLUS_AAII; StandardScaler fit on training only; L2 logistic regression C=1.0; fixed top-decile alert budget; no holdout tuning.",
      "targets":{"event_dd5_20":"minimum SPY adjusted close over next 20 sessions <= -5%",
                 "event_dd8_60":"minimum SPY adjusted close over next 60 sessions <= -8%"},
      "limitations":["Predictive screen only; not a portfolio backtest.",
        "AAII has no complete historical archive of intraday release timestamps; one-session lag after reported date is conservative.",
        "Survey changed from mailed random sample to online member voting around 2000; main test uses post-2000 data.",
        "AAII did not publish results for survey period ending 2021-01-13 due to a documented software error; no missing row was synthesized.",
        "Current historical workbook snapshot is not a formal point-in-time vintage archive.",
        "Overlapping forward labels mean adjacent daily observations are dependent.",
        "Daily as-of carry-forward retains only the latest actually published survey; no synthetic weekly observation is created."],
      "outputs":{}}
    for p in out.iterdir():
        if p.is_file() and p.name not in ("run_manifest.json","sentiment.xls"):
            manifest["outputs"][p.name]={"bytes":p.stat().st_size,"sha256":sha(p)}
    (out/"run_manifest.json").write_text(json.dumps(manifest,indent=2))
    print(pd.DataFrame(metrics).to_string(index=False))
    print(pd.DataFrame(diag_rows).to_string(index=False))
    print(json.dumps(manifest,indent=2))

if __name__=="__main__":
    main()
