# Market Switch Defensive Blend Test Protocol — 2026-12-18

## Hypothesis

The audited 100% SPY / 100% XLP switch beat SPY buy-and-hold but failed to beat frozen Candidate B and suffered a -33.44% maximum drawdown. The drawdown occurred during the 2007–2009 financial crisis. A plausible structural weakness is that 100% XLP is not as diversifying as the existing Candidate A/B defensive allocation, which includes intermediate Treasuries.

Test one pre-specified change to the defensive destination, holding the signal rule fixed.

## Frozen challenger definition

- Risk-on target: 100% SPY.
- Defensive target: 75% IEF / 25% XLP.
- Signal: daily SPY total-return index divided by a synthetic defensive total-return index, compared with its value 252 sessions earlier.
- Synthetic defensive signal index: daily rebalanced 75% IEF / 25% XLP blend of issuer-ledger total returns. This is a signal proxy only; actual portfolio holdings are established at the defensive allocation transition and then allowed to drift until the next state change.
- Persistence: two consecutive completed daily closes must confirm the opposite state before a switch. This is the same fixed two-close rule as the first SPY/XLP challenger; do not optimize confirmation length.
- Execution: next eligible XNYS session open.
- No scheduled rebalancing while the target state remains unchanged.
- Ex-date entitlement from prior-close shares; payable-date cash reinvested at close into current target.
- 5 basis points per traded side.
- Portfolio window: 2007-01-03 through 2026-12-14, 5,019 sessions.
- Same pinned five-ETF snapshot and issuer distribution ledger as frozen Candidate A/B audit.
- No BIL.

## Comparison and gates

Compare against:
1. Frozen Candidate A.
2. Frozen Candidate B.
3. SPY buy-and-hold.
4. XLP buy-and-hold.
5. First audited Market Switch (100% SPY / 100% XLP).

Metrics: ending wealth, CAGR, maximum drawdown and recovery date, volatility, Sharpe (rf=0), fees, turnover, number of switches, time in each asset, and event-window returns.

NAV bridge must have no residual above $1e-6. Candidate A/B independent second-implementation checks must pass. This challenger is not promoted unless it improves the return/risk tradeoff against both frozen candidates, not merely SPY buy-and-hold. If it does not, close this branch rather than searching a large parameter grid.

## Caveat

The synthetic 75/25 defensive signal index is rebalanced daily to maintain its 75/25 weights, while the actual portfolio target is set to 75/25 at each entry and allowed to drift. This is intentional for a stable relative-strength signal proxy, but it is a methodological distinction that must remain explicit when interpreting results.
