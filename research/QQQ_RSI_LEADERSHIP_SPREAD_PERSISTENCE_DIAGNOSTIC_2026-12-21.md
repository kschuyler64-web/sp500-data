# QQQ RSI Leadership Spread: Persistence and Rollover Diagnostic
**Date:** 2026-12-21  
**Status:** Exploratory diagnostic only; no model change.

## Question
Within the existing eligible QQQ-leadership months, does the change in the 14-month monthly Wilder RSI spread (QQQ RSI minus SPY RSI) distinguish subsequent QQQ-versus-SPY relative performance?

This is a diagnostic of the existing QQQ leadership signal, not a new indicator or standalone strategy.

## Frozen scope and inputs
- Signal source: `monthly_signal_ledger.csv` from explicit-cashflow audit workflow run 50383327381.
- Price source: `five_etf_daily_ohlc_actions_1995-01-01_2026-12-14.csv` from the independent audit snapshot.
- Eligible sample: Candidate A risk-on AND QQQ RSI(14) strictly greater than SPY RSI(14).
- Eligible observations: 98 completed month-ends, April 2009–June 2026.
- Leadership spread: QQQ monthly Wilder RSI(14) minus SPY monthly Wilder RSI(14).
- One-month change: current spread minus prior completed month spread.
- Two-month consecutive decline: spread declined in each of the two most recent month-to-month changes.
- Three-month consecutive decline: spread declined in each of the three most recent month-to-month changes.
- Outcome: QQQ total-return proxy minus SPY total-return proxy over the next 1, 3, or 6 calendar months, using the pinned adjusted-close data and last available common session of each month.
- No threshold optimization or portfolio allocation changes.

## Results

### One-month change in RSI leadership spread
| Spread behavior | N | Mean forward 1m QQQ−SPY | Mean forward 3m | Mean forward 6m |
|---|---:|---:|---:|---:|
| Spread rising | 44 | −0.183 pp | +0.814 pp | +0.587 pp |
| Spread falling | 54 | +0.490 pp | +0.705 pp | +0.893 pp |

A simple one-month increase/decrease in the spread did not separate future relative returns consistently. The falling-spread group did not underperform at any of the three horizons.

### Consecutive spread declines
| Condition | N | Mean forward 1m | Mean forward 3m | Mean forward 6m |
|---|---:|---:|---:|---:|
| Two consecutive monthly declines | 26 | +0.669 pp | +0.420 pp | +0.379 pp |
| All other eligible months | 72 | +0.014 pp | +0.874 pp | +0.892 pp |
| Three consecutive monthly declines | 15 | +0.250 pp | +0.485 pp | +0.090 pp |
| All other eligible months | 83 | +0.177 pp | +0.802 pp | +0.876 pp |

Two consecutive declines were associated with weaker average 3- and 6-month relative returns than the comparison group, but not with negative average relative returns. The three-decline sample is particularly small and does not provide a reliable rule.

### Chronological split: two consecutive declines
| Horizon | 2009–2018: decline group (n=11) | 2009–2018: other | 2019–2026: decline group (n=15) | 2019–2026: other |
|---|---:|---:|---:|---:|
| 1 month | +1.062 pp | −0.052 pp | +0.381 pp | +0.112 pp |
| 3 months | +0.576 pp | +0.737 pp | +0.306 pp | +1.077 pp |
| 6 months | +1.775 pp | +0.913 pp | −0.644 pp | +0.859 pp |

The six-month relationship reverses across periods. The two-decline condition did not identify a stable leadership deterioration pattern.

## Interpretation
1. A shrinking QQQ RSI advantage is not, by itself, evidence that QQQ will underperform SPY over the next one to six months.
2. Two consecutive monthly spread declines show a modest descriptive reduction in subsequent 3- and 6-month relative performance in the full sample, but the average outcomes remain positive.
3. The 6-month subperiod result reverses direction, which is a substantial stability warning.
4. Three consecutive declines produce only 15 observations and should not be treated as sufficient evidence for a timing rule.
5. Forward windows overlap; observations are not independent. These are descriptive means, not statistical significance tests.
6. The analysis uses adjusted-close relative-return proxies and does not simulate the portfolio, execution, distributions, fees, or drawdown impact of an overlay.

## Decision
**Do not add an RSI-spread rollover gate to Candidate A or B.** The observed relationship is too weak and unstable to justify delaying QQQ exposure or restoring SPY early. Keep both candidates frozen.

The result does, however, clarify an important point: the binary RSI leadership signal is persistent, and simple weakening in the spread is not a dependable exit trigger. Further work should focus on full portfolio-level challenger tests only when a signal has a stronger, predeclared mechanism and adequate chronological stability—not on adding more RSI thresholds to this small sample.

## Reproducibility
Calculated from the two archived input files listed above. The script logic uses month-end signal rows, exact calendar-month forward endpoints, and no forward-filled missing prices. The diagnostic is not an independent implementation of the explicit-cashflow portfolio engine.
