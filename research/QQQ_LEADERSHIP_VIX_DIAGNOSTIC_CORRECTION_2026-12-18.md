# Correction Addendum — QQQ Leadership VIX Diagnostic — 2026-12-18

## Why this addendum exists
A local reproduction was run directly from the archived signal ledger, the pinned five-ETF daily snapshot, and the official CBOE XNYS VIX history. It found that several forward-return figures in the initial diagnostic report were not reproduced exactly. The initial report's holdout means must not be relied upon.

## Reproduction method
- Signal ledger: artifact 17265312724, `monthly_signal_ledger.csv`.
- Price data: same run's `five_etf_daily_ohlc_actions_1995-01-01_2026-12-14.csv`, using adjusted-close monthly observations.
- VIX: artifact 17163648041, `cboe_vix_xnys_only.csv`.
- Eligible months: base_risk_on=true and QQQ_leads_SPY=true; 98 rows, 2009-04-30 through 2026-06-30.
- VIX 20-session percentage change: 100 * (VIX_t / VIX_t-20 - 1), measured at signal month-end.
- Forward relative return: QQQ adjusted-close total return minus SPY adjusted-close total return over 1, 3 or 6 monthly periods after signal month-end.
- Fixed cutoff: training-period (2009–2018) median VIX 20-session change, -3.4826587624%.

## Reproduced correlations
Spearman correlation of VIX feature with future QQQ-minus-SPY return:
| Feature | 1 month | 3 months | 6 months |
|---|---:|---:|---:|
| VIX close | -0.098 | +0.056 | +0.092 |
| 20-session VIX % change | -0.115 | -0.155 | -0.036 |

For VIX 20-session percentage change:
| Period | N | At/below cutoff: 3m | Above cutoff: 3m | At/below cutoff: 6m | Above cutoff: 6m |
|---|---:|---:|---:|---:|---:|
| 2009–2018 | 54 | +1.02% | +0.75% | +1.46% | +0.80% |
| 2019–2026 | 44 | +1.49% | -0.20% | +1.47% | -1.06% |

The reproduced 2019–2026 separation is larger than the initial report claimed, but it remains a small sample with overlapping forward windows. It is a hypothesis, not proof.

## Disposition
The qualitative hypothesis remains worth one controlled portfolio test, but the prior report's numeric values are superseded by this addendum. Do not quote the initial report's holdout values. Before the portfolio test, implement the VIX-dependent 25%/50% allocation in the explicit-cashflow engine and ensure allocation-state detection recognizes changes between 25% and 50% even when both are partial QQQ allocations. Keep Candidate A and fixed 25%, 50%, and 100% controls unchanged. No cutoff tuning.
