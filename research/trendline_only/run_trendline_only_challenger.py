#!/usr/bin/env python3
"""Trendline-only SPY/IEF challenger; does not alter settled Candidates A/B.

Input: output/event_state_context_panel.csv from the Dec 29 common-data artifact.
Signals use completed SPY adjusted closes and 20/50/200-session SMAs.
Each broken SMA removes one-third SPY and moves it to IEF; each reclaimed
SMA restores one-third. Signals execute at the next session open.
"""
from pathlib import Path
import numpy as np
import pandas as pd

O = Path("output")
df = pd.read_csv(O / "event_state_context_panel.csv", parse_dates=["date"])
df = df.sort_values("date").set_index("date")
for c in ["spy_adj_close", "spy_adj_open", "ief_adj_close", "ief_adj_open"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")

# Compute indicators over full history before applying the common test window.
for window in (20,  50, 200):
    df[f"sma{window}"] = df.spy_adj_close.rolling(window, min_periods=window).mean()
above = pd.concat(
    [(df.spy_adj_close > df[f"sma{w}"]).rename(str(w)) for w in (20, 50, 200)],
    axis=1
)
target_spy = above.mean(axis=1)
# Today's open allocation is based only on the prior completed session close.
executed_spy = target_spy.shift(1).fillna(1.0)

start = pd.Timestamp("2007-01-03")
end = pd.Timestamp("2026-12-28")
x = df.loc[start:end].copy()
weights_spy = executed_spy.loc[x.index].to_numpy(float)
n = len(x)
assets = ["SPY", "IEF"]
prices = {
    "SPY": (x.spy_adj_open.to_numpy(float), x.spy_adj_close.to_numpy(float)),
    "IEF": (x.ief_adj_open.to_numpy(float), x.ief_adj_close.to_numpy(float)),
}
W = np.column_stack([weights_spy, 1.0 - weights_spy])

def simulate(weights):
    daily = np.zeros(n)
    turnover = np.zeros(n)
    costs = np.zeros(n)
    for i in range(n):
        new = weights[i]
        if i == 0:
            intraday = np.array([prices[a][1][i] / prices[a][0][i] - 1 for a in assets])
            daily[i] = np.nansum(new * intraday)
            continue
        old = weights[i - 1]
        overnight = np.array([prices[a][0][i] / prices[a][1][i - 1] - 1 for a in assets])
        intraday = np.array([prices[a][1][i] / prices[a][0][i] - 1 for a in assets])
        on_ret = float(np.nansum(old * overnight))
        intra_ret = float(np.nansum(new * intraday))
        turnover[i] = float(np.abs(new - old).sum())
        costs[i] = 0.0005 * turnover[i]
        daily[i] = (1 + on_ret) * (1 - costs[i]) * (1 + intra_ret) - 1
    equity = 100000 * np.cumprod(1 + daily)
    drawdown = equity / np.maximum.accumulate(equity) - 1
    years = n / 252
    metrics = {
        "starting_value": 100000,
        "ending_value": float(equity[-1]),
        "CAGR": float((equity[-1] / 100000) ** (1 / years) - 1),
        "max_drawdown": float(drawdown.min()),
        "annualized_volatility": float(np.std(daily, ddof=1) * np.sqrt(252)),
        "Sharpe_rf0": float(np.mean(daily) / np.std(daily, ddof=1) * np.sqrt(252)),
        "gross_turnover_multiple": float(turnover.sum()),
        "cumulative_cost_bps": float(costs.sum() * 10000),
        "allocation_changes": int((turnover > 1e-9).sum()),
        "average_SPY_weight_pct": float(weights[:, 0].mean() * 100),
        "average_IEF_weight_pct": float(weights[:, 1].mean() * 100),
        "start_date": str(x.index[0].date()),
        "end_date": str(x.index[-1].date()),
        "sessions": n,
    }
    return metrics, pd.DataFrame({
        "date": x.index,
        "SPY_weight": weights[:, 0],
        "IEF_weight": weights[:, 1],
        "daily_return": daily,
        "equity": equity,
        "drawdown": drawdown,
    })

metrics, daily = simulate(W)
pd.DataFrame([metrics]).to_csv(O / "trendline_only_metrics.csv", index=False)
daily.to_csv(O / "trendline_only_daily.csv", index=False)
print(pd.Series(metrics).to_string())
