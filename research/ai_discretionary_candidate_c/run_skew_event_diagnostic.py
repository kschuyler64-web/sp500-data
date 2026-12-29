#!/usr/bin/env python3
"""Cboe SKEW event-only diagnostic around Candidate A early entries.

Uses only same-day SKEW close and backward-looking transformations. No
portfolio simulation, allocation change, or threshold optimization.
"""
from __future__ import annotations
import hashlib, json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu

OUT=Path("output"); OUT.mkdir(exist_ok=True)
URL="https://cdn.cboe.com/api/global/us_indices/daily_prices/SKEW_History.csv"

def main():
    import requests
    r=requests.get(URL,timeout=90,headers={"User-Agent":"S&P500-Capital-Allocation-Research/1.0"})
    r.raise_for_status()
    raw=r.content
    (OUT/"SKEW_History.csv").write_bytes(raw)
    d=pd.read_csv(OUT/"SKEW_History.csv")
    d.columns=[c.strip().upper() for c in d.columns]
    value_col = "SKEW" if "SKEW" in d.columns else "CLOSE" if "CLOSE" in d.columns else None
    if "DATE" not in d.columns or value_col is None:
        raise ValueError(f"Unexpected SKEW CSV headers: {d.columns.tolist()}")
    d["DATE"]=pd.to_datetime(d["DATE"],errors="coerce")
    d["SKEW"]=pd.to_numeric(d[value_col],errors="coerce")
    d=d.dropna(subset=["DATE","SKEW"]).sort_values("DATE").reset_index(drop=True)
    if d.DATE.duplicated().any() or (d.SKEW<=0).any():
        raise ValueError("Duplicate dates or non-positive SKEW values")
    # Strictly backward-looking features; include current close because the
    # decision is made after that close.
    d["change_20d"]=d.SKEW-d.SKEW.shift(20)
    d["change_60d"]=d.SKEW-d.SKEW.shift(60)
    d["percentile_252d"]=d.SKEW.rolling(252,min_periods=126).apply(
        lambda x: float(np.mean(x<=x[-1])),raw=True)
    d.to_csv(OUT/"skew_daily_features.csv",index=False)

    ledger=pd.read_csv("output/event_ledger.csv",parse_dates=["signal_date"])
    a=ledger[ledger.model.eq("A")].copy().sort_values("signal_date")
    entries=a[a.event_type.eq("early_entry")].copy()
    ev=[]
    for e in entries.itertuples():
        nxt=a[(a.signal_date>e.signal_date)&
              a.event_type.isin(["early_exit","monthly_risk_on_override"])].sort_values("signal_date").head(1)
        if nxt.empty: continue
        outcome="reversal" if nxt.iloc[0].event_type=="early_exit" else "monthly_override"
        row=d[d.DATE.eq(pd.Timestamp(e.signal_date))]
        if row.empty: continue
        z=row.iloc[0]
        ev.append({"signal_date":e.signal_date.date().isoformat(),"outcome":outcome,
                   "next_state_date":nxt.iloc[0].signal_date.date().isoformat(),
                   "days_to_next_state":int((nxt.iloc[0].signal_date-e.signal_date).days),
                   "SKEW":float(z.SKEW),"change_20d":float(z.change_20d) if pd.notna(z.change_20d) else np.nan,
                   "change_60d":float(z.change_60d) if pd.notna(z.change_60d) else np.nan,
                   "percentile_252d":float(z.percentile_252d) if pd.notna(z.percentile_252d) else np.nan})
    events=pd.DataFrame(ev)
    if events.empty: raise RuntimeError("No SKEW event rows")
    events.to_csv(OUT/"skew_early_entry_events.csv",index=False)

    tests=[]
    for feature in ("SKEW","change_20d","change_60d","percentile_252d"):
        rev=events.loc[events.outcome.eq("reversal"),feature].dropna().to_numpy()
        ov=events.loc[events.outcome.eq("monthly_override"),feature].dropna().to_numpy()
        if len(rev) and len(ov):
            auc=float(np.mean([(x>y)+.5*(x==y) for x in rev for y in ov]))
            p=float(mannwhitneyu(rev,ov,alternative="two-sided",method="exact").pvalue)
            tests.append({"feature":feature,"n_reversal":len(rev),"n_override":len(ov),
                          "median_reversal":float(np.median(rev)),"median_override":float(np.median(ov)),
                          "directional_auc":auc,"exact_two_sided_p":p})
    events["year"]=pd.to_datetime(events.signal_date).dt.year
    # Pre/post 2013 is descriptive because Cboe's Oct-2026 consultation
    # proposed a methodology restatement beginning 2013, but effective date
    # and final adoption are not asserted here.
    events["era"]=np.where(events.year<2013,"pre-2013","2013+")
    era=[]
    for period,g in events.groupby("era"):
        for feature in ("SKEW","change_20d","change_60d","percentile_252d"):
            rev=g.loc[g.outcome.eq("reversal"),feature].dropna().to_numpy()
            ov=g.loc[g.outcome.eq("monthly_override"),feature].dropna().to_numpy()
            if len(rev) and len(ov):
                auc=float(np.mean([(x>y)+.5*(x==y) for x in rev for y in ov]))
                era.append({"era":period,"feature":feature,"n_reversal":len(rev),"n_override":len(ov),"auc":auc})
    pd.DataFrame(era).to_csv(OUT/"skew_era_diagnostics.csv",index=False)
    manifest={"source":"Cboe official SKEW daily history CSV","url":URL,
              "sha256":hashlib.sha256(raw).hexdigest(),
              "first_date":str(d.DATE.min().date()),"last_date":str(d.DATE.max().date()),
              "sessions":len(d),"events":len(events),
              "event_start":events.signal_date.min(),"event_end":events.signal_date.max(),
              "outcome_counts":events.outcome.value_counts().to_dict(),"tests":tests,
              "methodology_note":"Cboe consultation dated 2026-10-05 proposed changes to SKEW methodology and historical recalculation from 2013-01-22. This diagnostic uses the downloaded current history as served on 2026-12-29; it does not assert that the proposal was finalized or effective. Historical methodology comparability is therefore a caveat.",
              "caveat":"Events are clustered and not independent. This is an event-only association diagnostic, not causal inference or a portfolio test."}
    (OUT/"skew_diagnostic_manifest.json").write_text(json.dumps(manifest,indent=2))
    print(json.dumps(manifest,indent=2))
if __name__=="__main__": main()
