# CBOE SKEW Index Incremental Screen Results — 2026-12-17

## Decision

**NOT PROMOTED.** The CBOE SKEW Index did not improve the fixed SPY price-only downside predictor. The 5% / 20-session target deteriorated slightly across principal metrics. The 8% / 60-session target deteriorated materially, including lower AUC, worse Brier, lower top-decile precision and recall, and a higher false-positive rate. No portfolio test is warranted.

Leading Candidates A and B remain frozen and unchanged.

## Frozen design

- Features: five-session trailing mean of the latest available SKEW close; five-session absolute change in the latest available SKEW close.
- Availability: next XNYS session open after trade date.
- Five isolated source omissions (2011-02-09, 2017-09-14, 2018-12-03, 2019-07-05, 2024-11-29) were carried forward for one session only in the daily as-of panel, with stale flags. Raw source was not altered.
- Training: 2008-01-02 through 2018-09-28; 2,706 observations.
- Holdout: 2019-01-02 through 2026-09-18; 1,939 observations.
- Price-only and price-plus-SKEW models use identical rows.
- Fixed price features: 20-session momentum, 20-session annualized volatility, distance from 252-session high, and distance from 50-session average.
- StandardScaler fit on training only; L2 logistic regression C=1.0; fixed top-decile alert budget; no holdout tuning.
- Targets: next-20-session minimum SPY adjusted close <= -5%; next-60-session minimum <= -8%.

## Full holdout results

| Target / model | Brier (lower better) | AUC (higher better) | Top-decile precision | Top-decile recall | Top-decile FPR |
|---|---:|---:|---:|---:|---:|
| 5% / price only | 0.13240 | 0.65755 | 28.35% | 18.21% | 8.49% |
| 5% / price + SKEW | 0.13245 | 0.64103 | 27.84% | 17.88% | 8.55% |
| 8% / price only | 0.14782 | 0.62055 | 24.23% | 13.95% | 9.18% |
| 8% / price + SKEW | 0.15392 | 0.54512 | 18.56% | 10.68% | 9.86% |

For the 5% target, Brier worsened slightly by 0.00005, AUC fell by 0.01651, top-decile precision fell by 0.51 percentage points, and recall fell by 0.33 points. The 8% target was materially worse: Brier increased by 0.00611, AUC fell by 0.07543, precision fell by 5.67 percentage points, recall fell by 3.26 points, and FPR increased by 0.69 points.

## Stability diagnostics

### 5% / 20-session target

| Sample | Model | N | Events | Brier | AUC |
|---|---|---:|---:|---:|---:|
| Month-end | Price only | 93 | 17 | 0.15548 | 0.63158 |
| Month-end | Price + SKEW | 93 | 17 | 0.15549 | 0.60526 |
| 2019-2022 | Price only | 1,008 | 203 | 0.16413 | 0.63817 |
| 2019-2022 | Price + SKEW | 1,008 | 203 | 0.16420 | 0.63394 |
| 2023+ | Price only | 931 | 99 | 0.09805 | 0.62994 |
| 2023+ | Price + SKEW | 931 | 99 | 0.09807 | 0.57133 |

### 8% / 60-session target

| Sample | Model | N | Events | Brier | AUC |
|---|---|---:|---:|---:|---:|
| Month-end | Price only | 93 | 17 | 0.14941 | 0.68421 |
| Month-end | Price + SKEW | 93 | 17 | 0.15660 | 0.59752 |
| 2019-2022 | Price only | 1,008 | 215 | 0.17747 | 0.59989 |
| 2019-2022 | Price + SKEW | 1,008 | 215 | 0.18426 | 0.55625 |
| 2023+ | Price only | 931 | 122 | 0.11571 | 0.61347 |
| 2023+ | Price + SKEW | 931 | 122 | 0.12108 | 0.42981 |

The 5% target worsens in every diagnostic sample. The 8% target worsens in every diagnostic sample, with particularly severe deterioration in 2023+.

## Interpretation and disposition

SKEW measures the market price of S&P 500 left-tail risk, but the tested five-session level/change features did not add reliable warning information beyond the existing price features. The result is negative across both horizons and all stability diagnostics.

**Disposition: NOT PROMOTED / close this feature definition.** Do not tune thresholds, z-scores, alternate lookbacks, or SKEW/VIX combinations against this holdout. No portfolio backtest.

## Additional methodology caveat

CBOE has an active SKEW methodology-change process. Its 2025 consultation results said a change was appropriate and further analysis would follow. A second consultation dated October 5, 2026 proposed a new methodology and historical restatement from January 22, 2013. In the official sources checked as of 2026-12-17, no final effective-date notice was located. A future restatement could create a structural break in the SKEW history; do not rely on this screen as a permanent validation of a future revised SKEW series.

## Reproducibility

- Data readiness report: research/CBOE_SKEW_DATA_READINESS_2026-12-17.md.
- Screen specification: research/CBOE_SKEW_SCREEN_SPEC_2026-12-17.md.
- Audit run 50154198949; artifact 17161958111; ZIP SHA-256 43ac28247284e813f4caa264f4d4f6ed0c85f613b1ca6e2c2b4c6ad67c150154.
- Screen run 50154712844; artifact 17162529230; ZIP SHA-256 eac5760212f63491a4b14d497fe447036495ef882997cf86e9429fd6a2bccfa6.
- Screen script/workflow: research/cboe_skew_incremental_screen.py; .github/workflows/cboe-skew-incremental-screen.yml.

## Limitations

- CBOE history is a current snapshot; no separate historical revision archive is supplied.
- Five one-session source omissions are handled only as stale as-of values; no raw source values are invented.
- A 13-day gap occurs in 2000, before the model sample.
- CBOE is considering methodology changes that may restate post-2013 history.
- Daily observations and forward labels overlap, so adjacent observations are dependent.
- This is a predictive screen, not a portfolio backtest; no allocation conclusion is drawn.
