# CBOE SKEW Index Incremental Screen Results — 2026-12-17

## Decision

**NOT PROMOTED.** Adding the two preregistered CBOE SKEW features did not improve the fixed SPY price-only downside predictor. The 5% / 20-session result was essentially flat on Brier but worse on AUC and top-decile precision/recall. The 8% / 60-session result deteriorated substantially on every major metric and across all stability samples. No portfolio test is warranted.

Leading Candidates A and B remain frozen and unchanged.

## Data and availability

- Official CBOE SKEW daily history: https://cdn.cboe.com/api/global/us_indices/daily_prices/SKEW_History.csv
- 9,292 observations, 1990-01-02 through 2026-12-16; SHA-256: `a918b97b1786f7416c23351a71b98fa424d2ae30f4d127265e9b8a32d5cd059e`.
- Five isolated post-2007 one-session omissions: 2011-02-09, 2017-09-14, 2018-12-03, 2019-07-05, 2024-11-29. Only the as-of panel carries forward the last published value for those one sessions, with a stale flag; raw source remains unchanged. A separate 13-day gap occurs in 2000, before the model sample.
- Each SKEW close is available only at the next XNYS session open. The source is a current snapshot; no historical vintage archive was found.

## Frozen design

- Features: five-session trailing mean of latest available SKEW close; five-session absolute change.
- Exact audited SPY panel SHA-256: `7d3e87cdf7b94478e58737252c63c81740bed7a8792df8cd5a1f4a174c0537f6`.
- Training: 2008-01-02 through 2018-09-28, 2,706 observations.
- Holdout: 2019-01-02 through 2026-09-18, 1,939 observations.
- Both models use identical rows and four fixed price features: 20-session momentum, 20-session annualized volatility, distance from 252-session high, distance from 50-session average.
- StandardScaler fit on training only; L2 logistic regression C=1.0; fixed top-decile alert budget; no holdout tuning.
- Targets: next-20-session minimum SPY adjusted close <= -5%; next-60-session minimum <= -8%.

## Full holdout results

| Target / model | Brier | AUC | Top-decile precision | Recall | FPR |
|---|---:|---:|---:|---:|---:|
| 5% / price only | 0.13240 | 0.65755 | 28.35% | 18.21% | 8.49% |
| 5% / price + SKEW | 0.13245 | 0.64103 | 27.84% | 17.88% | 8.55% |
| 8% / price only | 0.14782 | 0.62055 | 24.23% | 13.95% | 9.18% |
| 8% / price + SKEW | 0.15392 | 0.54512 | 18.56% | 10.68% | 9.86% |

The 5% target shows no improvement: Brier worsened by 0.00005, AUC declined by 0.01651, precision declined by 0.51 percentage points and recall by 0.33 points. The 8% target worsened materially: Brier +0.00611, AUC -0.07543, precision -5.67 points and recall -3.26 points.

## Stability diagnostics

| Target | Sample | Price-only Brier / AUC | Price + SKEW Brier / AUC |
|---|---|---:|---:|
| 5% / 20d | Month-end | 0.15548 / 0.63158 | 0.15549 / 0.60526 |
| 5% / 20d | 2019–2022 | 0.16413 / 0.63817 | 0.16420 / 0.63394 |
| 5% / 20d | 2023+ | 0.09805 / 0.62994 | 0.09807 / 0.57133 |
| 8% / 60d | Month-end | 0.14941 / 0.68421 | 0.15660 / 0.59752 |
| 8% / 60d | 2019–2022 | 0.17747 / 0.59989 | 0.18426 / 0.55625 |
| 8% / 60d | 2023+ | 0.11571 / 0.61347 | 0.12108 / 0.42981 |

SKEW augmentation is worse on both Brier and AUC in every reported stability sample for both targets.

## Disposition

**NOT PROMOTED / close this feature definition.** Do not tune alternate SKEW windows, thresholds or transformations against this holdout. No portfolio backtest. Do not modify Leading Candidate A or B.

## Reproducibility

- Specification: `research/CBOE_SKEW_SCREEN_SPEC_2026-12-17.md`.
- Audit script/workflow: `research/cboe_skew_retrieve_audit.py`; `.github/workflows/cboe-skew-audit.yml`.
- Screen script/workflow: `research/cboe_skew_incremental_screen.py`; `.github/workflows/cboe-skew-incremental-screen.yml`.
- Audit run 50154198949; artifact 17161958111.
- Screen run 50154712844; artifact 17162529230; ZIP SHA-256 `eac5760212f63491a4b14d497fe447036495ef882997cf86e9429fd6a2bccfa6`.
- Per-output SHA-256 values are recorded in artifact `run_manifest.json`.

## Limitations

Predictive screen only, not a portfolio backtest. The current SKEW file has no separate historical vintage archive. Daily forward labels overlap, so adjacent observations are dependent.
