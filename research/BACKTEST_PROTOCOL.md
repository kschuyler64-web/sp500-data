# Backtest Protocol — Frozen Leading Candidate A

## Frozen control model

- Monthly completed-month SPY adjusted-close / XLU adjusted-close ratio.
- Compare with ratio 10 completed months earlier.
- Ratio higher: 100% SPY.
- Ratio equal or lower: 75% IEF / 25% XLP.
- Execute at next common trading-session open.
- Standard comparison cost: 5 bps per traded side.
- Initial capital: $100,000.

No change to these rules without explicit user authorization. Every proposed change is an isolated challenger.

## Comparison requirements

1. Run the unchanged baseline and challenger on identical dates and data snapshots.
2. Use completed month-end signals only; no partial-month signal and no look-ahead.
3. Execute at next common-session open. Signal availability must precede execution.
4. Align strategy and buy-and-hold benchmark first investment date, execution price, valuation dates, and costs.
5. Apply the same 5-bps-per-traded-side convention to both portfolios. If a separate cost sensitivity is requested, label it separately.
6. Preserve exact input source, date range, source/basis by ticker, file hashes, corporate-action ledger, script path, commit SHA, workflow run, artifact ID, and validation outputs.
7. Do not forward-fill missing market bars. Use an independent expected exchange-session calendar where possible.
8. Preserve the signal definition as adjusted-close ratio momentum. Do not silently convert it to price-only momentum.
9. Explicitly distinguish price returns, total returns, and cash distributions; never double-count distributions.
10. Label evidence: CONFIRMED, CALCULATED, REPORTED, PROXY, PENDING, BLOCKED, CONFLICTING, SUPERSEDED, ARCHIVED.

## Report minimums

- Ending value and CAGR.
- Maximum drawdown and volatility.
- Sharpe/Sortino only with clearly stated risk-free/target convention.
- Turnover and modeled transaction costs.
- Time in each allocation state.
- Drawdown and recovery episodes if relevant to the user's specific question.
- Full-sample and holdout results only where the split is predeclared and not contaminated by prior tuning.
- Exact limitations and unresolved input discrepancies.

Do not create broad exploratory matrices or add indicators unless specifically requested. A diagnostic should answer one question. Preserve the control model unchanged.


## Standard supplemental exit-overlay framework (approved 2026-12-08)

This framework applies to sequential tests of candidate exit indicators. It does not alter Candidate A and is not a live allocation rule.

1. Run unchanged Leading Candidate A as the matched control.
2. A supplemental indicator may force the existing defensive allocation only when Candidate A otherwise signals risk-on.
3. The supplemental indicator has no reentry authority.
4. After a supplemental exit, remain defensive while Candidate A continues to signal risk-on.
5. Candidate A's own subsequent defensive signal clears the overlay latch. A later Candidate A risk-on signal reenters under Candidate A's original rules.
6. Signals use completed period data and execute at the next common XNYS session open.
7. Use $100,000 starting capital, 5 bps per traded side, same data snapshot, common calendar, execution, accounting, and date range for control and challenger.
8. Test one theory at a time. Report full-sample wealth/CAGR, max drawdown, volatility, Sharpe (rf=0), turnover, allocation changes, defensive time, and selected correction-window results. Recommend include/exclude based on actual portfolio consequences.
9. Do not tune alternate thresholds, add confirmation rules, or devise a new reentry mechanism unless explicitly authorized.
10. A rejected overlay does not alter Candidate A. Preserve it as rejected and move to the next theory only after the user approves.

The first implementation tested under this framework (negative one-month SPY/XLU ratio return) was excluded: it materially reduced CAGR/ending wealth while improving maximum drawdown by only 0.18 percentage points. See research/SHORT_TERM_RELATIVE_MOMENTUM_EXIT_OVERLAY_REPORT_2026-12-08.md.
