# BPBCI / Market Pattern Recognition — Chronological Analog Diagnostic v1

**Date:** 2026-12-09  
**Purpose:** Test whether a simple nearest-historical-analog estimate improves forward-return estimates at observable recovery milestones, using only previously matured historical episodes.

## 1. Design

The analysis uses the 39-event baseline market-pattern event library and the point-in-time milestone ledger from the preceding audit.

Milestones:
- First close at least 3% above the running low observed since the -5% event threshold crossing.
- First close above the trailing 5-session SMA.
- First frozen BPBCI breadth reversal.
- First frozen BPBCI breadth-plus-volume confirmation.

For every query event:
- Only earlier events of the same milestone type were eligible.
- For a given 20/60/120-session horizon, a prior event was eligible only if its forward outcome had fully matured on or before the query date.
- Robust scaling (median/IQR, with standard-deviation fallback) was fitted only on the eligible historical training events.
- Euclidean distance was calculated on the standardized feature set.
- The 5, 10, or 15 closest analogs were used where that many matured observations existed.
- Forecast = median forward return of selected analogs.
- Baseline = median forward return of all eligible prior events in the same milestone cohort.
- No missing values were imputed.

Price-only features: 63-session drawdown, distance from 20/50/200-day SMAs, 20-session slopes of 50/200-day SMAs, 5/20-session returns, and 20-session realized volatility.

For BPBCI breadth/volume cohorts, an additional model included exact-date 20/50/200-day breadth, five-session changes in 20/50-day breadth, 3-session advancing-volume share and its 3-session change. These features were included only when observed and quality-verified.

This is a chronological event-level diagnostic, not a fully independent prospective model. It is not a portfolio backtest.

## 2. Sample coverage

| Milestone | Events with signal | Query forecasts with 5 analogs | With 10 analogs | With 15 analogs |
|---|---:|---:|---:|---:|
| 3% above running low | 39 | 32 | 28 | 23 |
| Close above 5-day SMA | 39 | 32 | 28 | 23 |
| BPBCI breadth reversal | 11 | 6 | 1 | 0 |
| BPBCI breadth + volume | 7 | 2 | 0 | 0 |

Forecast counts above are per horizon; the 20/60/120 horizon rows are separately evaluated. The BPBCI cohorts are far too small for reliable nearest-neighbor validation.

## 3. Price-only analog results

Mean absolute error (MAE) of median-return forecast, percentage points:

| Milestone | Horizon | k=5 analog MAE | k=5 prior median MAE | k=10 analog MAE | k=10 prior median MAE | k=15 analog MAE | k=15 prior median MAE |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3% above running low | 20 | 3.62 | 3.58 | 3.51 | 3.53 | 3.60 | 3.62 |
| 3% above running low | 60 | 4.73 | 3.95 | 3.93 | 3.72 | 3.87 | 3.75 |
| 3% above running low | 120 | 9.71 | 8.50 | 8.04 | 7.56 | 5.99 | 5.82 |
| Close above 5-day SMA | 20 | 3.89 | 4.06 | 3.75 | 3.93 | 3.86 | 3.98 |
| Close above 5-day SMA | 60 | 5.96 | 4.80 | 4.55 | 4.55 | 4.36 | 4.30 |
| Close above 5-day SMA | 120 | 9.01 | 7.61 | 7.53 | 7.13 | 5.68 | 5.20 |

The analog forecast does not consistently beat the simple prior-event median. A few 20-session estimates improve modestly, but 60/120-session MAE is generally worse or very similar. Directional accuracy is also broadly similar to the unconditional prior median; no durable advantage is established.

## 4. BPBCI analog results

- Breadth-reversal cohort: only six 5-neighbor forecasts per horizon and one 10-neighbor forecast. Adding breadth/volume features to price features did not produce a consistent improvement over the price-only analogs.
- Breadth-plus-volume cohort: only two 5-neighbor forecasts per horizon; no 10- or 15-neighbor forecasts were possible.
- Apparent high directional accuracy in two observations is not meaningful evidence.
- These counts are based on the 39-event all-time-high event library. They are not the same episode definition as the earlier 32-episode BPBCI pullback audit.

## 5. Interpretation

1. The first point-in-time nearest-analog pass does **not** show that similarity matching improves forward-return estimates over a simple historical prior.
2. The lack of improvement is not proof that historical patterns are useless. The current sample is small, features are simple, event definitions are sensitive, and the selected milestones are broad.
3. BPBCI-specific analog results are not statistically interpretable with six or two query forecasts.
4. More features or more complex distance metrics should not be added merely to improve in-sample fit. The next improvement should be methodological: expand the number of valid point-in-time snapshots without splitting one market episode into pseudo-independent events, and explicitly test recovery persistence/failure outcomes in addition to return forecasts.
5. Keep the k=5/10/15 results as predeclared diagnostics. Do not choose a preferred k based on these results.

## 6. Limitations

- Event episodes are retrospectively defined by a -5% drawdown from running all-time high and a 99%-of-peak recovery boundary. Those labels are used only for evaluation/grouping; the trigger dates themselves are point-in-time observable.
- The event library contains 39 episodes, with a few long-duration bear/recovery events that are not independent market environments.
- The 2026 episode is right-censored at 2026-12-03; its forward labels are incomplete.
- Features use adjusted-close proxies and exact-date breadth. Verified directional-volume history begins 2010-03-01.
- No VIX feature is included.
- No trade execution, costs, allocation or portfolio CAGR is modeled.
- No model is adopted.

## 7. Decision and next work

- Do not adopt nearest-neighbor analog matching as a signal or forecast model based on v1.
- Preserve the current price-only and BPBCI analog results as a baseline.
- Next investigate a richer *point-in-time sequence* representation: short rolling paths (e.g., 5/10/20-session trajectories of price, breadth and volatility) rather than one snapshot, with event-level grouping and strict chronological maturity rules.
- Evaluate recovery persistence, renewed-lows, and downside excursion in addition to forward return.
- Keep the model simple and report whether sequence similarity adds anything beyond price-only and unconditional historical priors.
- No BPBCI thresholds or frozen investment models change.

## 8. Reproducibility

- Script: `bpbci_chronological_analog_diagnostic_v1.py`
- Match ledger: `bpbci_chronological_analog_matches_v1.csv`
- Summary: `bpbci_chronological_analog_summary_v1.csv`
- Manifest: `bpbci_chronological_analog_manifest_v1.json`
- Input and output hashes are in the manifest.