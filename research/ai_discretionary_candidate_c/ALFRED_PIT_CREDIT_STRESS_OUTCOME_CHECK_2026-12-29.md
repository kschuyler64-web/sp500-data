# ALFRED Point-in-Time Credit/Stress Audit and Early-Entry Outcome Check — 2026-12-29

## Status

**Acquisition succeeded; vintage-matrix consistency checks passed; the point-in-time event evidence does not support a credit/stress overlay.** Settled Candidates A and B are unchanged.

Workflow: [52587640624](https://github.com/kschuyler64-web/sp500-data/actions/runs/52587640624)  
Artifact: `alfred-pit-credit-stress-diagnostic` (ID `18174430693`, expires 2027-03-29)  
Artifact SHA-256: `58d5b08aa858090b1a1cd97b493b59fc850137a79b782a1b0f99cf937fdd3921`

## 1. Acquisition and reconstruction audit

The workflow retrieved the complete list of ALFRED vintage dates and queried the official `alfredgraph.csv` endpoint in validated batches.

| Series | Vintage snapshots | Vintage range | Observation dates | Reconstructed real-time rows |
|---|---:|---|---:|---:|
| NFCI | 810 | 2011-05-25 to 2026-12-23 | 2,920 | 944,044 |
| KCFSI | 190 | 2010-11-08 to 2026-12-05 | 442 | 42,194 |

The reconstructed real-time intervals were checked against every nonmissing cell in the acquired wide vintage matrices:

- NFCI: 2,001,820 vintage-observation cells checked; zero mismatches.
- KCFSI: 65,542 vintage-observation cells checked; zero mismatches.
- Total: **2,067,362 comparisons; zero mismatches.**

The acquisition script starts a new interval when an observation's value changes and ends the previous interval on the calendar day before that next vintage. No observation became missing after first appearing in any acquired vintage matrix, so there was no missing-value gap to accidentally bridge.

This is a full internal consistency check against the acquired vintage snapshots. It is **not** an independent byte-for-byte comparison with ALFRED's separate downloadable “Observations by Real-Time Period” export. ALFRED documents that format as observation date, value, real-time start, and real-time end; the real-time end is the last date on which that value remains the latest revision. See [ALFRED download help](https://alfred.stlouisfed.org/help/downloaddata) and [FRED/ALFRED real-time-period semantics](https://fred.stlouisfed.org/docs/api/fred/realtime_period.html).

## 2. Feature-construction conventions

The as-of selector uses only versions whose real-time start date is strictly earlier than the decision date and whose real-time interval contains that date. This conservative rule avoids assuming an intraday publication time on a same-day release.

- KCFSI changes use 1, 3, and 6 available monthly observations.
- NFCI changes use 4, 13, and 26 available weekly observations.
- These are observation-count lags, not exact calendar-month or calendar-week differences.
- The latest observation is the latest one already published by the decision cutoff; the most recent calendar observation may not yet have been released.
- The current feature-builder field named `revision_age_days` is actually decision-date minus observation-date (observation age), not time since a revision. It was not used in the outcome tests below and should be renamed before future use.

The raw feature output includes overlapping labels for the same underlying A/B state transition (for example, `early_entry` and `entry_signal`) and B copies of A's shared early-entry state. For the outcome check, I used one canonical Candidate A `early_entry` row per signal date and excluded duplicate aliases and Candidate B copies.

## 3. Candidate A early-entry outcome check

Point-in-time coverage begins with the first available NFCI vintage, 2011-05-25. There are 22 Candidate A early-entry signals from that date onward. For each entry, the first subsequent state-machine event was classified as:

- **Reversal:** the early-entry reversal/exit event occurred first.
- **Monthly override:** the regular monthly risk-on transition occurred first, before an early-entry reversal.

| Outcome | Events | Share | Median days to next state event |
|---|---:|---:|---:|
| Reversal | 16 | 72.7% | 7 |
| Monthly override before reversal | 6 | 27.3% | 94 |

These are strategy-state outcomes, not independent crisis observations. Multiple signals cluster within the same market episodes. Six broad eras contain the sample; only three eras contain both outcome classes.

### Predictor discrimination

For this diagnostic, higher values of each stress level/change were directionally treated as a possible warning of a subsequent reversal. AUC therefore measures the probability that a reversal event had a higher feature value than an override event. A value below 0.50 is the opposite of the hypothesized warning direction.

| Feature | Reversal median | Override median | AUC, all events | Exact p, all events | Within-era AUC* |
|---|---:|---:|---:|---:|---:|
| KCFSI level | -0.166 | -0.484 | 0.714 | 0.155 | 0.567 |
| KCFSI change, 1 observation | 0.240 | 0.088 | 0.630 | 0.407 | 0.567 |
| KCFSI change, 3 observations | 0.192 | 0.238 | 0.422 | 0.641 | 0.433 |
| KCFSI change, 6 observations | 0.134 | 0.075 | 0.568 | 0.693 | 0.300 |
| NFCI level | -0.526 | -0.492 | 0.552 | 0.747 | 0.133 |
| NFCI change, 4 observations | 0.010 | 0.077 | 0.151 | 0.013 | 0.033 |
| NFCI change, 13 observations | 0.042 | 0.149 | 0.292 | 0.155 | 0.133 |
| NFCI change, 26 observations | 0.052 | 0.157 | 0.344 | 0.294 | 0.067 |

*Within-era AUC compares reversal and override events only within the same broad era. It uses 15 within-era cross-outcome pairs across 2014–19, 2020–21, and 2024–26; exact label permutations preserve the number of each outcome within each era (300 permutations).

The unstratified NFCI 4-observation change result looks nominally unusual, but its direction is opposite to the proposed warning: the measure increased more before entries that subsequently reached the monthly risk-on override than before reversals. This apparent separation weakens further when comparisons are restricted to the same broad era. The 13- and 26-observation NFCI changes point in the same inverse direction, but are not statistically persuasive in this small, clustered sample.

KCFSI level shows a modest unstratified directional difference, but it does not persist within eras. The other KCFSI changes are mixed. None of the eight pre-specified features consistently separates reversals from monthly overrides.

The exact p-values are descriptive, unadjusted comparisons across a small family of correlated features. They are not evidence for selecting a threshold or deploying an overlay.

## 4. Matched-control coverage limitation

The existing state-matched control file was built over the full historical panel. For Candidate A's 22 post-2011 entry signals, 18 of the five-control groups use control dates before 2011-05-25, when NFCI point-in-time vintages were not available. Only four entry events have all five matched controls on or after the NFCI start date.

Therefore, the existing matched-control set cannot support a credible point-in-time NFCI/KCFSI comparison for most early-entry events. Pre-2011 control dates were not filled with today's backfilled credit/stress observations. This is a deliberate no-look-ahead restriction, not a missing-data workaround.

The exit-signal group has better temporal overlap, but it addresses a different state transition and cannot repair the early-entry control limitation. A separate post-2011 rematching exercise would be a new control design and should not be treated as the original matched-control test.

## 5. Decision

**Do not advance NFCI or KCFSI as an overlay to Candidate A or B.**

Reasons:

1. The 22-entry sample contains only six monthly overrides and is concentrated in a few market episodes.
2. The stress features do not consistently discriminate reversals from overrides.
3. The most apparently separated NFCI changes move in the opposite direction from the proposed stress-warning hypothesis.
4. The existing entry matched controls are mostly outside the point-in-time coverage period.
5. There is no full-portfolio challenger evidence showing incremental CAGR, drawdown, Sharpe, or risk-adjusted improvement.

No threshold search, multivariable model, or portfolio backtest was performed. This hypothesis is closed unless a genuinely new independent point-in-time data source or materially larger sample becomes available.

## 6. Candidate governance

- Candidate A and Candidate B rules remain frozen and unchanged.
- No allocation recommendation follows from this diagnostic.
- The HYG/LQD early-entry overlay remains rejected from its separate outcome check.
- This report is diagnostic research only; it does not replace the Dec 10 settled candidate performance figures.
