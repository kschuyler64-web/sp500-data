#!/usr/bin/env python3
"""Event-only diagnostic of Cboe VIX spot term structure around Candidate A early entries.

No trading rule or portfolio backtest is run. Predictors are measured at the
completed signal-date close; the next A state event determines the outcome.
"""
from __future__ import annotations
import io, json, hashlib
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu

OUT = Path("output")
OUT.mkdir(exist_ok=True)
BASE = "https://cdn.cboe.com/api/global/us_indices/daily_prices"
URLS = {s: f"{BASE}/{s}_History.csv" for s in ("VIX", "VIX3M")}

def load_index(symbol: str) -> pd.DataFrame:
    url = URLS[symbol]
    df = pd.read_csv(url)
    df.columns = [c.strip().upper() for c in df.columns]
    required = {"DATE", "CLOSE"}
    if not required.issubset(df.columns):
        raise ValueError(f"{symbol}: unexpected columns {df.columns.tolist()}")
    df["DATE"] = pd.to_datetime(df["DATE"], errors="coerce")
    df["CLOSE"] = pd.to_numeric(df["CLOSE"], errors="coerce")
    df = df.dropna(subset=["DATE", "CLOSE"]).sort_values("DATE")
    if df.DATE.duplicated().any() or (df.CLOSE <= 0).any():
        raise ValueError(f"{symbol}: duplicate dates or non-positive close")
    return df[["DATE", "CLOSE"]].rename(columns={"CLOSE": symbol})

def main():
    import requests
    # Fetch official Cboe historical daily close files; preserve exact bytes and hashes.
    raw = {}
    for symbol, url in URLS.items():
        response = requests.get(url, timeout=90, headers={"User-Agent":"S&P500-Capital-Allocation-Research/1.0"})
        response.raise_for_status()
        raw[symbol] = response.content
        (OUT / f"{symbol}_History.csv").write_bytes(response.content)
    vix = pd.read_csv(io.BytesIO(raw["VIX"]))
    vix3m = pd.read_csv(io.BytesIO(raw["VIX3M"]))
    for symbol, df in (("VIX", vix), ("VIX3M", vix3m)):
        df.columns = [c.strip().upper() for c in df.columns]
        if not {"DATE","CLOSE"}.issubset(df.columns):
            raise ValueError(f"{symbol}: unexpected columns {df.columns.tolist()}")
        df["DATE"] = pd.to_datetime(df["DATE"], errors="coerce")
        df["CLOSE"] = pd.to_numeric(df["CLOSE"], errors="coerce")
        df = df.dropna(subset=["DATE","CLOSE"])
        if df.DATE.duplicated().any() or (df.CLOSE <= 0).any():
            raise ValueError(f"{symbol}: invalid date/close values")
    vix = vix[["DATE","CLOSE"]].rename(columns={"CLOSE":"VIX"})
    vix3m = vix3m[["DATE","CLOSE"]].rename(columns={"CLOSE":"VIX3M"})
    curve = vix.merge(vix3m, on="DATE", how="inner").sort_values("DATE").reset_index(drop=True)
    curve["vix_vix3m_ratio"] = curve.VIX / curve.VIX3M
    curve["backwardation"] = curve.vix_vix3m_ratio > 1.0
    curve["backwardation_days_5"] = curve.backwardation.astype(int).rolling(5, min_periods=5).sum()
    curve["ratio_5d_change"] = curve.vix_vix3m_ratio - curve.vix_vix3m_ratio.shift(5)
    curve.to_csv(OUT / "vix_term_structure_daily.csv", index=False)

    ledger = pd.read_csv("output/event_ledger.csv", parse_dates=["signal_date"])
    a = ledger[ledger.model.eq("A")].copy().sort_values("signal_date")
    entries = a[a.event_type.eq("early_entry")].copy()
    outcomes=[]
    for e in entries.itertuples():
        next_state = a[(a.signal_date > e.signal_date) &
                       a.event_type.isin(["early_exit","monthly_risk_on_override"])].sort_values("signal_date").head(1)
        if next_state.empty:
            continue
        outcome = "reversal" if next_state.iloc[0].event_type == "early_exit" else "monthly_override"
        outcomes.append({"signal_date": e.signal_date, "outcome": outcome,
                         "next_state_date": next_state.iloc[0].signal_date,
                         "days_to_next_state": int((next_state.iloc[0].signal_date-e.signal_date).days)})
    outcome_df=pd.DataFrame(outcomes)
    curve["DATE"] = pd.to_datetime(curve.DATE)
    rows=[]
    for e in outcome_df.itertuples():
        eligible=curve[curve.DATE <= e.signal_date]
        if eligible.empty:
            continue
        latest=eligible.iloc[-1]
        if latest.DATE != e.signal_date:
            # Signal close must have same-day Cboe observation; do not silently lag.
            continue
        rows.append({
            "signal_date":e.signal_date.date().isoformat(),
            "outcome":e.outcome,
            "next_state_date":e.next_state_date.date().isoformat(),
            "days_to_next_state":e.days_to_next_state,
            "vix_vix3m_ratio":float(latest.vix_vix3m_ratio),
            "backwardation_days_5":int(latest.backwardation_days_5) if pd.notna(latest.backwardation_days_5) else np.nan,
            "ratio_5d_change":float(latest.ratio_5d_change) if pd.notna(latest.ratio_5d_change) else np.nan,
            "vix":float(latest.VIX),"vix3m":float(latest.VIX3M)
        })
    events=pd.DataFrame(rows)
    events.to_csv(OUT/"vix_term_structure_early_entry_events.csv",index=False)
    if events.empty:
        raise RuntimeError("No eligible event observations")
    # Predeclared primary predictors: ratio level and 5-session backwardation persistence.
    # Direction: larger values hypothesized to indicate a fragile/failed early entry.
    tests=[]
    for feature in ("vix_vix3m_ratio","backwardation_days_5"):
        rev=events.loc[events.outcome.eq("reversal"),feature].dropna().to_numpy()
        ov=events.loc[events.outcome.eq("monthly_override"),feature].dropna().to_numpy()
        if len(rev) and len(ov):
            auc=float(np.mean([(x>y)+0.5*(x==y) for x in rev for y in ov]))
            p=float(mannwhitneyu(rev,ov,alternative="two-sided",method="exact").pvalue)
            tests.append({"feature":feature,"n_reversal":len(rev),"n_override":len(ov),
                          "median_reversal":float(np.median(rev)),"median_override":float(np.median(ov)),
                          "directional_auc":auc,"exact_two_sided_p":p})
    # Era robustness is descriptive, not an independent inference.
    events["era"]=pd.cut(pd.to_datetime(events.signal_date).dt.year,
                         bins=[2007,2009,2019,2021,2026],
                         labels=["2008-09","2010-19","2020-21","2022-26"],include_lowest=True)
    era=[]
    for period,g in events.groupby("era",observed=True):
        for feature in ("vix_vix3m_ratio","backwardation_days_5"):
            rev=g.loc[g.outcome.eq("reversal"),feature].dropna().to_numpy()
            ov=g.loc[g.outcome.eq("monthly_override"),feature].dropna().to_numpy()
            if len(rev) and len(ov):
                auc=float(np.mean([(x>y)+0.5*(x==y) for x in rev for y in ov]))
                era.append({"era":str(period),"feature":feature,"n_reversal":len(rev),"n_override":len(ov),"auc":auc})
    pd.DataFrame(era).to_csv(OUT/"vix_term_structure_era_diagnostics.csv",index=False)
    manifest={
      "source":"Cboe official daily index CSV",
      "urls":URLS,
      "sha256":{s:hashlib.sha256(b).hexdigest() for s,b in raw.items()},
      "vix_first_date":str(vix.DATE.min().date()),"vix_last_date":str(vix.DATE.max().date()),
      "vix3m_first_date":str(vix3m.DATE.min().date()),"vix3m_last_date":str(vix3m.DATE.max().date()),
      "common_sessions":len(curve),"first_common_date":str(curve.DATE.min().date()),
      "last_common_date":str(curve.DATE.max().date()),
      "events":len(events),"outcome_counts":events.outcome.value_counts().to_dict(),
      "tests":tests,
      "caveat":"Cboe close aligned to signal-date close; VIX/VIX3M is a spot implied-volatility term-structure slope, not the VIX futures curve. Event rows are clustered and not independent."
    }
    (OUT/"vix_term_structure_manifest.json").write_text(json.dumps(manifest,indent=2))
    print(json.dumps(manifest,indent=2))
if __name__=="__main__":
    main()
