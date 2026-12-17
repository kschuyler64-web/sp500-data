#!/usr/bin/env python3
"""Preregistered incremental predictive screen for CFTC TFF E-mini S&P positioning."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
import numpy as np
import pandas as pd
import exchange_calendars as xcals
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, brier_score_loss

PRICE = ["spy_mom20", "spy_vol20", "spy_dist252_high", "spy_sma50_gap"]
COT = ["lm_net_oi", "am_net_oi", "lm_net_oi_change4", "am_net_oi_change4"]
TRAIN_END = pd.Timestamp("2018-10-01")
TEST_START = pd.Timestamp("2019-01-02")
TEST_END = pd.Timestamp("2026-09-18")
EXPECTED_SPY_SHA = "7d3e87cdf7b94478e58737252c63c81740bed7a8792df8cd5a1f4a174c0537f6"
EXPECTED_COT_SHA = "16e345c42c7dc74f33e9cf97bf04ba784ad7ab00e4674bb5604891e7005715a0"

def sha(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for b in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(b)
    return h.hexdigest()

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

def load_cot(path):
    actual = sha(path)
    if actual != EXPECTED_COT_SHA:
        raise ValueError(f"CFTC normalized source hash mismatch: {actual}")
    c = pd.read_csv(path)
    c["report_date"] = pd.to_datetime(c.report_date).dt.normalize()
    for k in ["open_interest", "am_long", "am_short", "lm_long", "lm_short"]:
        c[k] = pd.to_numeric(c[k], errors="coerce")
    if c.report_date.duplicated().any():
        raise ValueError("Duplicate CFTC report dates")
    if not c.contract_code.eq("13874A").all() or not c.contract_name.eq("E-MINI S&P 500").all():
        raise ValueError("CFTC contract identity mismatch")
    if c[["open_interest", "am_long", "am_short", "lm_long", "lm_short"]].isna().any().any():
        raise ValueError("Missing required CFTC values")
    if (c.open_interest <= 0).any() or (c[["am_long", "am_short", "lm_long", "lm_short"]] < 0).any().any():
        raise ValueError("Invalid CFTC positions/open interest")
    c = c.sort_values("report_date").copy()
    c["lm_net_oi"] = (c.lm_long - c.lm_short) / c.open_interest
    c["am_net_oi"] = (c.am_long - c.am_short) / c.open_interest
    c["lm_net_oi_change4"] = c.lm_net_oi - c.lm_net_oi.shift(4)
    c["am_net_oi_change4"] = c.am_net_oi - c.am_net_oi.shift(4)
    c["knowledge_date"] = c.report_date + pd.Timedelta(days=7)
    cal = xcals.get_calendar("XNYS")
    sessions = cal.sessions_in_range(pd.Timestamp("2010-07-01"), pd.Timestamp("2026-12-31"))
    session_dates = pd.DatetimeIndex(sessions).tz_localize(None).normalize()
    available = []
    for dt in c.knowledge_date:
        j = session_dates.searchsorted(dt, side="left")
        if j >= len(session_dates):
            raise ValueError("CFTC availability date exceeds XNYS calendar")
        available.append(session_dates[j])
    c["available_date"] = available
    if c.available_date.duplicated().any():
        raise ValueError("Multiple CFTC reports map to one availability session")
    return c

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
    tp = int((alert & (y == 1)).sum())
    fp = int((alert & (y == 0)).sum())
    tn = int((~alert & (y == 0)).sum())
    events = int(y.sum())
    base = float(y.mean())
    brier = float(brier_score_loss(y, prob))
    result = {
        "model": name, "target": target, "n": len(y), "events": events,
        "event_rate": base, "brier": brier,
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
        "fwd_min_dd20": test.fwd_min_dd20.to_numpy(),
        "fwd_min_dd60": test.fwd_min_dd60.to_numpy(),
        "fwd_ret20": test.fwd_ret20.to_numpy(),
        "fwd_ret60": test.fwd_ret60.to_numpy()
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
            y = group.observed_event.to_numpy(int)
            p = group.probability.to_numpy(float)
            rows.append({
                "sample": sample, "model": name, "target": target,
                "n": len(group), "events": int(y.sum()), "event_rate": float(y.mean()),
                "brier": float(brier_score_loss(y, p)),
                "auc": float(roc_auc_score(y, p)) if len(np.unique(y)) == 2 else None
            })
    return rows

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spy", required=True); ap.add_argument("--cot", required=True); ap.add_argument("--out", required=True)
    args = ap.parse_args()
    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
    spy = load_spy(args.spy)
    cot = load_cot(args.cot)
    daily = spy.join(cot.set_index("available_date")[COT + ["report_date"]], how="left")
    # As-of carry-forward is the correct weekly release convention; no missing source rows are synthesized.
    daily[COT] = daily[COT].ffill()
    daily["cot_report_date"] = daily.report_date.ffill()
    daily = daily.drop(columns=["report_date"])
    d = add_price_features(daily)
    d["cot_age_calendar_days"] = pd.Series(d.index, index=d.index).sub(d.cot_report_date).dt.days
    if (d.cot_age_calendar_days.dropna() > 22).any():
        raise ValueError("COT as-of age exceeds 22 days; unresolved reporting gap")
    needed = PRICE + COT + ["event_dd5_20", "event_dd8_60", "fwd_min_dd20", "fwd_min_dd60", "fwd_ret20", "fwd_ret60"]
    d = d.dropna(subset=needed)
    train = d.loc[(d.index >= pd.Timestamp("2007-01-01")) & (d.index < TRAIN_END)].copy()
    test = d.loc[(d.index >= TEST_START) & (d.index <= TEST_END)].copy()
    if len(train) < 1500 or len(test) < 1000:
        raise ValueError(f"Insufficient matched sample: train={len(train)}, holdout={len(test)}")
    metrics = []; predictions = []; diagnostics_rows = []
    for target in ["event_dd5_20", "event_dd8_60"]:
        for name, features in [
            ("PRICE_ONLY_MATCHED", PRICE),
            ("PRICE_PLUS_COT", PRICE + COT)
        ]:
            m, p = score(train, test, features, target, name)
            metrics.append(m); predictions.append(p)
        diagnostics_rows.extend(diagnostics(pd.concat(predictions[-2:], ignore_index=True), test, target))
    pred = pd.concat(predictions, ignore_index=True)
    calibration_rows = []
    for (target, model_name), group0 in pred.groupby(["target", "model"]):
        group = group0.sort_values("probability").reset_index(drop=True).copy()
        group["probability_decile"] = pd.qcut(
            group.index + 1, 10, labels=False, duplicates="drop"
        ) + 1
        for decile, bucket in group.groupby("probability_decile"):
            calibration_rows.append({
                "target": target, "model": model_name,
                "probability_decile": int(decile), "n": len(bucket),
                "mean_predicted_probability": float(bucket.probability.mean()),
                "observed_event_rate": float(bucket.observed_event.mean())
            })
    pd.DataFrame(metrics).to_csv(out / "holdout_metrics.csv", index=False)
    pred.to_csv(out / "holdout_predictions.csv", index=False)
    pd.DataFrame(diagnostics_rows).to_csv(out / "diagnostic_metrics.csv", index=False)
    pd.DataFrame(calibration_rows).to_csv(out / "calibration_deciles.csv", index=False)
    cot.to_csv(out / "cftc_tff_features_by_report.csv", index=False)
    daily_out = d.reset_index(names="date")
    daily_out[["date", "cot_report_date", "cot_age_calendar_days"] + PRICE + COT +
              ["event_dd5_20", "event_dd8_60", "fwd_min_dd20", "fwd_min_dd60"]].to_csv(
        out / "daily_aligned_features_and_labels.csv", index=False)
    manifest = {
        "screen": "CFTC TFF leveraged-money and asset-manager positioning incremental warning screen",
        "cftc_dataset": "CFTC TFF Futures Only gpe5-46if",
        "contract": "E-MINI S&P 500 / 13874A",
        "inputs": {"spy_csv_sha256": sha(args.spy), "cftc_normalized_csv_sha256": sha(args.cot)},
        "cftc_sample": {
            "reports": len(cot), "first_report": str(cot.report_date.min().date()),
            "last_report": str(cot.report_date.max().date()),
            "first_available_session": str(cot.available_date.min().date()),
            "last_available_session": str(cot.available_date.max().date()),
            "availability": "report date + 7 calendar days; next XNYS session on or after knowledge date"
        },
        "features": COT,
        "net_position": "long minus short divided by total open interest; 4-report change is absolute change in net/OI ratio",
        "sample": {
            "matched_train_start": str(train.index.min().date()), "matched_train_end": str(train.index.max().date()),
            "matched_train_n": len(train), "holdout_start": str(test.index.min().date()),
            "holdout_end": str(test.index.max().date()), "holdout_n": len(test)
        },
        "method": "Identical COT-ready matched sample for PRICE_ONLY_MATCHED and PRICE_PLUS_COT; StandardScaler fitted on training only; L2 logistic regression C=1.0; fixed top-decile alert budget; no holdout tuning.",
        "targets": {
            "event_dd5_20": "minimum SPY adjusted close over next 20 sessions <= -5%",
            "event_dd8_60": "minimum SPY adjusted close over next 60 sessions <= -8%"
        },
        "limitations": [
            "Predictive screen only; not a portfolio backtest.",
            "CFTC historical publication dates are not fully archived; report date + 7 days is a fixed conservative availability proxy.",
            "Weekly-to-semiweekly transition excluded from this weekly sample.",
            "TFF categories are imperfect trader classifications, not pure hedge-fund or institutional intent.",
            "Overlapping forward labels make adjacent daily observations dependent.",
            "Daily as-of carry-forward retains the last actually published report; no missing source rows were synthesized."
        ],
        "outputs": {}
    }
    for p in out.iterdir():
        if p.is_file() and p.name != "run_manifest.json":
            manifest["outputs"][p.name] = {"bytes": p.stat().st_size, "sha256": sha(p)}
    (out / "run_manifest.json").write_text(json.dumps(manifest, indent=2))
    print(pd.DataFrame(metrics).to_string(index=False))
    print(pd.DataFrame(diagnostics_rows).to_string(index=False))
    print(json.dumps(manifest, indent=2))

if __name__ == "__main__":
    main()
