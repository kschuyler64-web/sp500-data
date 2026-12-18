# Month-End SPY/XLP Signal with 75/25 Defensive Sleeve — Test Protocol — 2026-12-18

## Hypothesis

The month-end 12-month SPY/XLP relative-momentum switch produced the strongest Market Switch wealth result, but its -35.57% maximum drawdown was much worse than Candidate A/B. The daily 75% IEF / 25% XLP defensive-blend signal failed, but that used a different daily relative-strength signal. A single logical combination test is warranted: keep the best month-end SPY/XLP signal unchanged, but use the established 75% IEF / 25% XLP sleeve as the defensive holding.

## Frozen challenger

- Risk-on target: 100% SPY.
- Defensive target: 75% IEF / 25% XLP.
- Signal: daily issuer-distribution total-return ratio SPY/XLP, evaluated only at completed month-end.
- Raw state: 12-month (252-session) ratio change above zero = SPY; otherwise defensive.
- Carry latest completed month-end state forward through next month; no additional persistence.
- Execution: next eligible XNYS session open.
- No scheduled rebalancing within a continuing state; defensive holdings drift after entry until next state change.
- Ex-date entitlement from prior-close shares; payable-date cash reinvested at close into current target.
- 5 bps per traded side.
- Same pinned source snapshot, issuer distributions, dates, and accounting conventions as Candidate A/B.
- No BIL.

## Comparison

Compare against Candidate A, Candidate B, SPY buy-and-hold, XLP buy-and-hold, monthly SPY/XLP 100% switch, and the prior daily-signal 75/25 blend. Do not tune lookback, defensive weights, or signal cadence. If this fixed combination does not improve the return/risk tradeoff versus both frozen candidates, close the Market Switch branch.
