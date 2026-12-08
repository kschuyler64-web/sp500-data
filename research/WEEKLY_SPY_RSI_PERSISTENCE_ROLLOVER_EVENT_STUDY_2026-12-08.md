# Theory 5 — Weekly SPY RSI Persistence and Rollover Event Study

**Date:** 2026-12-08  
**Status: EXCLUDED as an automatic exit/reentry signal.** Leading Candidate A remains frozen.

## Question and data

Test whether sustained elevated weekly SPY RSI followed by deterioration precedes Candidate A defensive exits, and whether an RSI recovery pattern precedes reentries.

- Input: current canonical prices Parquet SHA-256 `2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`.
- 5,012 XNYS sessions from 2007-01-03 through 2026-12-03; five-ticker common calendar SPY, XLU, QQQ, IEF, XLP passed exact checks.
- RSI: 14-period Wilder RSI on weekly SPY adjusted closes. Each weekly bar is the actual last SPY trading session of the W-FRI week.
- For Candidate A signal month M, RSI features were measured at the latest completed weekly observation on or before prior completed month-end M-1.
- Candidate A events and controls: 14 exits, 15 entries, 124 continuing-risk-on controls, 75 continuing-defensive controls.

## Predefined exploratory patterns

These were previously discussed exploratory candidates, not adopted rules:
- **Pattern A:** RSI above 65 for three prior consecutive weeks, followed by two consecutive weekly declines.
- **Pattern B:** prior eight-week RSI high at least 65, with current RSI at least 10 points below that prior high.
- **Pattern C:** RSI above 60 for three prior consecutive weeks, then current RSI below 50.
- **Reentry diagnostic only:** RSI crosses above 40 from below and is rising.

No threshold sweep was performed.

## Continuous event-study results

| Feature | Transition | Event median | Control median | AUC | Unadjusted p |
|---|---|---:|---:|---:|---:|
| 14-week RSI level | Exit | 61.25 | 63.99 | 0.416 | 0.849 |
| 14-week RSI level | Entry | 55.54 | 50.84 | 0.441 | 0.766 |
| RSI 2-week change | Exit | +0.95 | +0.60 | 0.577 | 0.827 |
| RSI 2-week change | Entry | +2.49 | +1.15 | 0.506 | 0.530 |

The level did not show elevated RSI before exits; the median was actually lower than in continuing-risk-on controls. Two-week RSI change was not directionally reliable.

## Pattern results

| Pattern | Event observations | Control observations | Precision | Recall | False-positive rate | Unadjusted Fisher p |
|---|---:|---:|---:|---:|---:|---:|
| A: >65 for 3 weeks, then 2 declines (exit) | 0/14 | 7/124 | 0.0% | 0.0% | 5.65% | 1.000 |
| B: 10-point drop from prior 8-week high after >=65 (exit) | 2/14 | 24/124 | 7.7% | 14.3% | 19.35% | 0.787 |
| C: >60 for 3 weeks, then below 50 (exit) | 0/14 | 0/124 | n/a | 0.0% | 0.0% | 1.000 |
| Cross above 40 from below and rising (entry diagnostic) | 1/15 | 5/75 | 16.7% | 6.7% | 6.7% | 0.677 |

None of the eight feature/transition comparisons approaches the conservative Bonferroni threshold of 0.00625. Patterns A and C did not occur before any Candidate A exit. Pattern B appeared less often before exits than in continuing-risk-on controls. The reentry diagnostic had the same event rate in entries and controls.

## Decision

**Exclude weekly RSI persistence/rollover as an automatic exit or reentry signal in the tested forms.** Neither the continuous RSI readings nor the previously proposed patterns separated Candidate A transition events from controls. Do not alter thresholds, add persistence requirements, or create a new allocation rule. Candidate A remains unchanged.

No portfolio overlay was run because the event-study evidence was uniformly weak. This test did not include the older daily RSI + advance/decline-line challenger; that is a separate archived research arm and is not part of the current sequence.

## Reproducibility

- Script: `research/weekly_rsi_persistence_rollover_event_study.py`; commit `2958f979fc20c28331242d1526cfe7a1b6e9c76f`.
- Workflow: `.github/workflows/weekly-rsi-persistence-rollover.yml`; commit `5fd20fd302c3bda0606839d24ee586846f1da892`.
- Successful run: `48110235642`.
- Artifact: `16188533702`; ZIP SHA-256 `565ef147cd176718fc577bd44bc46195c9fda0459638fd4eb12421eb24d59388`; 51,570 bytes; expires 2027-03-08.
- Artifact contains weekly RSI series, event-study metrics/events, monthly features, methodology, input hash, and output hashes.
- Full artifact and key outputs are preserved in ChatGPT Library under `/Investment_Research/`.
