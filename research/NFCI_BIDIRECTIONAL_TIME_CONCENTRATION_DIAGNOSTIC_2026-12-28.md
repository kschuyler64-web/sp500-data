# NFCI Bidirectional Overlay — Time-Concentration and Calendar-Year Attribution

**Date:** 2026-12-28  
**Status:** Additional descriptive diagnostic; no model change.  
**Underlying screen:** `NFCI_POINT_IN_TIME_OVERLAY_SCREEN_2026-12-28.md`

## Why this diagnostic was run

The full-sample bidirectional NFCI result is mixed: Candidate A has a very small ending-wealth advantage and Candidate B has lower ending wealth, while both show higher Sharpe. This diagnostic checks whether the measured incremental return is broadly distributed or concentrated in a small number of periods.

All figures below use the previously calculated daily NAV ledgers. They are descriptive, not new independent tests. Calendar-year figures use each year's final available NAV against the prior year's final available NAV; 2007 is the partial start year and 2026 ends on 2026-12-03, so 2026 is incomplete.

## Calendar-year active return

Active return is overlay calendar-year return minus its own baseline calendar-year return, in percentage points.

| Year | Candidate A active | Candidate B active |
|---|---:|---:|
| 2013 | -0.74 pp | -0.76 pp |
| 2014 | +0.49 pp | +0.21 pp |
| 2015 | +5.95 pp | +3.22 pp |
| 2016 | +2.01 pp | +2.57 pp |
| 2018 | -3.49 pp | -5.78 pp |
| 2020 | **-16.19 pp** | **-27.74 pp** |
| 2021 | +0.47 pp | +4.02 pp |
| 2022 | -1.20 pp | +1.97 pp |
| 2023 | -1.19 pp | +1.00 pp |
| 2026 through Dec. 3 | **+10.51 pp** | **+11.08 pp** |

Years not shown had zero or negligible active return at the displayed precision.

## Broad subperiod comparison

These are cumulative returns measured from the first available session in each interval to the last available session in that interval. Active difference is overlay cumulative return minus baseline cumulative return, in percentage points; it is not annualized.

| Period | A baseline | A overlay | A active | B baseline | B overlay | B active |
|---|---:|---:|---:|---:|---:|---:|
| 2007 through 2012-05-09 (before first valid NFCI SMA) | +42.92% | +42.92% | 0.00 pp | +52.65% | +52.65% | 0.00 pp |
| 2012-05-10 through 2019 | +152.60% | +163.93% | +11.34 pp | +155.46% | +154.07% | -1.38 pp |
| 2020 through 2022 | +62.47% | +42.74% | -19.74 pp | +75.68% | +54.06% | -21.62 pp |
| 2023 through 2026-12-03 | +70.08% | +85.88% | +15.80 pp | +66.52% | +87.47% | +20.95 pp |

## Interpretation

1. **The 2020 recovery is a material failure mode.** The overlay's NFCI latch delayed participation in the sharp recovery. The loss of relative performance in 2020 was large for both candidates.
2. **The late-sample benefit is concentrated.** The partial 2026 calendar year contributed a large positive active return through December 3. That is not a complete cycle and must not be treated as proof of repeatable timing skill.
3. **The candidate results differ.** Candidate A's positive cumulative relative result in 2012–2019 partly offsets its 2020 setback. Candidate B was slightly behind in 2012–2019 and materially behind in 2020–2022.
4. **This is not a robust basis for adoption.** The overlay's positive aggregate risk-adjusted statistics coexist with substantial episode-level opportunity cost, more turnover, and higher fees. The results remain consistent with keeping it as a shadow challenger only.

## Research consequence

Do not change the 50-week lookback, threshold, state machine, or defensive allocation in response to these observations. Those would be post-hoc adjustments. Preserve the frozen bidirectional rule for prospective shadow validation and explicitly monitor missed-recovery risk. Candidate A and Candidate B remain unchanged; exit-only NFCI remains rejected.
