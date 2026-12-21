# Fixed QQQ Sizing — Independent Portfolio-Engine Reproduction
**Date:** 2026-12-21  
**Status:** Portfolio-path reproduction passed; independent raw distribution-source ingestion remains pending

## Purpose
Independently recalculate the four fixed-sizing portfolios from the archived December 14 price snapshot and monthly signal ledger, using a separate portfolio implementation and a bisection-based transaction-cost solver. Candidate A and all QQQ sizing rules remain unchanged.

## Fixed rules and inputs
- Period: 2007-01-03 through 2026-12-14; 5,019 XNYS daily observations.
- Starting capital: $100,000.
- Transaction cost: 5 bps per traded side.
- Monthly completed-month signal, executed at next common XNYS session open.
- Candidate A: SPY/XLU 10-month total-return ratio momentum; positive = 100% SPY, otherwise 75% IEF / 25% XLP.
- QQQ overlay when Candidate A is risk-on and QQQ monthly RSI(14) exceeds SPY RSI(14): 25%, 50%, or 100% QQQ, with remainder SPY. If QQQ does not lead, hold 100% SPY.
- No parameter or signal changes.

## Independent implementation method
The second calculation:
1. Read the archived as-traded OHLC snapshot and reconstructed XLU pre-split execution prices.
2. Used the archived monthly signal ledger to schedule target weights at the next session open.
3. Recalculated target holdings using a bisection solver for post-fee NAV, rather than the primary engine's iterative fixed-point solver.
4. Recalculated daily holdings, cash, ex-date distribution entitlements, receivables, payable-date cash reinvestment, fees, daily NAV and event-window returns.
5. Explicitly treated each target-weight change as a rebalance, including 25%↔50% QQQ transitions.

**Distribution-input qualification:** the common distribution event schedule (ticker, ex-date, payable date, amount and evidence label) was extracted from the retained first-run distribution entitlement ledger. The second calculation independently recomputed the portfolio's entitled shares, receivable amounts, payment and reinvestment arithmetic, but did not independently ingest the normalized issuer distribution source file. Therefore, this validates the portfolio accounting and sizing implementation conditional on the common event schedule; it is not yet a full independent source-to-portfolio audit.

## Results
| Strategy | Ending value | CAGR | Max drawdown | Annualized volatility | Sharpe (rf=0) | Fees |
|---|---:|---:|---:|---:|---:|---:|
| Candidate A | $809,342.01 | 11.053% | -17.317% | 12.277% | 0.9198 | $10,822.22 |
| 25% QQQ | $840,327.85 | 11.263% | -16.569% | 12.588% | 0.9151 | $12,775.44 |
| 50% QQQ | $871,651.51 | 11.467% | -17.447% | 13.022% | 0.9030 | $14,856.69 |
| 100% QQQ | $935,121.67 | 11.860% | -19.232% | 14.185% | 0.8651 | $19,422.35 |

## Reconciliation against the primary explicit-cashflow run
All strategies: 5,019 daily rows matched.

| Reconciliation field | Maximum absolute difference across strategies |
|---|---:|
| Daily NAV | less than $0.00000001 |
| Daily return | less than 0.000000000000001 |
| Cumulative fees | less than $0.0000000001 |
| Cash | less than $0.00000000011 |
| Distribution receivables | less than $0.00000000002 |
| Daily distribution accruals / payments | less than $0.00000000002 |
| Rebalance / reinvestment fees | less than $0.00000000001 |
| Individual ETF share counts | less than 0.00000000004 shares |
| Individual ETF portfolio weights | less than 0.000000000000001 |

The largest ending-NAV difference was approximately $0.0000000091 (100% QQQ). All 11 predefined event-window peak/trough values and return/drawdown calculations also matched to floating-point precision; maximum event return/drawdown difference was below 0.000000000000001.

## Synthetic transition checks
A separate controlled rebalance sequence tested:
- 100% SPY → 25% QQQ / 75% SPY
- 25% QQQ → 50% QQQ / 50% SPY
- 50% QQQ → 100% SPY
- 100% SPY → 75% IEF / 25% XLP
- Defensive → 25% QQQ / 75% SPY

Each transition produced target weights within floating-point precision and fees equal to 5 bps of gross traded notional. This specifically verifies that a 25%↔50% change is treated as a real rebalance, not ignored because both target states contain SPY and QQQ.

## Interpretation
The first-engine fixed-sizing comparison is now strongly corroborated at the portfolio-calculation level. The observed trade-off remains:
- 25% QQQ is the balanced challenger: higher ending wealth and CAGR than Candidate A, and a modestly shallower maximum drawdown, while Sharpe is slightly lower.
- 50% QQQ adds more ending wealth and CAGR but has a slightly deeper maximum drawdown and more volatility.
- 100% QQQ has the highest terminal wealth and CAGR, but the weakest drawdown and Sharpe profile.

This does not establish that 25% QQQ is a universally superior allocation. The result is a historical comparison under the frozen rules and specified data/accounting assumptions.

## Remaining audit work
1. Run the independent implementation directly from the pinned normalized issuer distribution input, not the first-run entitlement output.
2. Retain the independent source code, source hashes, complete second-engine daily/trade/distribution ledgers, synthetic test outputs and manifest as a versioned artifact.
3. Resolve or continue to quarantine the two secondary-only QQQ distribution claims (2010-06-25 and 2011-12-27) pending issuer/SEC evidence.
4. Keep the model unchanged until the source-level audit is complete.

## Decision
The independent portfolio-engine reproduction passed for all four sizing variants. The fixed-sizing results are materially more credible than they were after the first engine alone, but the audit is not yet final at the raw distribution-source layer. No model is promoted and no strategy rules are changed.
