# Month-End SPY/XLP Signal with 100% IEF Defensive Destination — Test Protocol — 2026-12-18

## Hypothesis

Candidate C uses a 75% IEF / 25% XLP defensive destination. The 25% equity sleeve may contribute to losses during abrupt corrections. Test one simpler defensive alternative: 100% IEF, holding the signal and all execution/accounting assumptions constant. This is a single pre-specified comparison, not a weight search.

## Frozen test

- Risk-on: 100% SPY.
- Defensive: 100% IEF.
- Signal: month-end 12-month (252-session) SPY/XLP issuer-distribution total-return relative momentum.
- Risk-on when the completed month-end SPY/XLP ratio is above its value 252 sessions earlier; otherwise defensive.
- Carry the latest completed month-end state forward through the next month.
- Execute at next eligible XNYS session open.
- No extra SMA override or persistence.
- No scheduled rebalancing while target state continues.
- Ex-date entitlement based on prior-close shares; payable-date distributions reinvested at close into current target.
- 5 bps per traded side.
- Same pinned price snapshot, issuer distribution ledger, 5,019-session date window, and explicit cashflow accounting as Candidate A/B.
- No BIL.

## Decision gates

Compare against Candidate C (75/25 defensive), Candidate A, Candidate B, SPY buy-and-hold and the rejected SMA50 guard. Evaluate ending wealth, CAGR, maximum drawdown/recovery, volatility, Sharpe, Sortino, switches, fees, and correction event windows. Do not tune the signal or allocation. If the 100% IEF version fails to improve the risk/return tradeoff against both frozen candidates, close this branch.
