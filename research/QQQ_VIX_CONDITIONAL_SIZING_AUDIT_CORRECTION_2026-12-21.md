# Correction: VIX-Conditional QQQ Sizing Preliminary Results
**Date:** 2026-12-21  
**Status:** Audit hold — dynamic portfolio figures not independently reproducible from retained artifacts

## Why this correction is necessary

The report `research/QQQ_VIX_CONDITIONAL_SIZING_EXPLICIT_CASHFLOW_PRELIMINARY_2026-12-21.md` contains a five-strategy table and states that a second implementation reproduced the four fixed-sizing controls. On reinspection, the repository contains the original fixed-sizing engine and its fixed-sizing artifact, but no committed dynamic VIX implementation, dynamic output artifact, or reproducible second-engine source supporting the reported VIX-conditional portfolio row.

The dynamic figures ($883,369 ending value, 11.54% CAGR, -17.19% maximum drawdown, 0.923 Sharpe, $19,569 fees), the 101 allocation-state changes, and the time-split results therefore cannot currently be independently verified from the retained executable research record. They must be treated as **unverified preliminary claims**, not validated findings. This correction supersedes those figures for decision-making until a reproducible run is retained.

## What remains verified

The original explicit-cashflow artifact for run 50383327381 / artifact 17265312724 contains the four fixed-sizing controls. Its `summary.json` reports:

| Strategy | Ending value | CAGR | Maximum drawdown | Annualized volatility | Sharpe (rf=0) | Fees |
|---|---:|---:|---:|---:|---:|---:|
| Candidate A | $809,342.01 | 11.053% | -17.317% | 12.277% | 0.920 | $10,822.22 |
| Fixed 25% QQQ | $840,327.85 | 11.263% | -16.569% | 12.588% | 0.915 | $12,775.44 |
| Fixed 50% QQQ | $871,651.51 | 11.467% | -17.447% | 13.022% | 0.903 | $14,856.69 |
| Fixed 100% QQQ | $935,121.67 | 11.860% | -19.232% | 14.185% | 0.865 | $19,422.35 |

All four runs have 5,019 daily observations from 2007-01-03 through 2026-12-14, zero unpaid terminal receivables, and no NAV bridge rows above $1e-6. The maximum absolute NAV bridge residual reported is $2e-10. The signal reproduction check reports zero base-signal and QQQ-lead decision mismatches over 239 overlapping completed months.

These checks validate internal reconciliation of that first engine run; they do not constitute an independent second-engine audit.

## Required work before any VIX-conditional conclusion

1. Implement and retain a reproducible dynamic engine using the exact archived monthly signal ledger, pinned CBOE VIX series, price snapshot, and **normalized issuer distribution source directly**.
2. Include dynamic 25% and 50% QQQ weights as distinct target states; prove both transition directions trigger next-session-open rebalances.
3. Add synthetic tests for 25%→50%, 50%→25%, risk-on→risk-off, and QQQ-leader loss, with exact 5-bps-per-side fee checks.
4. Save source, run manifest, all daily/trade/distribution/event ledgers, summary and test outputs as a versioned artifact.
5. Compare all five strategies on identical dates and accounting, including event windows and turnover. Do not tune the fixed -3.4826587624% VIX threshold.
6. Only then assess whether the VIX challenger merits further holdout scrutiny.

## Research decision

Candidate A and the fixed 25%, 50%, and 100% QQQ sizing results remain the only portfolio results supported by the retained explicit-cashflow artifact. No model is promoted or changed. The VIX-conditional idea remains an unvalidated challenger, not a rejected hypothesis.
