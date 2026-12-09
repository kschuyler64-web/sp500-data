# BPBCI Point-in-Time Recovery Milestone Audit v1

**Date:** 2026-12-09  
**Purpose:** Replace retrospective trough-anchored recovery snapshots with candidate milestones that can be observed at the close of the day they occur. This is an event-study diagnostic, not a live trading rule or portfolio backtest.

## 1. Inputs and reconstruction check

Canonical inputs:
- `five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv`
- `sp500_breadth_v21.csv`
- Existing baseline event ledger `market_pattern_event_library_v1.csv`

Rolling calculations were performed on the complete SPY trading calendar before any breadth/volume quality filter.

The BPBCI v1 daily flags were independently reconstructed from the canonical breadth and price inputs:
- Breadth-reversal daily flags: **81**, exact match to the stored prior signal ledger (zero mismatches).
- Breadth-plus-volume daily flags: **10**, exact match to the stored prior signal ledger (zero mismatches).

This confirms the daily trigger reconstruction, but does not make the retrospective episode groupings identical.

## 2. Point-in-time candidate milestones

For each of the 39 baseline market-pattern events, the first occurrence after the event's -5% threshold-cross date was recorded for each available candidate:

1. **3% above running low:** first close at least 3% above the lowest adjusted close observed since the threshold-cross date. The running low is updated each day, so this trigger is observable without knowing the eventual trough. It can, however, be followed by a lower low.
2. **Price confirmation:** first close above the trailing 5-session adjusted-close SMA.
3. **BPBCI breadth reversal:** frozen BPBCI v1 breadth reversal, evaluated only on dates passing its verified-data filters.
4. **BPBCI breadth + volume:** breadth reversal plus 3-session mean advancing-volume share at least 50% and rising versus its value three sessions earlier.

Trigger dates use only data available through that close. The event's final trough and recovery dates are used only retrospectively to measure lead/lag and later-low outcomes.

A “later lower low” is defined as a subsequent close before the retrospective event recovery that is more than 1% below the lowest close observed up to and including the trigger date. This is an outcome diagnostic, not a signal condition.

## 3. Results

| Candidate milestone | Events with signal | Signal before eventual trough | Later >1% lower low before recovery | Later-low rate |
|---|---:|---:|---:|---:|
| 3% above running low | 39 | 13 | 13 | 33.3% |
| Close above 5-day SMA | 39 | 16 | 16 | 41.0% |
| BPBCI breadth reversal | 11 | 8 | 7 | 63.6% |
| BPBCI breadth + volume | 7 | 4 | 4 | 57.1% |

Episode-level forward results from each candidate's first signal date:

| Candidate | 20-session positive / median | 60-session positive / median | 120-session positive / median |
|---|---:|---:|---:|
| 3% above running low | 65.8% / +1.65% | 81.6% / +4.44% | 84.2% / +10.52% |
| Close above 5-day SMA | 68.4% / +2.78% | 81.6% / +6.44% | 81.6% / +10.47% |
| BPBCI breadth reversal | 45.5% / -0.08% | 72.7% / +5.86% | 90.9% / +6.39% |
| BPBCI breadth + volume | 71.4% / +3.35% | 85.7% / +12.49% | 100.0% / +14.30% |

Median worst closing declines over the 20/60/120-session windows:
- 3% above running low: -1.88% / -2.81% / -3.75%.
- Close above 5-day SMA: -2.99% / -3.28% / -3.54%.
- BPBCI breadth reversal: -3.54% / -4.28% / -4.28%.
- BPBCI breadth + volume: -3.03% / -3.03% / -3.03%.

### Excluding the March 2020 event

| Candidate | Events | 20-session positive / median | 60-session positive / median | 120-session positive / median |
|---|---:|---:|---:|---:|
| 3% above running low | 37 | 66.7% / +1.93% | 83.3% / +4.44% | 83.3% / +10.39% |
| Close above 5-day SMA | 37 | 69.4% / +2.78% | 83.3% / +6.44% | 80.6% / +10.34% |
| BPBCI breadth reversal | 9 | 44.4% / -0.08% | 66.7% / +5.86% | 88.9% / +6.07% |
| BPBCI breadth + volume | 6 | 66.7% / +2.92% | 83.3% / +10.18% | 100.0% / +10.18% |

## 4. Important interpretation

1. The 3%-above-running-low milestone is genuinely observable, unlike “3% above the eventual trough.” But it is not a reliable trough detector: in 13 of 39 events a later low more than 1% below the prior running low occurred before the episode recovered.
2. A close above the 5-day SMA was observed in all 39 events, but in 16 events it occurred before the eventual trough and was followed by a >1% lower low. It is a frequent early bounce marker, not confirmation of a durable low.
3. BPBCI breadth reversal appeared in only 11 of 39 baseline event episodes; seven of those 11 later made a >1% lower low. Breadth improvement can begin well before the final low.
4. Breadth-plus-volume occurred in seven event episodes. Its forward-return summary looks stronger, including after excluding 2020, but the sample of six non-2020 episodes is too small to support a reliable inference.
5. The 39-event all-time-high event library and the earlier BPBCI 32-episode pullback grouping are different episode definitions. The former starts at a 5% decline from the running all-time high; BPBCI's trigger uses a 5% decline from the rolling 63-session high. The counts (11/7 here versus 16/10 in the earlier BPBCI grouping) must not be treated as contradictions or mixed without an explicit event crosswalk.
6. Some long historical event labels span multi-year bear/recovery environments. These episodes are not necessarily independent market experiments. Event segmentation sensitivity remains material.
7. Forward returns are adjusted-close proxies and are not explicit issuer-distribution cashflow backtests. No trading costs or next-session execution are modeled.
8. The 2026 event is right-censored at the end of the input data (2026-12-03); its forward outcomes are incomplete.

## 5. Decision

- Preserve trough-anchored cluster snapshots as retrospective descriptive research only.
- Do not use eventual trough date or trough-plus-N session labels in a live model.
- Retain the first-close-above-5-day-SMA and 3%-above-running-low milestones as simple observable comparators, not adopted triggers.
- Keep BPBCI v1 daily thresholds unchanged.
- The next research step should be **chronological analog matching at observable trigger dates**, using only historical events that had already occurred by each query date. Evaluate analog outcomes against simple price-only and unconditional historical baselines.
- Include the “failed bounce / later lower low” label and gradual recovery cases; do not assume a single low has been found.
- No BPBCI rule, pattern classifier, or allocation change is adopted.

## 6. Reproducibility

- Script: `bpbci_point_in_time_milestone_audit_v1.py`
- Episode ledger: `bpbci_point_in_time_milestone_episode_ledger_v1.csv`
- Summary: `bpbci_point_in_time_milestone_summary_v1.csv`
- Manifest: `bpbci_point_in_time_milestone_manifest_v1.json`
- All input and output hashes are recorded in the manifest.