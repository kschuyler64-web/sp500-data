# Theory 2 — Market-Breadth Deterioration: 200-Day Breadth Exit Overlay

**Date:** 2026-12-08  
**Status: EXCLUDED in tested form.** Leading Candidate A remains frozen and unchanged.

## Question

Does broad-market participation deterioration provide an early exit warning for frozen Leading Candidate A, and does a simple 200-day breadth trigger improve portfolio outcomes?

## Data refresh and quality

The earlier stored breadth history used a different price-file snapshot. It was rebuilt from the current published canonical release before testing.

- Current prices Parquet SHA-256: `2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`.
- Point-in-time membership Parquet SHA-256: `bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa`.
- Breadth output SHA-256: `fb451988f0b1784f2ff5f1741d31c02903ec600b8fe2f8cd930fda7af5930d1e`.
- 5,012 XNYS sessions from 2007-01-03 through 2026-12-03; 8036 total SPY-session breadth rows in the full file through 2026-12-07.
- Point-in-time membership; active universe ranged 498–508 securities per session.
- Minimum price coverage 99.60%; minimum 50-day history coverage 98.80%; minimum 200-day history coverage 98.41%. The 50-day and 200-day coverage flags passed on all 5,012 test sessions.
- 1,898 tickers had exactly one primary price source: CRSP 878, Yahoo 792, Tiingo 169, WIKI 55, Kaggle 3, archive-tsaustin 1. Supplemental patch/splice rows were merged with duplicate date/ticker checks.
- Volume coverage passed the 95% criterion on 4,217/5,012 sessions (84.14%); volume-based breadth was excluded from this test.
- The builder validated non-overlapping point-in-time membership intervals and used the SPY calendar. Technical averages use split-adjusted, dividend-excluded prices.

## Predeclared event-study design

Candidate A events and controls were unchanged from Theory 1:
- 14 risk-on-to-defensive transitions.
- 15 defensive-to-risk-on transitions.
- 124 continuing-risk-on controls.
- 75 continuing-defensive controls.

For a transition signal at month-end M, breadth features were measured at the prior completed month-end M-1. Four-week changes use 20 trading sessions. The washout diagnostic is any 200-day breadth reading below 25% during the prior 40 sessions; the rebound diagnostic requires current breadth to be back above 25%.

## Event-study results

Exit-side continuous features:

| Feature | Exit median | Continuing-risk-on median | AUC | Unadjusted p |
|---|---:|---:|---:|---:|
| 50-day breadth level | 59.64% | 62.89% | 0.547 | 0.285 |
| 200-day breadth level | 62.93% | 69.08% | 0.671 | 0.018 |
| 50-day breadth 4-week change | -3.62 pp | +1.39 pp | 0.549 | 0.276 |
| 200-day breadth 4-week change | +1.49 pp | +0.60 pp | 0.526 | 0.378 |

The 200-day breadth level showed the strongest separation, but its rank-test p-value is unadjusted and the sample contains only 14 exits.

A plain-language threshold of fewer than 50% of constituents above the 200-day average was present before 5/14 exits (35.7%) and 10/124 continuing-risk-on controls (8.1%). Precision was 33.3%, recall 35.7%, false-positive rate 8.1%, odds ratio 6.33, and unadjusted Fisher exact p=0.00857. This was the only portfolio trigger tested; no threshold sweep was performed.

Other diagnostics were weak:
- Fewer than 25% above the 200-day average at some point in the prior eight weeks: 2/14 exits versus 7/124 controls.
- Washout followed by recovery above 25%: 1/15 reentries versus 20/75 continuing-defensive controls.
- The four continuous measures plus binary diagnostics involved multiple comparisons. The best p-value does not meet a conservative Bonferroni threshold for the full set. Results are descriptive, not proof of prediction.

## Portfolio test

Only one trigger was used:
- At signal month M, use the prior completed month-end M-1 point-in-time percentage above the 200-day average.
- If it is strictly below 50% and Candidate A is otherwise risk-on, exit to 75% IEF / 25% XLP at the next common XNYS open.
- The overlay has no reentry authority. Stay defensive while Candidate A remains risk-on. Candidate A's own defensive signal clears the latch; a later Candidate A risk-on signal reenters.
- Period 2007-01-03–2026-12-03; 5,012 sessions; $100,000 start; 5 bps per traded side.
- Matched adjusted-open proxy accounting.

| Metric | Candidate A control | 200-day breadth overlay |
|---|---:|---:|
| Ending value | $886,913.76 | $416,527.90 |
| CAGR | 11.5825% | 7.4272% |
| Maximum drawdown | -17.3093% | -17.3093% |
| Annualized volatility | 12.2837% | 10.1216% |
| Sharpe, rf=0 | 0.9553 | 0.7597 |
| One-way turnover | 60 | 42 |
| Allocation changes | 30 | 21 |
| Defensive sessions | 1,880 | 3,041 |
| Overlay trigger exits | 0 | 7 |
| Latched monthly decisions | 0 | 49 |

Candidate A control reproduced to $886,913.7566, only $0.0034 below the prior reference. The overlay reduced volatility but did not improve maximum drawdown. It reduced ending wealth by $470,385.86 (53.04%) and CAGR by 4.16 percentage points.

Across the 11 selected correction windows, the overlay improved four, worsened one (2022), and was effectively unchanged in six. These event-level improvements did not translate into better full-sample results. The full-sample maximum drawdown remained unchanged because the overlay did not protect against Candidate A's worst drawdown episode.

## Decision

**Exclude this 200-day breadth exit overlay in the tested form.** The 200-day breadth level has a modest descriptive relationship with Candidate A exits, but the below-50% trigger was too late for many exits and caused long defensive periods. The resulting portfolio sacrificed substantial compounding without reducing the worst full-sample drawdown.

Do not optimize the threshold, test 45%/55% variants, or introduce a separate reentry rule under this theory. Candidate A remains frozen.

The prior Theory 1 short-term relative-momentum test is also archived as excluded; it is not active research.

## Reproducibility

- Script: `research/breadth_200d_exit_overlay.py`; commit `3d13e02c24a260aa887b031b0574b5f24db58d97`.
- Workflow: `.github/workflows/rebuild-pit-breadth.yml`; commit `cbb5ac5754170532fcd5219e44639d4eb2207e40`.
- Successful run: `48106082874`.
- Artifact: `16189120206`; ZIP SHA-256 `06d8c94e6759b1b06dbd16338fcc7e4c26b2b0e4d6a1b5057a5c31b7fc77daf9`; 713,296 bytes; expires 2027-03-08.
- The artifact contains the rebuilt breadth CSV, source inventory and selection report, input hashes, quality manifest, event study metrics/events, portfolio summary, daily equity, monthly decisions, correction windows, methodology, and output hashes.
- The full artifact and key files are preserved in ChatGPT Library under `/Investment_Research/`.
