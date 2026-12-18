# QQQ Leadership-Quality Breadth Diagnostic — 2026-12-18

## Scope
This is a diagnostic overlay study for the frozen original Leading Candidate A and B only. It does not change either model, and it does not authorize a new standalone breadth strategy.

Question: after Candidate A is risk-on and QQQ has already established 14-month monthly RSI leadership over SPY, does point-in-time S&P 500 breadth identify months when QQQ is more likely to continue outperforming SPY?

## Frozen inputs and timing
- Signal sample and QQQ-lead flags: explicit-cashflow audit run 50383327381, monthly_signal_ledger.csv.
- Breadth: point-in-time membership breadth archive from artifact 16189120206; 2007–2026 coverage; only rows with the 200-day breadth coverage flag passed.
- Breadth features observed at completed month-end, before next-session execution: percentage above 20-day, 50-day and 200-day averages; 20-session change in 50-day and 200-day breadth; percentage within 1% of 52-week low.
- QQQ/SPY forward relative return calculated from monthly adjusted-close total-return series as QQQ return minus SPY return over the next 1, 3 and 6 calendar months. This is a predictive diagnostic, not a portfolio backtest.
- Eligible observations: 98 completed months, April 2009–June 2026, where Candidate A was risk-on and QQQ RSI strictly led SPY. The 2007–early 2009 periods are absent because eligible breadth coverage / RSI leadership conditions did not produce qualifying observations.

## Main results

### Rank correlations across all 98 eligible months
| Breadth feature | 1-month relative return | 3-month | 6-month |
|---|---:|---:|---:|
| % above 20-day average | +0.078 | +0.033 | +0.009 |
| % above 50-day average | +0.026 | -0.113 | -0.010 |
| % above 200-day average | -0.027 | -0.120 | +0.102 |
| 20-session change in 50-day breadth | +0.135 | +0.043 | -0.098 |
| 20-session change in 200-day breadth | +0.085 | -0.095 | -0.117 |
| % within 1% of 52-week low | -0.096 | -0.102 | -0.103 |

No breadth measure had a strong, stable monotonic relationship with subsequent QQQ outperformance.

### Time-split stability
A simple time split was used as a stability diagnostic, not as a tuned model: 2009–2018 (54 observations) and 2019–2026 (44 observations).

The relationship changed sign across periods:
- % above 50-day average: Spearman correlation with 3-month QQQ relative return was -0.355 in 2009–2018 but +0.141 in 2019–2026; for 6-month returns, -0.302 versus +0.302.
- 20-session change in 200-day breadth: 3-month correlation was -0.262 in the earlier period and +0.090 in the later period; 6-month correlation was -0.405 versus +0.182.
- % above 20-day average was modestly positive in the later period (+0.224 at 3 months; +0.281 at 6 months) but not in the earlier period (-0.121; -0.271).

Using the earlier-period median of % above 50-day average (62.5%) as a fixed split:
- In the 2019–2026 holdout, above-median breadth months had average QQQ-minus-SPY relative returns of +1.94 percentage points over 3 months and +2.56 points over 6 months.
- Below-median breadth months had -0.42 points over 3 months and -2.08 points over 6 months.
- But in the earlier period, the relationship was reversed: above-median months averaged -0.19 points over 3 months and +0.09 points over 6 months, versus +1.60 and +2.09 points below the median.

This is a material regime reversal, not a robust threshold rule.

## Decision
**NOT PROMOTED. No portfolio test.**

The 50-day breadth level looks directionally promising in the 2019–2026 split, but its sign reverses in the earlier sample. Other breadth measures are similarly weak or unstable. The 200-day breadth level and change should not be reused as a hidden route back to the previously rejected 200-day breadth exit overlay.

The sample is only 98 leadership months, and 3- and 6-month forward returns overlap, so observations are not independent. This screen cannot support a reliable 50%-versus-25% QQQ allocation rule.

## Next research within the authorized scope
The next distinct candidate should be a simple volatility-state descriptor of QQQ leadership (e.g., contemporaneous VIX level and short-term change), tested only for incremental ability to distinguish subsequent QQQ-versus-SPY relative returns within the same 98 eligible months. The prior VIX-implied-minus-realized-variance screen was not promoted as a SPY correction predictor; it must not be represented as validated here. No portfolio backtest unless the diagnostic shows stable out-of-sample separation.

## Reproducibility and caveats
- Breadth source artifact: workflow run 48106082874, artifact 16189120206.
- QQQ sizing / signal artifact: workflow run 50383327381, artifact 17265312724.
- Explicit-cashflow sizing engine limitations remain: first engine run; independent second implementation and full end-to-end synthetic tests outstanding; two secondary-only QQQ distribution claims excluded pending issuer/SEC evidence; fractional shares and zero interest on temporary distribution cash/receivables.
- This diagnostic uses adjusted-close monthly ETF returns for relative-performance labels. It is not the explicit position-level portfolio accounting engine and does not calculate fees or allocation returns.
