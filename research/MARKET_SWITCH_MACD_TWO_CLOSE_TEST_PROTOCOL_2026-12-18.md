# SPY/XLP MACD Two-Close Test Protocol — 2026-12-18

## Rationale

The first pair screen found that a daily MACD-positive state on the SPY/XLP ratio was weak when used without persistence: high turnover and poor full-period results. The 12-month relative-momentum state improved with a fixed two-close persistence rule. One controlled test is warranted to see whether the same churn-control principle improves the MACD state.

## Frozen test

- Portfolio targets: 100% SPY when risk-on; 100% XLP when defensive.
- Signal input: daily issuer-distribution total-return ratio SPY/XLP.
- MACD: EMA(12) minus EMA(26), signal line EMA(9) of MACD.
- Raw state: MACD line above signal line = SPY; otherwise XLP.
- Persistence: retain current holding until two consecutive completed daily closes confirm the opposite raw MACD state.
- Execution: next eligible XNYS session open.
- No scheduled rebalancing within a continuing state.
- Ex-date entitlement based on prior-close shares; payable-date distributions reinvested at close into current target.
- 5 basis points per traded side.
- Same pinned five-ETF price snapshot, official issuer distributions, portfolio dates, and accounting conventions as Candidate A/B.
- No BIL.

## Comparison

Compare with frozen Candidate A, frozen Candidate B, SPY buy-and-hold, XLP buy-and-hold, and the two-close 12-month relative-momentum switch. Metrics: ending wealth, CAGR, max drawdown/recovery, volatility, Sharpe, fees, turnover, switches, and event-window returns.

Do not optimize MACD periods or persistence length. If this fixed MACD test fails to improve the tradeoff against the frozen candidates, close the MACD switch branch rather than expanding a parameter grid.
