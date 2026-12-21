# QQQ Leadership Transition Attribution — Entry and SPY Restore Point
**Date:** 2026-12-21  
**Period:** 2007-01 through 2026-11 signal months; price observations through 2026-12-14  
**Status:** Descriptive transition diagnostic only. Frozen signals and portfolio rules unchanged.

## Question
Does the existing month-end 14-month RSI leadership signal enter QQQ exposure at useful times, and does the SPY Restore Point reliably precede QQQ underperformance?

## Definitions and method
- Candidate A risk-on is the existing SPY/XLU 10-month relative-strength signal.
- QQQ leadership is the existing strict condition monthly RSI(14, QQQ) > monthly RSI(14, SPY).
- Overlay entry: current month is Candidate A risk-on and QQQ leads, while the previous completed month was not in that combined state.
- SPY Restore Point: current month remains Candidate A risk-on but QQQ no longer leads, after the previous month had both conditions true.
- Forward relative return is the QQQ adjusted-close total-return proxy divided by the SPY adjusted-close total-return proxy, measured from the signal month-end to the last available session on or before the corresponding calendar-month horizon. It is not the 25% portfolio return.
- No parameters were optimized. The data are the archived monthly signal ledger and archived ETF adjusted-close snapshot.

## Entry transitions
There were **16** overlay entry transitions.

| Horizon after entry | Mean QQQ relative return vs SPY | Median | QQQ ahead |
|---|---:|---:|---:|
| 1 month | -0.09% | +0.11% | 8/16 |
| 3 months | +1.48% | +1.05% | 13/16 |
| 6 months | +1.80% | +2.19% | 11/16 |
| 12 months | +4.35% | +4.28% | 13/16 |

Interpretation: entry timing was not immediately predictive over one month, but the longer-horizon relative-return record was positive in most of these 16 cases. The mean 12-month result is materially influenced by the 2019-11 entry, which was followed by a particularly strong QQQ relative-return period. The 2026-05 entry is a recent counterexample, with QQQ lagging SPY over the available 1-, 3- and 6-month windows.

## SPY Restore Point transitions
There were **7** transitions from QQQ leadership back to SPY while Candidate A remained risk-on.

| Horizon after Restore Point | Mean QQQ relative return vs SPY | Median | QQQ ahead |
|---|---:|---:|---:|
| 1 month | +1.10% | +0.74% | 4/7 |
| 3 months | +0.15% | -0.67% | 3/7 |
| 6 months | +0.89% | +1.13% | 4/7 |
| 12 months | +2.79% | +3.81% | 5/7 |

Interpretation: the Restore Point did not consistently precede QQQ underperformance. On average, QQQ still outperformed SPY over the subsequent 6- and 12-month windows. However, this average masks meaningful dispersion: after the January 2022 Restore Point, QQQ lagged SPY by 5.51 percentage points over six months and 10.97 points over twelve months; after the April 2023 Restore Point, QQQ outperformed by 7.94 and 8.49 points over those same horizons. Seven observations are far too few to infer a stable effect.

## Implications
1. The entry rule has a more favorable longer-horizon historical record than the Restore Point has as a signal of imminent QQQ weakness.
2. The Restore Point nevertheless avoids maintaining QQQ exposure through some severe relative drawdowns, notably 2022. Its value may be risk containment rather than consistently exiting before QQQ lags.
3. The evidence does not support delaying the Restore Point, adding an RSI spread threshold, or requiring multiple months of confirmation. The sample is small and outcomes are highly regime-dependent.
4. Keep Candidate A and B frozen. Keep 25% QQQ as an unapproved challenger. No model change.

## Important caveats
- The forward return is a relative ETF adjusted-close proxy, not explicit issuer-level portfolio accounting.
- Entry and Restore Point events are sparse and not independent; 12-month windows overlap.
- The final entry in May 2026 has only six months of forward data in the snapshot; it has no completed 12-month outcome.
- These are in-sample historical descriptions, not a prospective validation.
- This analysis inherits the archived signal ledger's signal construction and does not independently recompute monthly RSI from raw prices.
