#!/usr/bin/env python3
"""Descriptive event study of short-term SPY/XLU relative momentum."""
import argparse
import pandas as pd
from scipy.stats import mannwhitneyu

FEATURES = ["mom1", "mom2", "mom3"]

def summarize(events, controls, kind):
    rows = []
    for f in FEATURES:
        a, b = events[f].dropna(), controls[f].dropna()
        if kind == "exit":
            test = mannwhitneyu(a, b, alternative="less")
            auc = 1.0 - test.statistic / (len(a) * len(b))
            event_rate, control_rate = (a < 0).mean(), (b < 0).mean()
            pred = pd.concat([a, b]) < 0
        else:
            test = mannwhitneyu(a, b, alternative="greater")
            auc = test.statistic / (len(a) * len(b))
            event_rate, control_rate = (a > 0).mean(), (b > 0).mean()
            pred = pd.concat([a, b]) > 0
        y = [1] * len(a) + [0] * len(b)
        tp = sum(bool(p) and yy == 1 for p, yy in zip(pred, y))
        fp = sum(bool(p) and yy == 0 for p, yy in zip(pred, y))
        fn = sum((not bool(p)) and yy == 1 for p, yy in zip(pred, y))
        tn = sum((not bool(p)) and yy == 0 for p, yy in zip(pred, y))
        rows.append({
            "feature": f, "event_n": len(a), "control_n": len(b),
            "event_median": a.median(), "control_median": b.median(),
            "event_direction_rate": event_rate, "control_direction_rate": control_rate,
            "auc": auc, "precision": tp/(tp+fp) if tp+fp else None,
            "recall": tp/(tp+fn) if tp+fn else None,
            "false_positive_rate": fp/(fp+tn) if fp+tn else None,
            "unadjusted_mann_whitney_p": test.pvalue,
            "transition_type": "risk_on_to_defensive" if kind == "exit" else "defensive_to_risk_on"
        })
    return rows

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--cutoff", default="2026-11-30")
    ap.add_argument("--events-out", default="short_term_relative_momentum_events.csv")
    ap.add_argument("--metrics-out", default="short_term_relative_momentum_metrics.csv")
    args = ap.parse_args()
    df = pd.read_csv(args.input, parse_dates=["month"])
    required = {"month", "SPY_XLU_ratio", "base_risk_on"}
    if not required.issubset(df.columns):
        raise ValueError(f"Missing required columns: {sorted(required - set(df.columns))}")
    df = df[df.month <= pd.Timestamp(args.cutoff)].sort_values("month").copy()
    df["base_risk_on"] = pd.to_numeric(df["base_risk_on"], errors="coerce")
    for n in (1, 2, 3):
        df[f"mom{n}"] = df["SPY_XLU_ratio"].pct_change(n)
        df[f"pre_mom{n}"] = df[f"mom{n}"].shift(1)
    valid = df.dropna(subset=["base_risk_on"]).copy()
    valid["previous_state"] = valid.base_risk_on.shift(1)
    exits = valid[(valid.previous_state == 1) & (valid.base_risk_on == 0)].copy()
    entries = valid[(valid.previous_state == 0) & (valid.base_risk_on == 1)].copy()
    exit_controls = valid[(valid.previous_state == 1) & (valid.base_risk_on == 1)].copy()
    entry_controls = valid[(valid.previous_state == 0) & (valid.base_risk_on == 0)].copy()
    cols = ["pre_mom1", "pre_mom2", "pre_mom3"]
    rename = {"pre_mom1":"mom1", "pre_mom2":"mom2", "pre_mom3":"mom3"}
    exf = exits[["month"] + cols].rename(columns=rename)
    enf = entries[["month"] + cols].rename(columns=rename)
    exc = exit_controls[cols].rename(columns=rename)
    enc = entry_controls[cols].rename(columns=rename)
    rows = summarize(exf, exc, "exit") + summarize(enf, enc, "entry")
    pd.DataFrame(rows).to_csv(args.metrics_out, index=False)
    out = []
    for label, part in [("risk_on_to_defensive", exf), ("defensive_to_risk_on", enf)]:
        for _, r in part.iterrows():
            out.append({"transition_type":label, "signal_month":r.month,
                        "prior_month_1m_ratio_return":r.mom1,
                        "prior_month_2m_ratio_return":r.mom2,
                        "prior_month_3m_ratio_return":r.mom3})
    initial = valid[valid.previous_state.isna()]
    for _, r in initial.iterrows():
        out.append({"transition_type":"initial_assignment", "signal_month":r.month,
                    "prior_month_1m_ratio_return":r.pre_mom1,
                    "prior_month_2m_ratio_return":r.pre_mom2,
                    "prior_month_3m_ratio_return":r.pre_mom3})
    pd.DataFrame(out).sort_values("signal_month").to_csv(args.events_out, index=False)
    print(f"Exit events={len(exits)}, controls={len(exit_controls)}")
    print(f"Entry events={len(entries)}, controls={len(entry_controls)}")
    print(pd.DataFrame(rows).to_string(index=False))

if __name__ == "__main__":
    main()
