# QQQ Monthly RSI Leadership / SPY Restore Point — Test Specification

Date: 2026-12-07  
Status: Isolated challenger; not approved for adoption.

## Purpose
Test whether replacing the risk-on SPY holding with QQQ while QQQ leads SPY on monthly RSI improves the frozen Leading Candidate A without changing its underlying allocation signal or defensive sleeve.

## Frozen baseline (unchanged)
- At completed month-end, calculate adjusted-close SPY / XLU ratio.
- Compare the ratio with its value 10 completed months earlier.
- Positive change: risk-on (100% SPY in the baseline).
- Zero or negative change: defensive (75% IEF / 25% XLP).
- Execute at the next common trading-session open.
- Initial capital: $100,000.
- Standard transaction cost: 5 bps per traded side.
- The baseline is not modified by this challenger.

## Challenger overlay
- Only when the frozen base signal is risk-on, compare QQQ 14-month RSI with SPY 14-month RSI at the completed month-end.
- If QQQ RSI is strictly greater than SPY RSI, hold 100% QQQ.
- If QQQ RSI is equal to or below SPY RSI, hold 100% SPY. This is the **SPY Restore Point**.
- If the frozen base signal is defensive, hold 75% IEF / 25% XLP regardless of RSI readings.
- The next month's first common trading-session open is the execution point.
- If a later risk-on month again has QQQ RSI greater than SPY RSI, the overlay may select QQQ again.
- RSI uses 14 completed monthly observations, arithmetic initial average gain/loss followed by Wilder recursive smoothing. Strict ties revert to SPY.

## Data and execution conventions
- Canonical upstream Parquet release: https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet
- Required symbols: SPY, XLU, QQQ, IEF, XLP.
- A two-year pre-start warm-up is loaded for RSI initialization only. The frozen SPY/XLU 10-month signal lookback begins at the portfolio start, preserving Candidate A's original in-sample warm-up; the first valid signal month-end is 2007-11-30, executed 2007-12-03.
- Adjusted open is approximated as raw open * adjusted close / raw close, matching the existing research pipeline. This is not an explicit distribution-cashflow ledger.
- Turnover cost is charged as sum of absolute target-weight changes times bps per side.
- Portfolio begins 100% SPY; the first subsequent monthly rebalance follows the first completed in-sample month-end signal.

## Required reporting
Compare the challenger against the unchanged Candidate A and SPY buy-and-hold on aligned dates and identical costs. Report full-period CAGR, ending wealth, maximum drawdown, volatility, Sharpe, turnover, allocation changes, average weights, monthly RSI leadership state, Restore Point dates, and the frozen ten 9%+ decline episodes plus the Great Recession separately where data permits.

## Promotion rule
No automatic promotion. Treat this as exploratory evidence only. Any change to the active model requires explicit user authorization and validation against the frozen baseline, with attention to post-GFC compounding, drawdown protection, recovery participation, turnover, and costs.
