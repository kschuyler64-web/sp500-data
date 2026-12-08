#!/usr/bin/env python3
"""Reproduce daily/weekly frequency diagnostics for frozen Candidate A's SPY/XLU ratio."""
import argparse
import numpy as np
import pandas as pd

def calendar_momentum(series, months=10):
    idx = series.index
    out = []
    for date in idx:
        target = date - pd.DateOffset(months=months)
        j = idx.searchsorted(target, side="right") - 1
        out.append(np.nan if j < 0 else series.loc[date] / series.iloc[j] - 1)
    return pd.Series(out, index=idx, dtype=float)

def transitions(state, label):
    x = state.dropna()
    previous = x.shift(1)
    changed = x[(x != previous) & previous.notna()]
    return pd.DataFrame({
        "method": label,
        "signal_date": changed.index,
        "from": previous.loc[changed.index].astype(int).values,
        "to": changed.astype(int).values,
    })

def persistent_state(state, observations):
    out = pd.Series(np.nan, index=state.index, dtype=float)
    for i in range(observations - 1, len(state)):
        window = state.iloc[i - observations + 1:i + 1]
        if window.notna().all() and (window == window.iloc[-1]).all():
            out.iloc[i] = int(window.iloc[-1])
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prices", required=True)
    ap.add_argument("--start", default="2007-01-01")
    ap.add_argument("--end", default="2026-12-03")
    ap.add_argument("--summary", default="frequency_comparison_summary.csv")
    ap.add_argument("--transitions", default="daily_weekly_transition_ledger.csv")
    args = ap.parse_args()

    raw = pd.read_csv(args.prices, parse_dates=["date"])
    prices = raw.pivot(index="date", columns="ticker", values="adj_close").sort_index()
    ratio = (prices["SPY"] / prices["XLU"]).dropna()
    # Match the frozen Candidate A backtest: apply the in-sample start filter before
    # computing the 10-month lookback (no pre-start signal warm-up).
    ratio = ratio.loc[(ratio.index >= pd.Timestamp(args.start)) & (ratio.index <= pd.Timestamp(args.end))]
    ratio = ratio.loc[ratio.index >= pd.Timestamp(args.start)]

    daily_mom = calendar_momentum(ratio)
    daily_raw = (daily_mom > 0).where(daily_mom.notna())

    month_ratio = ratio.resample("ME").last()
    month_mom = month_ratio / month_ratio.shift(10) - 1
    monthly = (month_mom > 0).where(month_mom.notna())

    weekly_ratio = ratio.groupby(pd.Grouper(freq="W-FRI")).tail(1)
    week_ends = pd.Series(weekly_ratio.index.to_period("W-FRI").map(lambda p: p.end_time.normalize()), index=weekly_ratio.index)
    weekly_ratio = weekly_ratio.loc[week_ends <= pd.Timestamp(args.end)]
    weekly_mom = calendar_momentum(weekly_ratio)
    weekly_raw = (weekly_mom > 0).where(weekly_mom.notna())

    methods = {
        "daily_raw": daily_raw,
        "daily_5_session_confirm": persistent_state(daily_raw, 5),
        "weekly_raw": weekly_raw,
        "weekly_2_week_confirm": persistent_state(weekly_raw, 2),
    }
    monthly_events = transitions(monthly, "monthly")
    summary_rows, ledger_rows = [], []

    for name, state in methods.items():
        ledger = transitions(state, name)
        ledger["month_end_state"] = [
            monthly.get(date.to_period("M").to_timestamp("M"), np.nan)
            for date in ledger.signal_date
        ]
        ledger["confirmed_by_same_month_end"] = (
            ledger["to"] == ledger["month_end_state"]
        )
        # Match each monthly transition to the first same-direction candidate transition
        # occurring during that calendar month, through the monthly signal date.
        leads = []
        for _, event in monthly_events.iterrows():
            month_start = event.signal_date.to_period("M").to_timestamp()
            candidates = ledger[
                (ledger.signal_date >= month_start)
                & (ledger.signal_date <= event.signal_date)
                & (ledger["to"] == event["to"])
            ]
            if not candidates.empty:
                leads.append((event.signal_date - candidates.signal_date.iloc[0]).days)

        summary_rows.append({
            "method": name,
            "transitions_total": len(ledger),
            "risk_on_to_defensive_transitions": int((ledger["to"] == 0).sum()),
            "defensive_to_risk_on_transitions": int((ledger["to"] == 1).sum()),
            "unconfirmed_by_same_month_end": int((~ledger.confirmed_by_same_month_end).sum()),
            "same_month_end_confirmation_rate_pct": round(
                100 * ledger.confirmed_by_same_month_end.mean(), 2
            ),
            "monthly_transitions_anticipated": len(leads),
            "monthly_transitions_total": len(monthly_events),
            "median_calendar_days_early": float(np.median(leads)) if leads else np.nan,
            "mean_calendar_days_early": float(np.mean(leads)) if leads else np.nan,
        })
        ledger_rows.append(ledger)

    pd.DataFrame(summary_rows).to_csv(args.summary, index=False)
    pd.concat(ledger_rows, ignore_index=True).to_csv(args.transitions, index=False)
    print(pd.DataFrame(summary_rows).to_string(index=False))
    print("Monthly control transitions:", len(monthly_events))

if __name__ == "__main__":
    main()
