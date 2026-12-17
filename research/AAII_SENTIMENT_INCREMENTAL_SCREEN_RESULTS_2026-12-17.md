# AAII Investor Sentiment Incremental Screen Results — 2026-12-17

## Decision

**NOT PROMOTED.** AAII sentiment did not add robust incremental warning value to the fixed SPY price-only predictor. It worsened the 5% / 20-session downside model materially. It produced a negligible Brier improvement on the 8% / 60-session target, but AUC declined and the improvement did not hold consistently across month-end and later-period diagnostics. Do not run a portfolio backtest or tune alternative AAII feature combinations against this holdout. Leading Candidates A and B remain frozen.

## Data source and integrity

- Official workbook: https://www.aaii.com/files/surveys/sentiment.xls
- No-login download succeeded; workbook SHA-256: e96051b03a7d8b1b46eef6b01b18cfffdd61062c0ed098524025a09c28fff02c.
- Main series used: 1,041 weekly reports, 2007-01-04 through 2026-12-17.
- AAII's transition from mailed sampling to online member voting around 2000 is the reason the model sample excludes pre-2000 survey data.
- The 2021-01-13 missing survey week was not imputed; AAII confirms a software error prevented tabulation. The last actually published reading remained the latest available until the Jan. 21 release.
- The exact SPY input from the prior audited screen was reused; CSV SHA-256 7d3e87cdf7b94478e58737252c63c81740bed7a8792df8cd5a1f4a174c0537f6.

## Availability convention and features

- AAII reports that results are published Thursday mornings. The model conservatively makes each observation available at the next XNYS session strictly after the workbook's reported date.
- Between weekly reports, the daily panel carries forward only the last actually published observation; no synthetic weekly rows are created.
- Fixed features: bullish share, bearish share, four-report change in bullish share, and four-report change in bearish share. Neutral is redundant; workbook full-history averages and standard-deviation fields were not used.

## Matched test design

- Training: 2008-01-02 through 2018-09-28; 2,706 observations.
- Holdout: 2019-01-02 through 2026-09-18; 1,939 observations.
- Price-only comparator and price-plus-AAII challenger use exactly the same dates and rows.
- Fixed price features: 20-session momentum, 20-session annualized volatility, distance from 252-session high, and distance from 50-session average.
- StandardScaler fit on training only; L2 logistic regression C=1.0; fixed top-decile alert budget; no holdout tuning.
- Targets: next-20-session minimum SPY adjusted close <= -5%; next-60-session minimum adjusted close <= -8%.

## Full holdout results

| Target / model | Brier (lower better) | AUC (higher better) | Top-decile precision | Top-decile recall | Top-decile FPR |
|---|---:|---:|---:|---:|---:|
| 5% / price only | 0.13240 | 0.65755 | 28.35% | 18.21% | 8.49% |
| 5% / price + AAII | 0.13817 | 0.58151 | 25.26% | 16.23% | 8.86% |
| 8% / price only | 0.14782 | 0.62055 | 24.23% | 13.95% | 9.18% |
| 8% / price + AAII | 0.14760 | 0.61723 | 25.26% | 14.54% | 9.05% |

The 5% target deteriorated on every principal metric. The 8% target's Brier improvement was only 0.00022, while AUC declined by 0.00332. Top-decile precision and recall improved by about one percentage point or less, with only a slight reduction in false-positive rate. This is too small and inconsistent to establish incremental value.

## Stability diagnostics

### 5% / 20-session target

| Sample | Model | N | Events | Brier | AUC |
|---|---|---:|---:|---:|---:|
| Month-end | Price only | 93 | 17 | 0.15548 | 0.63158 |
| Month-end | Price + AAII | 93 | 17 | 0.15893 | 0.59211 |
| 2019-2022 | Price only | 1,008 | 203 | 0.16413 | 0.63817 |
| 2019-2022 | Price + AAII | 1,008 | 203 | 0.17146 | 0.58296 |
| 2023+ | Price only | 931 | 99 | 0.09805 | 0.62994 |
| 2023+ | Price + AAII | 931 | 99 | 0.10212 | 0.56069 |

### 8% / 60-session target

| Sample | Model | N | Events | Brier | AUC |
|---|---|---:|---:|---:|---:|
| Month-end | Price only | 93 | 17 | 0.14941 | 0.68421 |
| Month-end | Price + AAII | 93 | 17 | 0.14965 | 0.66022 |
| 2019-2022 | Price only | 1,008 | 215 | 0.17747 | 0.59989 |
| 2019-2022 | Price + AAII | 1,008 | 215 | 0.17500 | 0.61313 |
| 2023+ | Price only | 931 | 122 | 0.11571 | 0.61347 |
| 2023+ | Price + AAII | 931 | 122 | 0.11793 | 0.56796 |

The only favorable diagnostic is the 2019-2022 8% target, where Brier and AUC improve modestly. The effect reverses in 2023+, and month-end results are slightly worse. The 5% target deteriorates in every diagnostic sample. This is not robust enough to advance.

## Interpretation and disposition

AAII's survey may still be useful as a broad contrarian sentiment gauge, but the fixed four-feature representation tested here did not produce reliable incremental warning value beyond the existing SPY price features. A tiny 8% target Brier improvement does not offset the 5% target deterioration and the lack of temporal stability.

**Disposition: NOT PROMOTED / close this feature definition.** No feature, threshold, or horizon sweep. No portfolio backtest. Leading Candidates A and B remain unchanged.

## Reproducibility

- Screen script: research/aaii_sentiment_incremental_screen.py.
- Workflow: .github/workflows/aaii-sentiment-incremental-screen.yml.
- Successful run: 50150219844.
- Artifact: 17160642387.
- ZIP SHA-256: 55bbd7585c615fdc2d6e96204a783931f316d9de18e0db636989453a37359232.
- The artifact includes the raw pinned XLS, per-report features, daily aligned panel, predictions, holdout metrics, calibration deciles, and stability diagnostics.

## Limitations

- The one-session availability lag is conservative but the workbook does not provide exact intraday publication timestamps.
- The historical XLS is a current snapshot rather than a complete point-in-time vintage archive.
- The survey methodology changed from mailed random sampling to online member voting around 2000; the model sample starts in 2007.
- One survey week (ending 2021-01-13) was not tabulated due to an AAII-documented software error.
- Daily observations and forward labels overlap, so adjacent observations are not independent.
- This is a predictive screen, not a portfolio test; no allocation conclusion is drawn.
