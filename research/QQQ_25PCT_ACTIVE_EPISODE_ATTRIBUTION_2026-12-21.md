# QQQ 25% Overlay — Active-Episode Attribution
**Date:** 2026-12-21  
**Period:** 2007-01-03 through 2026-12-14  
**Source:** Retained primary explicit-cashflow daily portfolio ledger.

## Question
When the 25% QQQ overlay is actually active, which contiguous episodes generated its relative gains and losses versus frozen Candidate A?

## Method
Use the daily `daily_return` field for Candidate A and the fixed 25% QQQ challenger. Identify each contiguous run of dates where the 25% strategy's `target_state` is `OTHER` (the portfolio state corresponding to 25% QQQ / 75% SPY). For each run, sum:
`100 × [ln(1 + daily return of QQQ_25%) − ln(1 + daily return of Candidate A)]`.
This is a cumulative log-return difference in percentage points. Episodes are separated whenever the strategy leaves the overlay state. The calculation uses identical dates and the existing primary-ledger accounting, including fees and distributions.

## All 16 overlay episodes

| Start | End | Trading days | Relative log-return contribution (pp) |
|---|---|---:|---:|
| 2009-05-01 | 2009-06-30 | 42 | +0.129 |
| 2009-09-01 | 2010-07-30 | 230 | +1.186 |
| 2010-11-01 | 2011-08-31 | 211 | +0.391 |
| 2012-07-02 | 2012-10-31 | 84 | -0.660 |
| 2013-09-03 | 2014-03-31 | 145 | +0.368 |
| 2014-08-01 | 2014-09-30 | 42 | +0.396 |
| 2015-03-02 | 2015-09-30 | 149 | +0.568 |
| 2015-11-02 | 2015-12-31 | 42 | +0.076 |
| 2017-06-01 | 2017-06-30 | 22 | -0.758 |
| 2018-03-01 | 2018-10-31 | 171 | +0.232 |
| 2019-12-02 | 2020-01-31 | 42 | +1.032 |
| 2020-05-01 | 2022-01-31 | 442 | +1.388 |
| 2023-04-03 | 2023-04-28 | 19 | -0.158 |
| 2023-06-01 | 2024-07-31 | 293 | +0.443 |
| 2025-07-01 | 2025-10-31 | 87 | +0.809 |
| 2026-06-01 | 2026-07-31 | 43 | -1.472 |

## Summary
- Overlay active for **2,064 of 5,019 trading days** in the retained ledger.
- **12 of 16** contiguous episodes had positive relative log-return contribution; 4 were negative.
- Sum of overlay-state contributions: **+3.969 percentage points**.
- On dates outside the overlay state, the 25% strategy's relative log-return contribution versus Candidate A summed to approximately **-0.212 percentage points**.
- Full-period relative log-return difference: **+3.757 percentage points**, consistent with the approximately 3.83% relative terminal-wealth advantage.

## Interpretation
The overlay's net contribution is positive, but not uniformly so. The most material negative episode is June–July 2026 (-1.472 pp), followed by June 2017 (-0.758 pp) and July–October 2012 (-0.660 pp). The largest positive episodes were September 2009–July 2010 (+1.186 pp), December 2019–January 2020 (+1.032 pp), and July–October 2025 (+0.809 pp).

The long 2020–January 2022 episode is positive in aggregate (+1.388 pp), but it spans both a strong recovery and the subsequent 2021/early-2022 market environment. It should not be interpreted as proof that the overlay is reliably protective or predictive in every subperiod.

The pattern suggests the overlay's contribution depends materially on the timing of its entry and exit states. This supports further analysis of transition timing within the existing RSI leadership rule, but does **not** justify adding a delay, threshold, or new indicator: episode counts are small, windows are regime-dependent, and this is an in-sample descriptive decomposition.

## Decision
Keep Candidate A and B frozen. Retain 25% QQQ as a challenger only. Do not promote a new transition rule based on these 16 episodes. The next valid question is whether the existing month-end RSI leadership signal's entry and exit transitions can be characterized with out-of-sample evidence, while preserving the frozen rules and avoiding parameter fitting.

## Limitation
This is an attribution of the primary run's daily ledger, not a new independent source-to-portfolio audit. It inherits the primary run's normalized distribution evidence and accounting assumptions.
