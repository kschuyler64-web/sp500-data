# Market Pattern Recognition — Threshold-Anchored Sequence Analog Diagnostic v1

**Date:** 2026-12-09  
**Purpose:** Test whether the observable path following a first 5% decline from the running SPY adjusted-close high provides useful historical analog information without using the eventual trough as the time anchor.

## 1. Point-in-time design

The anchor is the first SPY adjusted close at least 5% below its running all-time adjusted-close high. That date is observable at the close.

Snapshots were taken 5, 10, and 20 SPY sessions after that threshold crossing, provided the event had not already reached its observable 99%-of-peak recovery boundary by the snapshot date:
- Stage +5: 37 event snapshots.
- Stage +10: 32 event snapshots.
- Stage +20: 24 event snapshots.

No snapshot is indexed to the eventual trough. The event trough and final depth are retrospective outcome fields only and are excluded from similarity features.

The feature set is a compact path summary, not a full sequence-distance algorithm:
- Price-only: current drawdown from rolling 63-session high; distance from 20/50/200-day SMAs; 20-session SMA slopes; 5/20-session returns; 20-session realized volatility; return from threshold-cross close; minimum and maximum close excursion since threshold; and realized volatility along the path.
- Extended version: price-only features plus exact-date breadth above 20/50/200-day MAs, changes in breadth since threshold and over five sessions, and advancing-volume share/persistence. The extended model is restricted to verified data; missing values are not imputed.

For each query snapshot:
- Only earlier snapshots at the same stage were eligible.
- A prior 20/60/120-session return was admitted only if it had fully matured by the query date.
- Scaling was fitted on the eligible prior sample only (median/IQR, with standard-deviation fallback).
- The 5, 10, and 15 nearest prior analogs were compared with the median outcome of all eligible prior same-stage snapshots.
- Forecast = median forward return of nearest analogs.
- No trade execution or portfolio allocation was modeled.

## 2. Results — k=5 diagnostic

Mean absolute error (percentage points), analog forecast versus prior-event median baseline:

| Stage | Feature set | 20-session MAE | 60-session MAE | 120-session MAE |
|---|---|---:|---:|---:|
| +5 | Price only | 4.18 vs 4.11 | 5.01 vs 4.51 | 9.61 vs 8.04 |
| +5 | Price + breadth/volume | 4.78 vs 5.13 | 3.85 vs 3.84 | 5.89 vs 5.52 |
| +10 | Price only | 3.49 vs 3.55 | 4.73 vs 4.68 | 10.15 vs 9.68 |
| +10 | Price + breadth/volume | 3.53 vs 3.59 | 5.41 vs 4.75 | 7.75 vs 7.65 |
| +20 | Price only | 4.82 vs 4.07 | 7.85 vs 7.03 | 11.83 vs 11.16 |
| +20 | Price + breadth/volume | 4.74 vs 5.01 | 9.80 vs 9.47 | 11.83 vs 11.94 |

The extended breadth/volume feature set shows small 20-session MAE improvements at the +10 and +20 stages, but it does not consistently improve longer-horizon estimates. At +5, +10, and +20, the price-only analogs generally do not beat the unconditional prior median across horizons.

The complete k=5/10/15 grid and directional-accuracy diagnostics are in `market_pattern_threshold_sequence_analog_summary_v1.csv`.

## 3. Interpretation

1. This is a better time anchor than trough-plus-N snapshots because the first -5% threshold crossing is observable and the stage clock advances in real time.
2. The compact trajectory summaries do not show a stable improvement over the simple prior-event median.
3. Adding breadth and verified volume may help short-horizon estimates in some stages, but the effect is inconsistent and sample coverage is much smaller.
4. The extended model's query counts are limited: at k=5, approximately 15 query snapshots at stage +5, 13 at +10, and 6 at +20 for the relevant horizons. This is too small to infer a dependable edge.
5. The first-pass analog approach is not ready for predictive use. A more complex distance metric should not be introduced simply to improve these historical scores.

## 4. Important limitations

- Only 39 retrospective baseline events exist; stage availability falls to 37/32/24.
- Events are not necessarily independent market environments; long bear/recovery events and event-boundary sensitivity remain important.
- The event recovery boundary is used only to stop tracking an event once it has recovered; it is not a trigger feature.
- The right-edge 2026 event is censored by the source end date 2026-12-03; forward labels are incomplete.
- Breadth/volume feature coverage is verified only for a subset of the history; directional volume begins 2010-03-01.
- No VIX feature is included.
- Outcomes use SPY adjusted-close proxies, not explicit issuer cashflow accounting.
- No trading costs, next-session execution, allocations, or portfolio CAGR are modeled.
- This is an exploratory event-level forecast diagnostic, not a walk-forward portfolio test.

## 5. Decision and next step

- Preserve this threshold-anchored path representation as the first point-in-time sequence benchmark.
- Do not adopt nearest-neighbor pattern matching as a signal.
- The next useful work is to evaluate **recovery persistence and failure outcomes**, not just forward returns: subsequent lower low, return to prior low, breadth persistence/deterioration, and sustained reclaim of moving averages.
- Keep a price-only comparator and unconditional prior baseline.
- Do not add more features or tune distance weights until the outcome definitions and validation folds are predeclared.
- No BPBCI threshold or frozen investment model changes.

## 6. Reproducibility

- Script: `market_pattern_threshold_sequence_analog_v1.py`
- Snapshots: `market_pattern_threshold_sequence_snapshots_v1.csv`
- Analog matches: `market_pattern_threshold_sequence_analog_matches_v1.csv`
- Summary: `market_pattern_threshold_sequence_analog_summary_v1.csv`
- Manifest: `market_pattern_threshold_sequence_manifest_v1.json`
- Input/output hashes are recorded in the manifest.