#!/usr/bin/env python3
"""Apply a 5-bps entry cost to SPY buy-and-hold and compare frozen event windows.

Inputs:
  1) SPY_XLU_BIL_explicit_cashflow_inputs_2007-05-30_2026-12-03.csv
  2) daily_equity.csv from qqq-rsi-sizing-diagnostic artifact

This is a benchmark-cost correction only. Candidate paths are not recalculated.
"""
import argparse
from pathlib import Path
import pandas as pd

EVENTS = [
    ("Great Recession", "2007-10-09", "2009-03-09"),
    ("2015 correction", "2015-05-21", "2015-08-25"),
    ("2015-16 correction", "2015-11-03", "2016-02-11"),
    ("2018 volatility shock", "2018-01-26", "2018-02-08"),
    ("2018 Q4 decline", "2018-09-20", "2018-12-24"),
    ("COVID decline", "2020-02-19", "2020-03-23"),
    ("2022 bear market", "2022-01-03", "2022-10-12"),
    ("2023 correction", "2023-07-31", "2023-10-27"),
    ("2025 correction", "2025-02-19", "2025-04-08"),
    ("2026 correction 1", "2026-01-27", "2026-03-30"),
    ("2026 correction 2", "2026-10-06", "2026-11-20"),
]
START, END, CAPITAL, COST_BPS = "2007-01-03", "2026-12-03", 100_000.0, 5.0

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spy-input", required=True)
    ap.add_argument("--candidate-daily", required=True)
    ap.add_argument("--out-dir", default="spy_5bps_correction_output")
    args = ap.parse_args()
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)

    raw = pd.read_csv(args.spy_input)
    raw = raw[(raw.ticker == "SPY") & raw.date.between(START, END)].copy()
    raw["date"] = pd.to_datetime(raw.date)
    raw = raw.sort_values("date").set_index("date")
    if len(raw) != 5012 or raw.index[0] != pd.Timestamp(START) or raw.index[-1] != pd.Timestamp(END):
        raise ValueError(f"SPY calendar mismatch: rows={len(raw)}, range={raw.index.min()}..{raw.index.max()}")
    if raw.index.has_duplicates or raw[["open", "close", "dividends"]].isna().any().any():
        raise ValueError("Duplicate dates or missing SPY price/distribution values")

    # Start valuation at the first session close, as in the candidate equity paths.
    spy_ret = (raw["close"] + raw["dividends"].fillna(0)) / raw["close"].shift(1) - 1
    spy_ret.iloc[0] = 0.0
    no_cost = CAPITAL * (1 + spy_ret).cumprod()
    costed = no_cost * (1 - COST_BPS / 10_000.0)  # one initial buy; no terminal sale
    spy_daily = pd.DataFrame({
        "date": costed.index,
        "SPY_total_return_equity_5bps_entry": costed.values,
        "drawdown": (costed / costed.cummax() - 1).values,
    })
    spy_daily.to_csv(out / "spy_5bps_daily_equity.csv", index=False)

    candidate = pd.read_csv(args.candidate_daily)
    candidate["date"] = pd.to_datetime(candidate.date)
    if candidate.date.min() != pd.Timestamp(START) or candidate.date.max() != pd.Timestamp(END):
        raise ValueError("Candidate date range does not match frozen comparison window")
    paths = {"SPY buy-and-hold (5 bps entry)": costed}
    for name, group in candidate.groupby("strategy"):
        s = group.set_index("date").equity.sort_index()
        if len(s) != 5012 or not s.index.equals(costed.index):
            raise ValueError(f"Candidate calendar mismatch: {name}")
        paths[name] = s

    summary = []
    for name, equity in paths.items():
        dd = equity / equity.cummax() - 1
        trough = dd.idxmin()
        peak = equity.loc[:trough].idxmax()
        prior_high = equity.loc[peak]
        recovered = equity.loc[trough:][equity.loc[trough:] >= prior_high]
        recovery = recovered.index[0] if len(recovered) else pd.NaT
        years = (equity.index[-1] - equity.index[0]).days / 365.25
        summary.append({
            "strategy": name,
            "ending_value_100k": equity.iloc[-1],
            "CAGR": (equity.iloc[-1] / CAPITAL) ** (1 / years) - 1,
            "max_drawdown": dd.min(),
            "max_dd_peak": peak.date(),
            "max_dd_trough": trough.date(),
            "full_recovery": recovery.date() if pd.notna(recovery) else None,
            "trough_to_recovery_calendar_days": (recovery - trough).days if pd.notna(recovery) else None,
        })
    pd.DataFrame(summary).to_csv(out / "spy_5bps_matched_cost_summary.csv", index=False)

    event_returns, event_dds = [], []
    for name, peak, trough in EVENTS:
        p, t = pd.Timestamp(peak), pd.Timestamp(trough)
        rr, ddrow = {"event": name, "peak_date": peak, "trough_date": trough}, {
            "event": name, "peak_date": peak, "trough_date": trough
        }
        for strategy, equity in paths.items():
            if p not in equity.index or t not in equity.index:
                raise ValueError(f"Event endpoint missing for {name}: {strategy}")
            window = equity.loc[p:t]
            rr[strategy] = equity.loc[t] / equity.loc[p] - 1
            ddrow[strategy] = (window / window.cummax() - 1).min()
        event_returns.append(rr)
        event_dds.append(ddrow)
    pd.DataFrame(event_returns).to_csv(out / "spy_5bps_event_returns.csv", index=False)
    pd.DataFrame(event_dds).to_csv(out / "spy_5bps_event_worst_drawdowns.csv", index=False)

if __name__ == "__main__":
    main()
