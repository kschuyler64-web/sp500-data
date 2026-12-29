# SLOOS Point-in-Time Credit-Supply Outcome Check — 2026-12-29

## Status

**SLOOS acquisition succeeded and the point-in-time early-entry diagnostic is complete. The results do not justify advancing a SLOOS overlay or portfolio challenger.** Settled Candidates A and B remain unchanged.

Workflow: [52590358195](https://github.com/kschuyler64-web/sp500-data/actions/runs/52590358195)  
Artifact: `alfred-pit-credit-stress-diagnostic` (ID `18175360216`, expires 2027-03-29)  
Artifact SHA-256: `aef3cf6bcb4bebe5d9439decbd46cec821341b7ba4a5648ad7127a891a641cdb`

## 1. ALFRED acquisition and vintage validation

The successful workflow acquired all listed ALFRED vintages for the two SLOOS series, in addition to the existing NFCI and KCFSI inputs.

| Series | Vintage snapshots | Vintage range | Observation dates | Reconstructed real-time rows |
|---|---:|---|---:|---:|
| DRTSCILM | 67 | 2010-04-20 to 2026-11-02 | 147 | 185 |
| DRTSCIS | 67 | 2010-04-20 to 2026-11-02 | 147 | 165 |

The reconstructed real-time intervals were compared with every nonmissing observation-vintage cell in the acquired wide matrices:

- DRTSCILM: 7,638 comparisons; zero mismatches.
- DRTSCIS: 7,638 comparisons; zero mismatches.
- Both SLOOS series: **15,276 comparisons; zero mismatches.**
- Across all four series, the previous NFCI/KCFSI checks also reproduced: 2,067,362 comparisons; zero mismatches.
- No observation row in any of the four wide vintage matrices became missing and later reappeared.

This is an internal consistency check between the reconstructed real-time-period tables and the acquired vintage snapshots. It is not an independent byte-for-byte comparison with ALFRED's separately downloadable “Observations by Real-Time Period” export.

## 2. Feature and point-in-time conventions

The SLOOS series are quarterly net percentages of domestic banks reporting tighter standards minus those reporting easier standards:

- **DRTSCILM:** large and middle-market C&I borrowers.
- **DRTSCIS:** small-firm C&I borrowers.

At each event/control cutoff, the builder selects only a vintage whose real-time start date is strictly earlier than the decision date and whose real-time interval contains that date. This avoids assuming an intraday publication time on the signal date.

Predeclared features were:
1. Latest available level.
2. Change from the prior available quarterly observation (`change_1q`).
3. Change from four available quarterly observations earlier (`change_4q`).
4. Observation age in days.

The change features are observation-count lags, not guaranteed exact calendar-quarter intervals. DRTSCILM and DRTSCIS are two cuts of the same survey, not independent confirmations.

## 3. Series relationship

The two SLOOS levels are highly correlated. In the latest acquired vintage (2026-11-02), the correlation across their 147 common quarterly observations is **0.963**. Their quarter-to-quarter changes are also correlated (0.828); their change directions disagree in about 26% of observations.

This supports treating the two measures as related borrower-size views of one survey, not as two independent signals. Small-business tightening may still differ from large/middle-market conditions, but combining both as separate votes would overstate independent evidence.

## 4. Candidate A early-entry outcome check

The SLOOS vintage history begins 2010-04-20. There are **23 Candidate A early-entry signals** on or after that date. Each signal was assigned the first subsequent state-machine event:

| First subsequent event | Signals | Share |
|---|---:|---:|
| Early-entry reversal | 16 | 69.6% |
| Monthly risk-on override before reversal | 7 | 30.4% |

These are strategy-state outcomes, not 23 independent market episodes. Several signals cluster within the same market episodes.

For each predeclared SLOOS feature, the directional AUC asks whether a reversal event tended to have a higher value than an override event. The exact two-sided Mann–Whitney p-value is shown descriptively.

| Feature | Reversal median | Override median | AUC | Exact p |
|---|---:|---:|---:|---:|
| DRTSCILM level | 0.0 | 0.0 | 0.554 | 0.720 |
| DRTSCILM change, 1 quarter | -0.85 | 0.0 | 0.496 | 1.000 |
| DRTSCILM change, 4 quarters | 0.45 | -2.8 | 0.549 | 0.769 |
| DRTSCIS level | 4.1 | -1.4 | 0.656 | 0.278 |
| DRTSCIS change, 1 quarter | 5.7 | -1.3 | 0.772 | 0.047 |
| DRTSCIS change, 4 quarters | 1.8 | -2.2 | 0.656 | 0.278 |

The small-firm quarter-over-quarter change is the only feature with a nominal unadjusted p-value below 0.05. It looks interesting in the pooled 23-event sample: the median change was +5.7 percentage points before reversals and -1.3 before monthly overrides.

However, this does **not** survive a simple Holm adjustment across the six predeclared SLOOS features (adjusted p = 0.281). Nor does it hold up in within-era comparisons: across the eras containing both outcome classes, the within-era pairwise AUC is only **0.528** on 18 cross-outcome pairs. The 2022–23 era contains six reversal signals and no override signals, so it contributes no within-era discrimination information. The apparent pooled separation is therefore not stable evidence of incremental timing ability.

The large/middle-market series does not show corresponding separation. This weakens the case for interpreting the small-firm result as a broad credit-supply signal.

## 5. Matched-control limitation

The existing state-matched control file has five controls for each of the 23 SLOOS-covered early-entry signals. But only **four of the 23 events** have all five control dates on or after the first SLOOS vintage date (2010-04-20). The remaining control groups rely on dates before point-in-time SLOOS coverage began.

Those pre-2010 controls cannot be filled with subsequently backfilled SLOOS observations. A credible matched-control test would require a newly designed post-2010 control sample, not a silent substitution into the original control set. Given the weak within-era result and the small number of usable controls, that rematching is not warranted.

## 6. Decision

**Do not advance SLOOS as an overlay to Candidate A or B. Do not run a SLOOS portfolio challenger.**

Reasons:
1. The one nominally promising feature, DRTSCIS quarter-over-quarter change, loses significance after accounting for the six predeclared feature comparisons.
2. Its within-era pairwise discrimination is close to random (AUC 0.528).
3. The two SLOOS series are highly correlated and come from the same survey.
4. Only four early-entry events have complete matched-control groups within the SLOOS point-in-time coverage period.
5. The event sample is small and clustered; no portfolio-level incremental benefit has been demonstrated.

No threshold search, combined SLOOS score, multivariable fit, or portfolio backtest was performed. This closes the SLOOS overlay hypothesis on the current evidence. Reopening it would require genuinely new independent point-in-time data or a materially larger, predeclared sample—not further threshold tuning on these events.

## 7. Candidate governance

- Candidate A and Candidate B remain frozen and unchanged.
- No live allocation recommendation follows from this diagnostic.
- The ALFRED raw vintage files and feature table are retained in workflow artifact `18175360216` through 2027-03-29.
