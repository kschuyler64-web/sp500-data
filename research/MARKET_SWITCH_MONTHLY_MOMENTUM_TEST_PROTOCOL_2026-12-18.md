# SPY/XLP Month-End 12-Month Momentum Test Protocol — 2026-12-18

## Rationale

The daily 12-month relative-momentum switch with two-close persistence outperformed SPY buy-and-hold but still failed to beat Candidate B on wealth and had a much deeper drawdown. Daily monitoring may be creating unnecessary switches. A month-end-only version is a simple cadence test, not a parameter optimization.

## Frozen test

- Portfolio targets: 100% SPY when risk-on; 100% XLP when defensive.
- Signal: daily issuer-distribution total-return ratio SPY/XLP, evaluated only at each completed month-end.
- Raw state: ratio's 12-month (252-session) change above zero = SPY; otherwise XLP.
- Carry the latest completed month-end state forward through the next month.
- Execution: next eligible XNYS session open after month-end.
- No additional persistence filter.
- No scheduled rebalancing within a continuing state.
- Ex-date entitlement from prior-close shares; payable-date distributions reinvested at close into current target.
- 5 basis points per traded side.
- Same pinned five-ETF price snapshot, issuer distribution ledger, and portfolio window as frozen Candidate A/B.
- No BIL.

## Comparison

Compare against frozen Candidate A, Candidate B, daily 12-month momentum with two-close confirmation, daily MACD with two-close confirmation, SPY buy-and-hold, and XLP buy-and-hold. Use the same metrics and accounting gates.

Do not optimize lookback or cadence. If this fixed month-end variant fails to improve the tradeoff against both frozen candidates, close this branch.
