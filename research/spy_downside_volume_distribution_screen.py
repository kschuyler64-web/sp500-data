#!/usr/bin/env python3
"""SPY downside-volume distribution-day incremental warning screen."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
import duckdb
import numpy as np
import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, brier_score_loss

START = "2007-01-01"
END = "2026-12-14"
TRAIN_END = "2018-10-01"
TEST_START = "2019-01-01"
PRICE = ["spy_mom20", "spy_vol20", "spy_dist252_high", "spy_sma50_gap"]
VOLUME = ["distribution_days_20", "distribution_days_63", "distribution_volume_share_20"]

def sha256(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for b in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(b)
    return h.hexdigest()

def load_spy(path):
    con = duckdb.connect()
    p = Path(path).resolve().as_posix().replace("'", "''")
    src = con.execute(f"""
      SELECT source FROM read_parquet('{p}') WHERE upper(ticker)='SPY'
      GROUP BY source ORDER BY count(*) DESC, source LIMIT 1
    """).fetchone()[0]
    d = con.execute(f"""
      SELECT CAST(date AS DATE) date, CAST(adj_close AS DOUBLE) adj_close,
             CAST(volume AS DOUBLE) volume
      FROM read_parquet('{p}')
      WHERE upper(ticker)='SPY' AND source={src!r}
      ORDER BY date
    """).df()
    con.close()
    d["date"] = pd.to_datetime(d.date)
    if d.date.duplicated().any():
        raise ValueError("Duplicate SPY dates")
    d = d.set_index("date").sort_index().loc[START:END]
    if d.empty or d[["adj_close", "volume"]].isna().any().any():
        raise ValueError("Missing SPY adjusted-close or volume values")
    if (d.adj_close <= 0).any() or (d.volume < 0).any():
        raise ValueError("Nonpositive adjusted close or negative volume")
    if len(d) < 4000:
        raise ValueError(f"Unexpectedly short SPY history: {len(d)}")
    return d, str(src)

def build_features(d):
    x = d.copy()
    p, v = x.adj_close, x.volume
    ret = p.pct_change()
    higher_volume = v > v.shift(1)
    # A distribution day is fixed ex ante: SPY falls at least 0.20% on
    # volume greater than the preceding session. Signal is known after close.
    dist = ((ret <= -0.002) & higher_volume).astype(float)
    x["distribution_days_20"] = dist.rolling(20, min_periods=20).sum()
    x["distribution_days_63"] = dist.rolling(63, min_periods=63).sum()
    dist_volume = v.where(dist.eq(1), 0.0)
    x["distribution_volume_share_20"] = (
        dist_volume.rolling(20, min_periods=20).sum()
        / v.rolling(20, min_periods=20).sum()
    )
    x["spy_mom20"] = p / p.shift(20) - 1
    x["spy_vol20"] = ret.rolling(20).std(ddof=1) * np.sqrt(252)
    x["spy_dist252_high"] = p / p.rolling(252).max() - 1
    x["spy_sma50_gap"] = p / p.rolling(50).mean() - 1

    a = p.to_numpy(float)
    n = len(x)
    dd20 = np.full(n, np.nan); dd60 = np.full(n, np.nan)
    r20 = np.full(n, np.nan); r60 = np.full(n, np.nan)
    for i in range(n - 60):
        dd20[i] = np.min(a[i+1:i+21]) / a[i] - 1
        dd60[i] = np.min(a[i+1:i+61]) / a[i] - 1
        r20[i] = a[i+20] / a[i] - 1
        r60[i] = a[i+60] / a[i] - 1
    x["fwd_min_dd20"] = dd20; x["fwd_min_dd60"] = dd60
    x["fwd_ret20"] = r20; x["fwd_ret60"] = r60
    x["event_dd5_20"] = (dd20 <= -0.05).astype(float)
    x["event_dd8_60"] = (dd60 <= -0.08).astype(float)
    x.loc[np.isnan(dd20), "event_dd5_20"] = np.nan
    x.loc[np.isnan(dd60), "event_dd8_60"] = np.nan
    return x.replace([np.inf, -np.inf], np.nan)

def evaluate(train, test, features, target, name):
    model = make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=2000))
    model.fit(train[features], train[target].astype(int))
    prob = model.predict_proba(test[features])[:, 1]
    y = test[target].astype(int).to_numpy()
    rate = float(y.mean())
    brier = float(brier_score_loss(y, prob))
    constant = float(brier_score_loss(y, np.full(len(y), rate)))
    auc = float(roc_auc_score(y, prob)) if len(np.unique(y)) == 2 else float("nan")
    alert = prob >= np.quantile(prob, 0.90)
    top = test.loc[alert]
    return {
        "model": name, "target": target, "n": len(y), "events": int(y.sum()),
        "event_rate": rate, "brier": brier, "constant_rate_brier": constant,
        "brier_skill_vs_constant": 1 - brier / constant if constant else None,
        "auc": auc, "top_decile_alerts": int(alert.sum()),
        "top_decile_event_rate": float(y[alert].mean()) if alert.any() else None,
        "top_decile_recall": float(y[alert].sum() / y.sum()) if y.sum() else None,
        "top_decile_mean_min_dd20": float(top.fwd_min_dd20.mean()),
        "top_decile_mean_min_dd60": float(top.fwd_min_dd60.mean()),
        "top_decile_mean_fwd_ret20": float(top.fwd_ret20.mean()),
        "top_decile_mean_fwd_ret60": float(top.fwd_ret60.mean())
    }, pd.DataFrame({
        "date": test.index.strftime("%Y-%m-%d"), "model": name, "target": target,
        "probability": prob, "observed_event": y,
        "fwd_min_dd20": test.fwd_min_dd20.to_numpy(),
        "fwd_min_dd60": test.fwd_min_dd60.to_numpy(),
        "fwd_ret20": test.fwd_ret20.to_numpy(),
        "fwd_ret60": test.fwd_ret60.to_numpy()
    })

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--parquet", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
    spy, source = load_spy(args.parquet)
    raw = spy.copy()
    raw.to_csv(out / "spy_adjusted_close_and_volume_input.csv", index_label="date")
    d = build_features(spy)
    needed = PRICE + VOLUME + ["event_dd5_20", "event_dd8_60",
        "fwd_min_dd20", "fwd_min_dd60", "fwd_ret20", "fwd_ret60"]
    d = d.dropna(subset=needed)
    train = d.loc[(d.index >= pd.Timestamp(START)) &
                  (d.index < pd.Timestamp(TRAIN_END))].copy()
    test = d.loc[(d.index >= pd.Timestamp(TEST_START)) &
                 (d.index <= pd.Timestamp("2026-09-18"))].copy()
    if len(train) < 1500 or len(test) < 1000:
        raise ValueError(f"Insufficient train/test rows: {len(train)}/{len(test)}")
    metrics, predictions = [], []
    for target in ["event_dd5_20", "event_dd8_60"]:
        for name, features in [
            ("PRICE_ONLY", PRICE),
            ("VOLUME_ONLY", VOLUME),
            ("PRICE_PLUS_VOLUME", PRICE + VOLUME)
        ]:
            m, p = evaluate(train, test, features, target, name)
            metrics.append(m); predictions.append(p)
    pd.DataFrame(metrics).to_csv(out / "holdout_metrics.csv", index=False)
    pred = pd.concat(predictions, ignore_index=True)
    pred.to_csv(out / "holdout_predictions.csv", index=False)

    # Month-end and subperiod checks use the same fitted daily predictions;
    # no refitting, threshold search, or parameter tuning.
    month_mask = ~test.index.to_period("M").duplicated(keep="last")
    month_rows = []
    for target in ["event_dd5_20", "event_dd8_60"]:
        for sample, frame in [
            ("ALL_HOLDOUT", pred[pred.target.eq(target)]),
            ("MONTH_END", pred[(pred.target.eq(target)) &
                pred.date.isin(test.index[month_mask].strftime("%Y-%m-%d"))])
        ]:
            for name, g in frame.groupby("model"):
                y = g.observed_event.to_numpy(int); pr = g.probability.to_numpy(float)
                if len(y) < 30 or len(np.unique(y)) < 2: continue
                rate = float(y.mean()); b = float(brier_score_loss(y, pr))
                month_rows.append({"sample": sample, "model": name, "target": target,
                    "n": len(y), "events": int(y.sum()), "event_rate": rate,
                    "brier": b, "constant_rate_brier": float(brier_score_loss(y, np.full(len(y), rate))),
                    "auc": float(roc_auc_score(y, pr))})
    pd.DataFrame(month_rows).to_csv(out / "diagnostic_metrics.csv", index=False)

    subperiod_rows = []
    for period, lo, hi in [
        ("2019-2022", "2019-01-01", "2022-12-31"),
        ("2023-2026", "2023-01-01", "2026-09-18")
    ]:
        for target in ["event_dd5_20", "event_dd8_60"]:
            frame = pred[(pred.target.eq(target)) & (pred.date >= lo) & (pred.date <= hi)]
            for name, g in frame.groupby("model"):
                y = g.observed_event.to_numpy(int); pr = g.probability.to_numpy(float)
                if len(y) < 30 or len(np.unique(y)) < 2: continue
                subperiod_rows.append({"period": period, "model": name, "target": target,
                    "n": len(y), "events": int(y.sum()), "auc": float(roc_auc_score(y, pr)),
                    "brier": float(brier_score_loss(y, pr))})
    pd.DataFrame(subperiod_rows).to_csv(out / "subperiod_metrics.csv", index=False)

    manifest = {
        "screen": "SPY downside-volume distribution-day incremental warning screen",
        "price_source": source, "price_input_sha256": sha256(args.parquet),
        "raw_spy_panel_sha256": sha256(out / "spy_adjusted_close_and_volume_input.csv"),
        "sample": {"train_start": str(train.index.min().date()),
            "train_end": str(train.index.max().date()), "train_n": len(train),
            "holdout_start": str(test.index.min().date()),
            "holdout_end": str(test.index.max().date()), "holdout_n": len(test)},
        "distribution_day_definition": "SPY adjusted-close return <= -0.20% and raw volume greater than prior session volume; known after close",
        "volume_features": VOLUME, "price_features": PRICE,
        "targets": {"event_dd5_20": "minimum SPY adjusted close over next 20 sessions <= -5%",
            "event_dd8_60": "minimum SPY adjusted close over next 60 sessions <= -8%"},
        "method": "Train before 2018-10-01; 2019+ chronological holdout; forward labels begin next session; standardized L2 logistic regression C=1; fixed top-decile alert budget; month-end and subperiod diagnostics use same fitted models.",
        "limitations": ["Predictive screen only; not a portfolio backtest.",
            "SPY volume is a single-ETF activity proxy, not full-market up/down volume breadth.",
            "Adjusted-close history may be revised; raw volume is from the pinned Parquet snapshot.",
            "No allocation or candidate rules are changed."],
        "outputs": {p.name: {"bytes": p.stat().st_size, "sha256": sha256(p)}
            for p in out.iterdir() if p.is_file() and p.name != "run_manifest.json"}
    }
    (out / "run_manifest.json").write_text(json.dumps(manifest, indent=2))
    print(pd.DataFrame(metrics).to_string(index=False))
    print(pd.DataFrame(month_rows).to_string(index=False))
    print(pd.DataFrame(subperiod_rows).to_string(index=False))
    print(json.dumps(manifest, indent=2))

if __name__ == "__main__":
    main()
