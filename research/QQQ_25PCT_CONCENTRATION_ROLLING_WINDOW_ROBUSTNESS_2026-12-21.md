# QQQ 25% Overlay — Concentration and Rolling-Window Robustness
**Date:** 2026-12-21  
**Data:** Retained primary explicit-cashflow daily portfolio ledger, 2007-01-03 to 2026-12-14  
**Status:** Descriptive robustness diagnostic. No model parameters changed.

## Question
Does the 25% QQQ overlay's relative advantage over frozen Candidate A persist across different start dates, or is it primarily the result of a small number of unusually favorable periods?

## Full-period relative wealth
The 25% QQQ portfolio finished at $840,327.85 versus $809,342.01 for Candidate A. Its relative terminal wealth advantage was approximately 3.83% (the cumulative difference in log returns was 3.757 percentage points).

## Leave-one-calendar-year-out check
I removed each calendar year in turn from both daily return streams, compounded the remaining daily returns in sequence, and compared the resulting relative wealth. This is a diagnostic rather than a tradable strategy because it deletes a year from the historical path.

| Omitted year | 25% QQQ relative wealth vs Candidate A |
|---|---:|
| 2020 | +0.33% |
| 2022 | +4.84% |
| 2026 | +5.46% |
| 2009 | +2.61% |
| 2015 | +3.18% |

**Interpretation:** 2020 is unusually influential. Removing it reduces the full-period relative advantage from about 3.83% to about 0.33%. The 25% overlay therefore has not demonstrated a large, broadly distributed edge independent of 2020. Removing 2022 or 2026 increases the relative advantage because those were detracting periods.

## Rolling-window relative CAGR
For every available daily start date with a complete subsequent 3- or 5-year window, I calculated the annualized relative wealth growth of 25% QQQ versus Candidate A.

| Window | Complete windows | Windows with 25% QQQ ahead | Median annualized relative growth | Worst | Best |
|---|---:|---:|---:|---:|---:|
| 3 years | 4,268 | 72.6% | +0.224 pp | -0.591 pp | +1.509 pp |
| 5 years | 3,765 | 88.5% | +0.271 pp | -0.470 pp | +0.784 pp |

These windows overlap heavily and are not independent observations. The percentages must not be interpreted as statistical confidence or a probability of future outperformance. They do show that the small relative advantage is present in many rolling 5-year windows, while some 3-year windows materially lag.

## Annual concentration
The 25% overlay's cumulative log-return excess by calendar year is positive in 10 of the 18 years with nonzero differences and negative in 8. The largest positive contribution was 2020 (+3.425 log-return percentage points); notable negative years include 2022 (-0.970) and 2026 (-1.562). The full annual breakdown is retained in the prior portfolio attribution report.

## Decision
- The 25% challenger has a modest full-period wealth advantage and a slightly better full-period maximum drawdown than Candidate A.
- Its edge is sensitive to 2020: without that year, the remaining compounded relative advantage is close to flat.
- Rolling 5-year windows are usually positive but the median annualized relative advantage is only about 0.27 percentage points, and the windows overlap.
- This is not strong enough to approve a model change. Keep Candidate A and B frozen; retain 25% QQQ as a challenger only.
- No additional indicator, VIX threshold, or RSI rollover rule is justified by this test.

## Limitations
This diagnostic uses the primary run's daily portfolio ledger and inherits its source and accounting assumptions. It is not a new independent engine run. A complete second-engine source-to-portfolio audit still requires direct ingestion and reconciliation of the normalized issuer distribution source, not reuse of the primary run's event schedule.
