# QQQ VIX-Conditional Sizing: Switch-Level Attribution
**Date:** 2026-12-21  
**Status:** Diagnostic only; does not validate the dynamic portfolio.

## Question
When the fixed VIX20 threshold changes the QQQ overlay bucket between 25% and 50%, do subsequent QQQ-versus-SPY returns tend to favor the allocation change?

## Frozen diagnostic specification
- Eligible only when frozen Candidate A is risk-on and monthly QQQ RSI(14) is strictly greater than SPY RSI(14).
- VIX20 = 100 × (VIX close at signal date / VIX close 20 XNYS sessions earlier − 1).
- Fixed threshold: −3.4826587624107286%, unchanged.
- VIX20 at or below threshold selects 50% QQQ / 50% SPY; otherwise 25% QQQ / 75% SPY.
- A switch is counted only when the selected bucket differs from the previous eligible observation. Initial assignment is not a switch.
- Forward returns use the pinned daily adjusted-close snapshot, sampled at the last available joint SPY/QQQ session of each month. Returns are measured from signal month-end to the corresponding 1-, 3-, or 6-month month-end.

## Data and sample
- 98 eligible observations, April 2009–June 2026.
- 65 bucket switches: 32 increases from 25% to 50%, and 33 reductions from 50% to 25%.
- 38 of 65 switches were followed by a different bucket at the next eligible observation.
- Forward horizons are available for all 65 switches.

## Results
A switch is labeled directionally helpful when the subsequent QQQ-minus-SPY return has the sign favored by the change: positive after 25%→50%, negative after 50%→25%. Harmful is the opposite.

| Forward horizon | Directionally helpful | Directionally harmful | Mean QQQ−SPY return | Mean signed 25%-sleeve effect |
|---|---:|---:|---:|---:|
| 1 month | 30 / 65 (46.2%) | 35 / 65 (53.8%) | +0.152 pp | +0.067 pp |
| 3 months | 30 / 65 (46.2%) | 35 / 65 (53.8%) | +0.376 pp | +0.009 pp |
| 6 months | 31 / 65 (47.7%) | 34 / 65 (52.3%) | −0.033 pp | −0.049 pp |

The signed sleeve effect is +25% × (QQQ−SPY) for a 25%→50% increase and −25% × (QQQ−SPY) for a 50%→25% reduction. It is a simple relative-return attribution, not a full portfolio return calculation.

### Subperiod check
| Horizon | Period | Helpful switches | Mean signed 25%-sleeve effect |
|---|---|---:|---:|
| 1 month | 2009–2018 | 15 / 38 | −0.022 pp |
| 1 month | 2019–2026 | 15 / 27 | +0.192 pp |
| 3 months | 2009–2018 | 17 / 38 | +0.035 pp |
| 3 months | 2019–2026 | 13 / 27 | −0.029 pp |
| 6 months | 2009–2018 | 17 / 38 | −0.107 pp |
| 6 months | 2019–2026 | 14 / 27 | +0.033 pp |

## Interpretation
1. The switch direction was not more often correct than incorrect at any tested horizon.
2. The average signed relative-return contribution was close to zero at 3 months and slightly negative at 6 months. The small positive 1-month mean did not persist consistently across subperiods.
3. Subperiod signs vary. There is no stable evidence here that the threshold reliably times changes in QQQ leadership.
4. The 65 observations are not independent: forward windows overlap, and many switches cluster closely together. These counts and averages are descriptive, not statistical significance tests.
5. This diagnostic excludes full portfolio compounding, actual allocation path interactions, transaction costs, distributions/cash handling, and drawdown/volatility effects. It cannot establish whether the dynamic strategy beats either fixed sizing control.

## Research decision
**Do not promote the VIX-conditional sizing rule.** The switch-level evidence is weak and inconsistent, while the observed bucket churn is high. Keep Candidates A and B and the fixed 25%/50% controls unchanged. If the dynamic rule is revisited, it first needs a reproducible explicit-cashflow portfolio run and independent implementation validation; do not infer the earlier unverified dynamic portfolio figures from this diagnostic.

## Reproducibility inputs
- Signal source: retained `monthly_signal_ledger.csv` from the fixed-sizing explicit-cashflow audit.
- Price source: `five_etf_daily_ohlc_actions_1995-01-01_2026-12-14.csv` in the audit's independent snapshot.
- VIX source: archived XNYS-only CBOE VIX close series.
- Threshold: fixed at −3.4826587624107286%; no optimization performed.
