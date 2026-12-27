# Prospective shadow comparison protocol — prepared 2026-12-27

## Purpose

Test whether the fixed 25% QQQ sizing challenger provides a repeatable improvement over the frozen controls after the historical audit has been independently reproduced. This is a paper/shadow comparison only; it does not authorize actual portfolio changes.

## Frozen strategies

All use the same common price observations, month-end information cutoff, next-common-XNYS-session-open execution convention, $100,000 shadow starting capital, and 5 basis points per traded side.

1. **Candidate A:** frozen SPY/XLU 10-month total-return relative-strength rule. If SPY/XLU ratio is higher than 10 completed months earlier, target 100% SPY. Otherwise target 75% IEF / 25% XLP.
2. **Candidate B:** Candidate A unchanged. Only while Candidate A is risk-on, if 14-month monthly Wilder RSI(QQQ) is strictly greater than RSI(SPY), target 100% QQQ; otherwise 100% SPY. Defensive Candidate A allocation remains 75% IEF / 25% XLP.
3. **25% QQQ challenger:** Candidate A unchanged. While Candidate A is risk-on and QQQ RSI leads SPY, target 75% SPY / 25% QQQ. Otherwise target 100% SPY. Defensive allocation remains 75% IEF / 25% XLP.
4. **50% QQQ challenger:** same as the 25% challenger, but target 50% SPY / 50% QQQ while QQQ RSI leads.
5. **SPY buy-and-hold benchmark:** 100% SPY throughout.

No other assets, indicators, thresholds, overlays, or discretionary news inputs are permitted in this comparison.

## Initialization and first observation

- Use the first completed calendar month-end after this protocol is adopted.
- At shadow inception, each strategy and benchmark begins with $100,000 and 100% SPY holdings.
- Calculate each strategy's signal using data available through that completed month-end.
- Execute any resulting target change at the next common XNYS session open.
- Use the same price snapshot and point-in-time distributions for all strategies. Do not backfill shadow returns using earlier historical performance.
- The first shadow return begins from the common $100,000 inception NAV; no historical model NAV is carried forward.

## Monthly process

1. Archive the raw price and normalized issuer distribution inputs and their SHA-256 hashes.
2. Record completed month-end SPY, XLU, QQQ, IEF and XLP total-return series used for signal calculations.
3. Record Candidate A's 10-month SPY/XLU ratio change and risk-on/defensive decision.
4. Record monthly Wilder RSI(14) for SPY and QQQ, the strict leadership comparison, and the resulting target allocation for each strategy.
5. Record the next common XNYS execution session and opening prices.
6. Execute only when the target allocation state changes. Do not rebalance drifted positions merely because a new month has arrived if the target state is unchanged.
7. Record every trade, shares, gross notional, 5-bps fee, holdings, cash, dividend receivables, payable-date reinvestments, NAV, daily return, and drawdown.
8. Preserve the signal as originally recorded. Never revise historical signals or execution assumptions retrospectively.

## Required monthly and cumulative reporting

- Ending NAV and cumulative return from shadow inception.
- CAGR only after a full year of prospective observations.
- Maximum drawdown and current drawdown.
- Annualized volatility and Sharpe ratio (rf=0), with observation count.
- Total fees, turnover, allocation-state changes, and average asset weights.
- Relative return versus Candidate A and SPY buy-and-hold.
- Performance by calendar year once available.
- Distribution and NAV bridge reconciliation.
- Missing observations, data corrections, and any source exceptions.

## Review schedule and decision discipline

- Do not evaluate the challenger based on one or two favorable months.
- First formal review after 12 completed months; this is an interim checkpoint, not automatic approval.
- Prefer at least 24–36 months and materially different market conditions before considering a model change.
- Do not change Candidate A or B. Do not optimize QQQ sizing or RSI thresholds during the shadow period.
- A challenger can remain unapproved or be rejected even if its terminal value is higher; consider drawdown, volatility, Sharpe, turnover, and performance consistency together.
- Any change to a rule requires a new version, a documented hypothesis, and a separate prospective track. Do not overwrite this frozen protocol.

## Current status

Protocol prepared; no prospective observation has yet been recorded. The historical fixed-sizing audit through 2026-12-14 is separate from this prospective test.
