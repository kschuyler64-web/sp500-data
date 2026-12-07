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
