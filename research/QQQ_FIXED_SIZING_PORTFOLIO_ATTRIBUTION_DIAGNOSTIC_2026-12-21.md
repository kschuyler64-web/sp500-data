# Fixed QQQ Sizing — Portfolio Attribution Diagnostic
**Date:** 2026-12-21  
**Period:** 2007-01-03 through 2026-12-14  
**Status:** Descriptive attribution from the retained primary explicit-cashflow portfolio ledger; not a new optimized model or final source-ingestion audit.

## Purpose
Explain where the fixed 25%, 50% and 100% QQQ overlays gained or lost relative to frozen Candidate A, without changing parameters or signals.

## Results retained from the primary explicit-cashflow run

| Strategy | Ending value | CAGR | Max drawdown | Ann. volatility | Sharpe (rf=0) |
|---|---:|---:|---:|---:|---:|
| Candidate A | $809,342 | 11.053% | -17.317% | 12.277% | 0.920 |
| 25% QQQ | $840,328 | 11.263% | -16.569% | 12.588% | 0.915 |
| 50% QQQ | $871,652 | 11.467% | -17.447% | 13.022% | 0.903 |
| 100% QQQ | $935,122 | 11.860% | -19.232% | 14.185% | 0.865 |

## Attribution method
For each strategy, calculate daily log-return excess relative to Candidate A:
`ln(1 + r_strategy) - ln(1 + r_A)`.
Sum by calendar year and by the 25% portfolio's allocation state. This is a descriptive compounding attribution, not a causal estimate. Daily return streams are compared over identical dates and use the retained portfolio ledger, which includes its explicit distribution and fee accounting.

## Where the 25% overlay's relative advantage came from
Annual cumulative log-return excess of 25% QQQ versus Candidate A (percentage points, rounded):

| Year | Log-return excess |
|---|---:|
| 2009 | +1.18 |
| 2010 | -0.38 |
| 2011 | +0.90 |
| 2012 | -0.58 |
| 2013 | +0.72 |
| 2014 | +0.03 |
| 2015 | +0.63 |
| 2016 | -0.13 |
| 2017 | -0.78 |
| 2018 | +0.18 |
| 2019 | +0.26 |
| 2020 | +3.43 |
| 2021 | -0.27 |
| 2022 | -0.97 |
| 2023 | +0.53 |
| 2024 | -0.34 |
| 2025 | +0.92 |
| 2026 | -1.56 |

The advantage is not evenly distributed. 2020 is the standout positive year. 2026 is a notable negative year; 2022 also detracted. This concentration means the apparent advantage should not be described as a stable annual premium.

## Attribution by portfolio state
Summed daily log-return excess of the 25% strategy versus Candidate A:

- Days in the 25% QQQ / 75% SPY overlay state (labelled `OTHER` in the primary ledger): **+3.969 percentage points**.
- Days in defensive IEF/XLP: **-0.121 percentage points**.
- Days in 100% SPY: **-0.091 percentage points**.

The small negative excess in non-QQQ states is consistent with path and fee differences; it is not evidence of a separate signal effect. The bulk of relative gain is earned while the partial QQQ overlay is active.

## Frozen correction-window comparison
Peak-to-trough returns from the existing 11-event ledger (percent):

| Event | Candidate A | 25% QQQ | 50% QQQ | 100% QQQ |
|---|---:|---:|---:|---:|
| Great Recession | -3.99 | -3.99 | -3.99 | -3.99 |
| 2015 correction | -11.86 | -11.67 | -11.48 | -11.09 |
| 2015–16 correction | -1.02 | -1.05 | -1.09 | -1.15 |
| 2018 volatility shock | -10.10 | -10.10 | -10.10 | -10.10 |
| 2018 Q4 decline | -7.17 | -7.35 | -7.53 | -7.89 |
| COVID decline | -1.37 | -1.37 | -1.37 | -1.37 |
| 2022 bear market | -14.06 | -14.97 | -15.84 | -17.45 |
| 2023 correction | -9.94 | -9.92 | -9.90 | -9.86 |
| 2025 correction | +0.52 | +0.52 | +0.52 | +0.52 |
| 2026 correction 1 | -8.87 | -8.87 | -8.87 | -8.87 |
| 2026 correction 2 | -11.45 | -11.45 | -11.45 | -11.45 |

The 25% overlay modestly improved the full-sample maximum drawdown, but it did **not** improve every correction window. It worsened the 2018 Q4 and 2022 windows. It performed somewhat better than Candidate A in the 2015 and 2023 windows. Several events show identical results because the portfolios shared the same defensive or SPY exposure during those windows.

## Interpretation
1. The 25% overlay's terminal wealth advantage is modest (+$30,986) and concentrated, particularly in 2020, rather than broadly positive in every market environment.
2. The 25% version improved full-sample maximum drawdown by about 0.75 percentage points versus Candidate A, but annualized volatility rose and Sharpe declined slightly.
3. The 50% version increased terminal wealth further but had a slightly worse maximum drawdown than Candidate A.
4. The 100% version delivered the most terminal wealth but the weakest risk-adjusted profile of the four.
5. This reinforces 25% as the most balanced challenger, not as an approved replacement or proven superior strategy.

## Audit limitation and next step
This report uses the retained primary explicit-cashflow ledger. The separate portfolio-engine reproduction is a useful cross-check, but its common distribution-event input was taken from the retained primary event schedule. A fully independent source-to-portfolio audit still requires direct ingestion of the normalized issuer distribution file and reconciliation of raw distribution rows, entitlement shares, receivables, payable dates, reinvestments and terminal balances. No new indicator or sizing threshold is warranted by this attribution.
