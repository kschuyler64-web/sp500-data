#!/usr/bin/env python3
"""Test whether pre-entry HYG/LQD 60-session relative strength separates A reversals."""
from pathlib import Path
import json
import numpy as np
import pandas as pd

out = Path("output")
ev = pd.read_csv(out / "hyg_lqd_event_level.csv", parse_dates=["event_date"])
ev = ev[ev.event_type.eq("entry_signal")].copy()

ledger = pd.read_csv("input/event_artifact/event_ledger.csv",
                     parse_dates=["signal_date", "execution_date"])
ledger = ledger[ledger.model.eq("A")].sort_values("signal_date")
panel = pd.read_csv("input/event_artifact/event_state_context_panel.csv",
                    parse_dates=["date"], low_memory=False)
dates = pd.DatetimeIndex(panel.date.dropna().sort_values().unique())

entries = ledger[ledger.event_type.eq("entry_signal")].copy()
entries["event_date"] = [
    dates[dates < d][-1] if (dates < d).any() else pd.NaT
    for d in entries.signal_date
]
rows = []
for r in entries.itertuples():
    later = ledger[(ledger.signal_date > r.signal_date) &
                   ledger.event_type.isin(["exit_signal", "monthly_risk_on_override"])]
    if later.empty:
        outcome, outcome_date, days = "unresolved", pd.NaT, np.nan
    else:
        nxt = later.iloc[0]
        outcome = "reversal" if nxt.event_type == "exit_signal" else "monthly_override"
        outcome_date = nxt.signal_date
        days = (outcome_date - r.signal_date).days
    rows.append({
        "event_date": r.event_date,
        "signal_date": r.signal_date,
        "outcome": outcome,
        "outcome_date": outcome_date,
        "calendar_days_to_outcome": days,
    })

outcomes = pd.DataFrame(rows)
d = ev.merge(outcomes, on="event_date", how="left", validate="one_to_one")
d["credit60_negative"] = d.event_rel60 < 0
d["credit60_group"] = np.where(d.credit60_negative, "negative", "nonnegative")
d.to_csv(out / "hyg_lqd_early_entry_outcomes.csv", index=False)

summary = []
for group, g in d.groupby("credit60_group"):
    summary.append({
        "credit60_group": group,
        "events": int(len(g)),
        "reversals": int(g.outcome.eq("reversal").sum()),
        "monthly_overrides": int(g.outcome.eq("monthly_override").sum()),
        "unresolved": int(g.outcome.eq("unresolved").sum()),
        "reversal_rate": float(g.outcome.eq("reversal").mean()),
        "median_calendar_days_to_outcome": float(g.calendar_days_to_outcome.median()),
        "median_event_rel60": float(g.event_rel60.median()),
        "median_paired_delta_rel60": float(g.delta_rel60.median()),
    })
pd.DataFrame(summary).to_csv(out / "hyg_lqd_early_entry_outcome_summary.csv", index=False)
meta = {
    "predictor": "HYG/LQD 60-session relative total return at last completed close before entry signal",
    "fixed_split": "negative vs nonnegative; no threshold optimization",
    "outcome": "first subsequent Candidate A exit_signal (reversal) or monthly_risk_on_override",
    "events": int(len(d)),
    "limitations": [
        "Small sample; outcome categories are strategy state-machine events, not a randomized treatment.",
        "Monthly override is treated as no reversal before the strategy returned to full risk-on.",
        "This is an outcome diagnostic, not a portfolio simulation.",
    ],
}
(out / "hyg_lqd_early_entry_outcome_metadata.json").write_text(json.dumps(meta, indent=2))
print(json.dumps(meta, indent=2))
print(pd.DataFrame(summary).to_string(index=False))
