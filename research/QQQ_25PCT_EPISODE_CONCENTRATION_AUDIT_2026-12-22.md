# QQQ 25% Overlay — Episode Concentration Audit
**Date:** 2026-12-22  
**Input:** Archived primary explicit-cashflow daily portfolio ledger in the fixed-sizing audit artifact.  
**Scope:** Attribution only. No model rules, parameters, or candidate definitions changed.

## Question
Is the 25% QQQ overlay's positive relative contribution spread across its active episodes, or concentrated in a few periods?

## Method
- Align the daily returns of frozen Candidate A and the fixed 25% QQQ challenger on the same dates.
- Identify contiguous runs where the 25% strategy's target state is `OTHER`, corresponding to its 25% QQQ / 75% SPY overlay state.
- For each run, sum daily log-return excess: `100 × [ln(1 + r_25%) − ln(1 + r_A)]`.
- This is a descriptive attribution in percentage points, not an independent strategy test or causal estimate.

## Episode contributions, ranked

| Rank | Active episode | Trading days | Relative log-return contribution |
|---:|---|---:|---:|
| 1 | May 2020–Jan 2022 | 442 | +1.388 pp |
| 2 | Sep 2009–Jul 2010 | 230 | +1.186 pp |
| 3 | Dec 2019–Jan 2020 | 42 | +1.032 pp |
| 4 | Jul–Oct 2025 | 87 | +0.809 pp |
| 5 | Mar–Sep 2015 | 149 | +0.568 pp |
| 6 | Jun 2023–Jul 2024 | 293 | +0.443 pp |
| 7 | Aug–Sep 2014 | 42 | +0.396 pp |
| 8 | Nov 2010–Aug 2011 | 211 | +0.391 pp |
| 9 | Sep 2013–Mar 2014 | 145 | +0.368 pp |
| 10 | Mar–Oct 2018 | 171 | +0.232 pp |
| 11 | May–Jun 2009 | 42 | +0.129 pp |
| 12 | Nov–Dec 2015 | 42 | +0.076 pp |
| 13 | Apr 2023 | 19 | -0.158 pp |
| 14 | Jul–Oct 2012 | 84 | -0.660 pp |
| 15 | Jun 2017 | 22 | -0.758 pp |
| 16 | Jun–Jul 2026 | 43 | -1.472 pp |

## Concentration statistics
- Total contribution across all overlay-active episodes: **+3.969 pp**.
- Positive episodes: **12 of 16**.
- Largest single episode: **+1.388 pp**, equal to **35.0%** of the net active-episode contribution.
- Three largest positive episodes: **+3.606 pp**, equal to **90.8%** of the net active-episode contribution.
- Removing those three episodes leaves only **+0.364 pp** from the other 13 episodes combined.
- Five largest positive episodes contribute **+4.984 pp**, or **125.5%** of the net result, because negative episodes offset part of those gains.

## Interpretation
The 25% overlay's active-state contribution is materially concentrated. The three largest episodes account for roughly 91% of its net active-state log-return advantage. This is not proof that the overlay is merely lucky: the episodes are the realized market environments in which its leadership rule operated. But it does mean the full-period improvement is fragile to the absence or reversal of a small number of favorable regimes.

The longest positive episode (May 2020–January 2022) combines the post-pandemic recovery with the subsequent market period; the decomposition should not be interpreted as evidence that every month within it was favorable. The largest negative episode is the latest one in the data (June–July 2026).

## Decision
- The 25% overlay remains an interesting challenger, not an approved replacement.
- Do not infer a new RSI gap threshold, delay, or indicator from this concentration.
- Candidate A and B remain frozen.
- The most useful next step is a prospective, untouched-period paper-tracking comparison of Candidate A, Candidate B, and the 25% sizing challenger, with the exact monthly signal and next-session execution rules frozen in advance.

## Limitations
This analysis uses the primary run's retained daily portfolio ledger and inherits its input data and accounting assumptions. It is not a separate source-to-portfolio audit. Episode boundaries are defined by the existing monthly target state, and log-return contributions are additive attribution values rather than dollar P&L attribution.
