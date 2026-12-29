#!/usr/bin/env python3
"""Build point-in-time KCFSI/NFCI features for the settled A/B event ledger.

Inputs:
  output/event_ledger.csv
  output/state_matched_control_dates.csv
  input/alfred_realtime/KCFSI.txt
  input/alfred_realtime/NFCI.txt
  input/alfred_realtime/DRTSCILM.txt
  input/alfred_realtime/DRTSCIS.txt

The ALFRED files must be exported as "Observations by Real-Time Period".
Expected columns are observation_date, value, realtime_start_date,
realtime_end_date. A blank / "." / #NA realtime_end_date means the
vintage remains current.

This script does NOT change Candidate A or B. It creates diagnostic features
only. Publication-date comparisons are deliberately conservative: a vintage
must have a realtime_start_date strictly before the decision date. This avoids
assuming an unknown intraday publication time on the same calendar date.
"""
from pathlib import Path
import re
import numpy as np
import pandas as pd

ROOT = Path(".")
OUT = ROOT / "output"
ALFRED = ROOT / "input" / "alfred_realtime"
OUT.mkdir(exist_ok=True, parents=True)

LEDGER = OUT / "event_ledger.csv"
MATCHED = OUT / "state_matched_control_dates.csv"
SERIES = {
    "KCFSI": ALFRED / "KCFSI.txt",
    "NFCI": ALFRED / "NFCI.txt",
    "DRTSCILM": ALFRED / "DRTSCILM.txt",
    "DRTSCIS": ALFRED / "DRTSCIS.txt",
}

def read_alfred(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(
            f"Missing {path}. Export ALFRED 'Observations by Real-Time Period' "
            "as zipped tab-delimited text, unzip it, and place the data file here."
        )
    # ALFRED text export is tab-delimited; tolerate comma-delimited CSV too.
    raw = pd.read_csv(path, sep=None, engine="python", comment="#", dtype=str)
    raw.columns = [re.sub(r"[^a-z0-9]+", "_", c.strip().lower()).strip("_")
                   for c in raw.columns]
    aliases = {
        "observation_date": ["observation_date", "date"],
        "value": ["value"],
        "realtime_start_date": ["realtime_start_date", "realtime_start"],
        "realtime_end_date": ["realtime_end_date", "realtime_end"],
    }
    rename = {}
    for target, options in aliases.items():
        found = next((c for c in options if c in raw.columns), None)
        if found is None:
            raise ValueError(f"{path}: missing {target}; columns={list(raw.columns)}")
        rename[found] = target
    df = raw.rename(columns=rename)[list(aliases)]
    for c in ["observation_date", "realtime_start_date", "realtime_end_date"]:
        df[c] = pd.to_datetime(df[c].replace({".": pd.NA, "#NA": pd.NA, "": pd.NA}),
                               errors="coerce")
    df["value"] = pd.to_numeric(df["value"].replace({".": pd.NA, "#NA": pd.NA, "": pd.NA}),
                                errors="coerce")
    df = df.dropna(subset=["observation_date", "realtime_start_date", "value"])
    df = df.sort_values(["observation_date", "realtime_start_date"])
    return df

def asof_vintage(df: pd.DataFrame, cutoff: pd.Timestamp) -> pd.DataFrame:
    # Conservative strict inequality avoids same-day release-time assumptions.
    eligible = df[df.realtime_start_date < cutoff].copy()
    eligible = eligible[
        eligible.realtime_end_date.isna() | (eligible.realtime_end_date >= cutoff)
    ]
    eligible = eligible[eligible.observation_date <= cutoff]
    if eligible.empty:
        return eligible
    # Exactly one latest version should be active per observation date.
    eligible = eligible.sort_values(["observation_date", "realtime_start_date"])
    return eligible.drop_duplicates("observation_date", keep="last").sort_values("observation_date")

def features_for(series: str, df: pd.DataFrame, cutoff: pd.Timestamp) -> dict:
    v = asof_vintage(df, cutoff)
    if v.empty:
        if series == "KCFSI":
            horizons = ["change_1m", "change_3m", "change_6m"]
        elif series == "NFCI":
            horizons = ["change_4w", "change_13w", "change_26w"]
        else:
            horizons = ["change_1q", "change_4q"]
        keys = ["value", "obs_date", *horizons, "observation_age_days", "available"]
        return {f"{series}_{k}": np.nan for k in keys}
    vals = v.set_index("observation_date")["value"].sort_index()
    latest_date = vals.index[-1]
    latest = float(vals.iloc[-1])
    # Monthly KCFSI uses 1/3/6 observation lags; weekly NFCI uses 4/13/26.
    if series == "KCFSI":
        lag_labels = [(1, "change_1m"), (3, "change_3m"), (6, "change_6m")]
    elif series == "NFCI":
        lag_labels = [(4, "change_4w"), (13, "change_13w"), (26, "change_26w")]
    else:
        lag_labels = [(1, "change_1q"), (4, "change_4q")]
    out = {
        f"{series}_value": latest,
        f"{series}_obs_date": latest_date.date().isoformat(),
        f"{series}_observation_age_days": int((cutoff - latest_date).days),
        f"{series}_available": True,
    }
    for lag, label in lag_labels:
        out[f"{series}_{label}"] = (
            float(vals.iloc[-1] - vals.iloc[-1-lag]) if len(vals) > lag else np.nan
        )
    return out

def main():
    if not LEDGER.exists() or not MATCHED.exists():
        raise FileNotFoundError(
            "Expected event_ledger.csv and state_matched_control_dates.csv in output/."
        )
    ledger = pd.read_csv(LEDGER, parse_dates=["signal_date", "execution_date"])
    matched = pd.read_csv(MATCHED, parse_dates=["signal_date", "control_date"])
    data = {series: read_alfred(path) for series, path in SERIES.items()}

    event_rows = []
    # Match the canonical event IDs used by the state-matched control file.
    event_id_map = {}
    for key, grp in matched.groupby(["model", "event_type", "signal_date"]):
        ids = pd.to_numeric(grp.event_id, errors="coerce").dropna().unique()
        if len(ids):
            event_id_map[key] = int(ids[0])
    # Event decisions are assessed at the completed signal date.
    for e in ledger.itertuples():
        cutoff = pd.Timestamp(e.signal_date).normalize()
        key = (e.model, e.event_type, pd.Timestamp(e.signal_date))
        row = {
            "record_type": "event",
            "model": e.model,
            "event_type": e.event_type,
            "signal_date": cutoff.date().isoformat(),
            "decision_date": cutoff.date().isoformat(),
            "event_id": event_id_map.get(key, np.nan),
        }
        for series, df in data.items():
            row.update(features_for(series, df, cutoff))
        event_rows.append(row)

    control_rows = []
    for c in matched.itertuples():
        cutoff = pd.Timestamp(c.control_date).normalize()
        row = {
            "record_type": "control",
            "model": c.model,
            "event_type": c.event_type,
            "signal_date": pd.Timestamp(c.signal_date).date().isoformat(),
            "decision_date": cutoff.date().isoformat(),
            "control_date": cutoff.date().isoformat(),
            "event_id": getattr(c, "event_id", np.nan),
        }
        row.update(features_for("KCFSI", kc, cutoff))
        row.update(features_for("NFCI", nf, cutoff))
        control_rows.append(row)

    result = pd.DataFrame(event_rows + control_rows)
    result.to_csv(OUT / "alfred_pit_event_features.csv", index=False)

    summary = []
    for s, df in data.items():
        summary.append({
            "series": s,
            "input_rows": len(df),
            "first_vintage": df.realtime_start_date.min().date(),
            "last_vintage": df.realtime_start_date.max().date(),
            "event_rows_available": int(result.loc[result.record_type.eq("event"), f"{s}_available"].fillna(False).sum()),
            "control_rows_available": int(result.loc[result.record_type.eq("control"), f"{s}_available"].fillna(False).sum()),
        })
    pd.DataFrame(summary).to_csv(OUT / "alfred_pit_coverage_summary.csv", index=False)
    print(pd.DataFrame(summary).to_string(index=False))
    print(f"Wrote {OUT / 'alfred_pit_event_features.csv'}")

if __name__ == "__main__":
    main()
