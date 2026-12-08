# Theory 4 — Relative-Strength Slope: RSP/SPY Event Study

**Date:** 2026-12-08  
**Status: EXCLUDED as an automatic exit/reentry signal.** Leading Candidate A remains frozen.

## Question and definition

Does equal-weight S&P 500 leadership, measured by RSP relative to SPY, deteriorate before Candidate A's defensive exits or improve before risk-on reentries?

- Relative-strength ratio: RSP adjusted close / SPY adjusted close.
- Short horizon: percentage change over 20 XNYS sessions.
- Medium horizon: percentage change over 60 XNYS sessions.
- Rising ratio = equal-weight leadership broadening.
- Falling ratio = narrowing leadership/concentration.
- Stabilizing = 60-session change remains negative while 20-session change is nonnegative.
- For a Candidate A signal at month-end M, measure the features at the prior completed month-end M-1.
- No threshold or allocation rule had been specified. This is an event study only; no portfolio overlay was run.

## Data

- Current canonical prices Parquet SHA-256: `2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`.
- Point-in-time membership Parquet SHA-256: `bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa`.
- Rebuilt point-in-time breadth full daily CSV SHA-256: `fb451988f0b1784f2ff5f1741d31c02903ec600b8fe2f8cd930fda7af5930d1e`.
- Monthly breadth sidecar SHA-256: `c1d2b3d28900e350522acec0e5b7cf99aa845d072a62d790817af48ecdf6d7ed`.
- 5,012 common XNYS sessions 2007-01-03–2026-12-03. RSP, SPY, XLU, QQQ, IEF, and XLP all passed exact XNYS calendar checks.
- Point-in-time breadth 50d/200d coverage flags passed all test sessions; minimum 50d coverage 98.80%, 200d 98.41%. Volume coverage 84.14%, so volume features were not used.
- 260 monthly observations were used for breadth-redundancy correlations.

## Event-study results

Same Candidate A event/control sample:
- 14 risk-on-to-defensive exits.
- 15 defensive-to-risk-on entries.
- 124 continuing-risk-on controls.
- 75 continuing-defensive controls.

| Feature | Transition | Event median | Control median | AUC | Unadjusted p |
|---|---|---:|---:|---:|---:|
| RSP/SPY 20-session change | Exit | -0.197% | +0.053% | 0.537 | 0.325 |
| RSP/SPY 20-session change | Entry | +0.041% | -0.097% | 0.557 | 0.244 |
| RSP/SPY 60-session change | Exit | -0.590% | -0.008% | 0.516 | 0.426 |
| RSP/SPY 60-session change | Entry | -0.530% | -0.207% | 0.478 | 0.607 |

Persistent deterioration (both 20-session and 60-session changes negative) appeared before 8/14 exits (57.1%) versus 42/124 continuing-risk-on controls (33.9%). Precision was 16.0%, recall 57.1%, false-positive rate 33.9%, odds ratio 2.60, and unadjusted Fisher p=0.0793.

Persistent improvement (both horizons positive) appeared before 5/15 entries versus 21/75 continuing-defensive controls (p=0.447). Stabilization (60-session change negative, 20-session change nonnegative) appeared before 3/15 entries versus 14/75 controls (p=0.575).

None of the seven feature/transition comparisons meets the conservative Bonferroni threshold of 0.00714. AUCs are close to 0.5 and event counts are small.

## Redundancy with market breadth

Spearman correlations across 260 monthly observations:

| Relative-strength measure | Breadth measure | Spearman rho | Unadjusted p |
|---|---|---:|---:|
| RSP/SPY 20-session change | 50-day breadth | 0.344 | 1.19e-08 |
| RSP/SPY 20-session change | 200-day breadth | 0.211 | 0.000629 |
| RSP/SPY 60-session change | 50-day breadth | 0.214 | 0.000525 |
| RSP/SPY 60-session change | 200-day breadth | 0.287 | 0.00000254 |

The relationships are positive but moderate. The 20-session RSP/SPY measure overlaps most with 50-day breadth. This supports the interpretation that the ratio captures some breadth/participation behavior rather than providing a clearly independent warning.

## Decision

**Exclude RSP/SPY relative-strength slope as an automatic exit or reentry signal in its current form.** Neither the 20- nor 60-session change meaningfully separated Candidate A transition events from controls. Persistent deterioration had some descriptive association with exits, but its 34% false-positive rate and 16% precision are poor for an automatic trigger. The signal also overlaps moderately with breadth.

No portfolio overlay was run because no exact threshold or trading rule had been established and the event-study evidence was weak. Do not optimize thresholds or invent an automatic allocation rule. Candidate A remains unchanged.

## Reproducibility

- Script: `research/relative_strength_slope_event_study.py`; commit `168e64b497c35333f18e2944f46c235bce99f75e`.
- Workflow: `.github/workflows/relative-strength-slope-event-study.yml`; commit `71918b6ee42e7683827a2b52251d86d8b57f98f7`.
- Successful run: `48109432941`.
- Artifact: `16190955065`; ZIP SHA-256 `c1c322e56a49d57d2eff50ea6d88bdac54f957a8a78cdace7bead726f5f83abe`; 493,839 bytes; expires 2027-03-08.
- Artifact includes source hashes, point-in-time daily and monthly breadth, source inventory/selection, quality manifest, event study metrics/events, monthly features, breadth correlation results, methodology, and output hashes.
- Full artifact and key outputs are preserved in ChatGPT Library under `/Investment_Research/`.
