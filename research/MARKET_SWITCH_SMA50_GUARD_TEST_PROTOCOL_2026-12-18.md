# Month-End Relative Momentum with 50-Day SMA Risk Override — Test Protocol — 2026-12-18

## Rationale

The independently verified Market Switch Candidate C (month-end SPY/XLP 12-month relative momentum; risk-off 75% IEF / 25% XLP) produced a Sharpe ratio of 1.00, but its correction-by-correction losses were unusually poor in 2018 Q4 (-19.30%) and the 2025 correction (-10.64%). The hypothesis is that a simple, faster absolute-trend guard may reduce those abrupt-loss episodes without changing the month-end relative-momentum base signal.

## Frozen test

- Base risk-on target: 100% SPY.
- Base defensive target: 75% IEF / 25% XLP.
- Base signal: SPY/XLP issuer-distribution total-return ratio 12-month (252-session) momentum, observed only at completed month-end.
- Fast risk override: SPY close below its 50-session simple moving average for two consecutive completed sessions forces defensive allocation.
- Re-entry guard: the base month-end state must be risk-on and SPY must close above its 50-session SMA for two consecutive completed sessions before returning to SPY.
- The SMA guard state is updated daily; the month-end base state only changes at completed month-end.
- Execution: next eligible XNYS session open.
- No scheduled rebalancing within a continuing state.
- Ex-date entitlement from prior-close shares; payable-date cash reinvested at close into current target.
- 5 basis points per traded side.
- Same pinned source snapshot, issuer distributions, dates, and accounting conventions as Candidate A/B.
- No BIL.

## Comparison and decision gates

Compare against Candidate A, Candidate B, unguarded Candidate C, and SPY buy-and-hold. Specifically inspect 2018 Q4, 2025 correction, 2022 bear market, and recovery timing, alongside full-period ending wealth, CAGR, maximum drawdown/recovery, volatility, Sharpe, Sortino, fees, turnover, and switches.

Do not optimize SMA length, confirmation days, or defensive weights. This is one fixed test of a common 50-day trend guard. If it does not improve the risk/return tradeoff against both frozen candidates without creating unacceptable recovery delays or turnover, close this refinement.
