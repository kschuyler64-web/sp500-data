# CBOE Index Put/Call Ratio Incremental Screen Results — 2026-12-17

## Decision

**NOT PROMOTED.** CBOE index put/call activity did not provide robust incremental warning value beyond the fixed SPY price-only predictor. The 5% / 20-session target showed a small improvement in top-decile precision and recall, but Brier worsened and AUC was essentially unchanged. The 8% / 60-session target deteriorated materially, with lower AUC, worse Brier, lower top-decile precision/recall, and a higher false-positive rate. No portfolio test is warranted.

Leading Candidates A and B remain frozen and unchanged.

## Data and timing

- Official CBOE legacy CSV plus dated daily JSON endpoint; combined source hash 239179f6660c92c4a8674c6e70efb9334594dbb8020302538bf9d387e3953819.
- 5,061 complete XNYS sessions from 2006-11-01 through 2026-12-15; 1,808/1,808 current API sessions successful.
- Pre-2012-06-01 data excluded because CBOE documents a change in the index-volume source methodology.
- CBOE trade-date ratio is available to the model only at the next XNYS session open.
- The 2019-10 source transition has no overlapping business day for direct reconciliation; CBOE data are exchange-specific and not guaranteed accurate.

## Fixed features

1. Five-session trailing mean of CBOE index put/call ratio.
2. Five-session absolute change in the ratio.

No alternative horizons, thresholds, z-scores, percentiles, or equity/total put-call subseries were tested.

## Matched predictive design

- SPY input: exact audited panel, CSV SHA-256 7d3e87cdf7b94478e58737252c63c81740bed7a8792df8cd5a1f4a174c0537f6.
- Training: 2012-06-11 through 2018-09-28, 1,587 matched observations.
- Holdout: 2019-01-02 through 2026-09-18, 1,939 observations.
- Price-only and price-plus-CBOE models use identical dates and rows.
- Fixed price features: 20-session momentum, 20-session annualized volatility, distance from 252-session high, and distance from 50-session average.
- StandardScaler fit on training only; L2 logistic regression C=1.0; fixed top-decile alert budget; no holdout tuning.
- Targets: next-20-session minimum SPY adjusted close <= -5%; next-60-session minimum <= -8%.

## Full holdout results

| Target / model | Brier (lower better) | AUC (higher better) | Top-decile precision | Top-decile recall | Top-decile FPR |
|---|---:|---:|---:|---:|---:|
| 5% / price only | 0.13964 | 0.49622 | 16.49% | 10.60% | 9.90% |
| 5% / price + CBOE | 0.14024 | 0.49780 | 19.07% | 12.25% | 9.59% |
| 8% / price only | 0.15466 | 0.50105 | 22.68% | 13.06% | 9.36% |
| 8% / price + CBOE | 0.15707 | 0.44997 | 9.28% | 5.34% | 10.99% |

For the 5% target, top-decile precision rose by 2.58 percentage points and recall by 1.66 points, with a 0.31-point reduction in false-positive rate. However, Brier worsened by 0.00060 and AUC improved by only 0.00158. That is a small, mixed result, not a robust model improvement.

For the 8% target, Brier worsened by 0.00241, AUC fell by 0.05109, top-decile precision fell by 13.40 percentage points, recall fell by 7.72 points, and false-positive rate rose by 1.62 points.

## Stability diagnostics

### 5% / 20-session target

| Sample | Model | N | Events | Brier | AUC |
|---|---|---:|---:|---:|---:|
| Month-end | Price only | 93 | 17 | 0.16538 | 0.52477 |
| Month-end | Price + CBOE | 93 | 17 | 0.16768 | 0.50851 |
| 2019-2022 | Price only | 1,008 | 203 | 0.18033 | 0.45809 |
| 2019-2022 | Price + CBOE | 1,008 | 203 | 0.18153 | 0.47522 |
| 2023+ | Price only | 931 | 99 | 0.09558 | 0.62334 |
| 2023+ | Price + CBOE | 931 | 99 | 0.09553 | 0.62465 |

### 8% / 60-session target

| Sample | Model | N | Events | Brier | AUC |
|---|---|---:|---:|---:|---:|
| Month-end | Price only | 93 | 17 | 0.16457 | 0.44892 |
| Month-end | Price + CBOE | 93 | 17 | 0.16836 | 0.37229 |
| 2019-2022 | Price only | 1,008 | 215 | 0.19283 | 0.43935 |
| 2019-2022 | Price + CBOE | 1,008 | 215 | 0.19418 | 0.40448 |
| 2023+ | Price only | 931 | 122 | 0.11333 | 0.67053 |
| 2023+ | Price + CBOE | 931 | 122 | 0.11690 | 0.50907 |

The 5% model has mixed subperiod results: a slight AUC gain in both subperiods but worse Brier in 2019-2022 and nearly unchanged Brier in 2023+. Month-end diagnostics worsen. The 8% model is worse in every reported diagnostic sample, particularly after 2023.

## Interpretation and disposition

The CBOE index put/call ratio may describe options-market hedging activity, but the fixed five-session level/change representation does not improve the downside warning model robustly. A small improvement in the 5% top-decile statistics is outweighed by worse Brier and no meaningful AUC gain; the 8% target becomes substantially worse.

**Disposition: NOT PROMOTED / close this feature definition.** Do not tune alternative ratios, windows, thresholds, or transformations against this holdout. No portfolio backtest. Leading Candidates A and B remain unchanged.

## Reproducibility

- Data readiness report: research/CBOE_INDEX_PUT_CALL_DATA_READINESS_2026-12-17.md.
- Screen specification: research/CBOE_INDEX_PUT_CALL_SCREEN_SPEC_2026-12-17.md.
- Retrieval script/workflow: research/cboe_index_put_call_retrieve_audit.py; .github/workflows/cboe-index-put-call-audit.yml.
- Screen script/workflow: research/cboe_index_put_call_incremental_screen.py; .github/workflows/cboe-index-put-call-incremental-screen.yml.
- Final data audit run 50151749354; artifact 17160698146; ZIP SHA-256 bd0a28d87c56cbe6b01234bc83ffae79425d68a69fc3fc8a6ae88140f91e261d.
- Final screen run 50152848164; artifact 17162556737; ZIP SHA-256 3c4c64f97523e3838cb9f92c61fe9f853dba51039c31e3be0789bdbe2cdabadd.

## Limitations

- CBOE data are an exchange-specific index-options subset, not all U.S. index options.
- CBOE's convenience data are not guaranteed accurate.
- Legacy and current JSON sources have no overlapping business day for direct reconciliation.
- The 2012 volume methodology break is excluded from the model sample.
- Daily observations and forward labels overlap, so adjacent observations are not independent.
- This is a predictive screen, not a portfolio backtest; no allocation conclusion is drawn.
