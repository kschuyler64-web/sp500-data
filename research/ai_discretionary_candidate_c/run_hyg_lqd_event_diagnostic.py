#!/usr/bin/env python3
"""Descriptive HYG/LQD feature study on frozen A/B event/control dates."""
from pathlib import Path
import json
import numpy as np
import pandas as pd

ROOT = Path(".")
PX = pd.read_csv("input/daily_adjclose.csv", parse_dates=["Date"]).set_index("Date").sort_index()
ART = Path("input/event_artifact")
EVENTS = pd.read_csv(ART / "event_ledger.csv", parse_dates=["signal_date", "execution_date"])
CONTROLS = pd.read_csv(ART / "state_matched_control_dates.csv",
                       parse_dates=["signal_date", "event_panel_date", "control_date"])

for c in ["HYG", "LQD"]:
    PX[c] = pd.to_numeric(PX[c], errors="coerce")
PX = PX.dropna(subset=["HYG", "LQD"]).copy()
PX = PX[(PX.HYG > 0) & (PX.LQD > 0)]
PX["ratio"] = PX.HYG / PX.LQD
PX["rel20"] = PX.ratio.pct_change(20)
PX["rel60"] = PX.ratio.pct_change(60)
PX["ratio_dd20"] = PX.ratio / PX.ratio.rolling(20, min_periods=20).max() - 1
PX["rel20_prev"] = PX.ratio.pct_change(20).shift(20)
PX["rel20_accel"] = PX.rel20 - PX.rel20_prev

# Limit to event IDs that have matched controls; the signal-time panel date is
# the last completed market close before next-session execution.
keep_a = ["entry_signal", "exit_signal", "monthly_defensive", "monthly_risk_on",
          "monthly_risk_on_override"]
keep_b = ["QQQ_leadership_entry", "QQQ_leadership_exit", "B_monthly_risk_on_QQQ"]
ledger = EVENTS[((EVENTS.model == "A") & EVENTS.event_type.isin(keep_a)) |
                ((EVENTS.model == "B") & EVENTS.event_type.isin(keep_b))].copy()
event_rows = []
for eid, grp in CONTROLS.groupby("event_id"):
    first = grp.iloc[0]
    hit = ledger[(ledger.model == first.model) &
                 (ledger.event_type == first.event_type) &
                 (ledger.signal_date == first.signal_date)]
    if hit.empty:
        continue
    d = first.event_panel_date
    if d not in PX.index:
        continue
    ev = PX.loc[d]
    ctrl_dates = sorted(set(grp.control_date))
    ctrl_dates = [x for x in ctrl_dates if x in PX.index]
    if not ctrl_dates:
        continue
    cf = PX.loc[ctrl_dates]
    row = {"event_id": int(eid), "model": first.model, "event_type": first.event_type,
           "event_date": d.strftime("%Y-%m-%d"), "n_controls": len(cf)}
    for feature in ["rel20", "rel60", "ratio_dd20", "rel20_accel"]:
        row[f"event_{feature}"] = float(ev[feature]) if pd.notna(ev[feature]) else np.nan
        row[f"control_median_{feature}"] = float(cf[feature].median()) if cf[feature].notna().any() else np.nan
        row[f"delta_{feature}"] = row[f"event_{feature}"] - row[f"control_median_{feature}"]
    event_rows.append(row)

D = pd.DataFrame(event_rows)
if D.empty:
    raise SystemExit("No events with complete HYG/LQD feature coverage and matched controls.")

# Expected direction is preregistered: risk-on/entry should have stronger credit
# relative strength; defensive/exit should have weaker relative strength.
def expected_sign(t):
    if t in ["entry_signal", "monthly_risk_on", "monthly_risk_on_override"]:
        return 1
    if t in ["exit_signal", "monthly_defensive"]:
        return -1
    return 0

summary = []
for typ, g in D.groupby("event_type"):
    sign = expected_sign(typ)
    item = {"event_type": typ, "events_with_controls": int(len(g)),
            "median_controls_per_event": float(g.n_controls.median())}
    for f in ["rel20", "rel60", "ratio_dd20", "rel20_accel"]:
        delta = g[f"delta_{f}"].dropna()
        item[f"median_event_{f}"] = float(g[f"event_{f}"].median())
        item[f"median_control_{f}"] = float(g[f"control_median_{f}"].median())
        item[f"median_paired_delta_{f}"] = float(delta.median()) if len(delta) else None
        item[f"events_expected_direction_{f}"] = (
            float((np.sign(delta) == sign).mean()) if len(delta) and sign else None
        )
    summary.append(item)

# Leave-one-era-out descriptive sensitivity for primary 20/60 relative return.
D["era"] = pd.cut(pd.to_datetime(D.event_date).dt.year,
                  bins=[2006, 2009, 2013, 2019, 2021, 2022, 2026],
                  labels=["2007-09", "2010-13", "2014-19", "2020-21", "2022", "2023-26"])
era = D.groupby(["event_type", "era"], observed=False).agg(
    events=("event_id", "count"),
    median_delta_rel20=("delta_rel20", "median"),
    median_delta_rel60=("delta_rel60", "median")
).reset_index()

out = Path("output")
out.mkdir(exist_ok=True)
D.to_csv(out / "hyg_lqd_event_level.csv", index=False)
pd.DataFrame(summary).to_csv(out / "hyg_lqd_event_summary.csv", index=False)
era.to_csv(out / "hyg_lqd_era_sensitivity.csv", index=False)
meta = {
    "source": "https://raw.githubusercontent.com/manisahni/marketdata/main/daily_adjclose.csv",
    "source_basis": "yfinance auto_adjust=True; dividend/split adjusted closes; source README claims weekly refresh",
    "source_rows": int(len(PX)),
    "common_start": PX.index.min().strftime("%Y-%m-%d"),
    "common_end": PX.index.max().strftime("%Y-%m-%d"),
    "events_with_controls": int(len(D)),
    "event_types": sorted(D.event_type.unique().tolist()),
    "limitations": [
        "Descriptive event/control diagnostic only; not a portfolio backtest.",
        "Matched controls are inherited from the frozen event-study artifact.",
        "No independent vendor-level adjusted-price validation yet.",
        "No next-session open prices in the HYG/LQD source.",
        "Events with no HYG/LQD-covered matched control are excluded."
    ]
}
(out / "hyg_lqd_diagnostic_metadata.json").write_text(json.dumps(meta, indent=2))
print(json.dumps(meta, indent=2))
print(pd.DataFrame(summary).to_string(index=False))
