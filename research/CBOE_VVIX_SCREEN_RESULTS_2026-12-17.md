# CBOE VVIX Incremental Screen Results — 2026-12-17

## Decision

**NOT PROMOTED.** VVIX did not improve the fixed SPY price-only downside predictor robustly. For the 5% / 20-session target, AUC improved by only 0.00179, but Brier worsened and top-decile precision/recall declined. For the 8% / 60-session target, Brier and AUC both worsened, as did top-decile precision, recall, and false-positive rate. No portfolio test is warranted.

Leading Candidates A and B remain frozen and unchanged.

## Frozen design

- Features: five-session trailing mean of the latest available VVIX close; five-session absolute change in the latest available VVIX close.
- Availability: next XNYS session open after trade date.
- Two isolated source omissions (2010-11-11, 2013-05-13) were carried forward for one session only in the daily as-of panel, with stale flags. Raw source was not altered.
- Training: 2008-01-02 through 2018-09-28; 2,706 observations.
- Holdout: 2019-01-02 through 2026-09-18; 1,939 observations.
- Price-only and price-plus-VVIX models use identical rows.
- Fixed price features: 20-session momentum, 20-session annualized volatility, distance from 252-session high, and distance from 50-session average.
- StandardScaler fit on training only; L2 logistic regression C=1.0; fixed top-decile alert budget; no holdout tuning.
- Targets: next-20-session minimum SPY adjusted close <= -5%; next-60-session minimum <= -8%.

## Full holdout results

| Target / model | Brier (lower better) | AUC (higher better) | Top-decile precision | Top-decile recall | Top-decile FPR |
|---|---:|---:|---:|---:|---:|
| 5% / price only | 0.13240 | 0.65755 | 28.35% | 18.21% | 8.49% |
| 5% / price + VVIX | 0.13274 | 0.65934 | 26.29% | 16.89% | 8.74% |
| 8% / price only | 0.14782 | 0.62055 | 24.23% | 13.95% | 9.18% |
| 8% / price + VVIX | 0.14875 | 0.59705 | 19.59% | 11.28% | 9.74% |

The 5% target's AUC improvement is negligible and is offset by a worse Brier score and weaker top-decile precision/recall. The 8% target worsens on every principal metric.

## Stability diagnostics

### 5% / 20-session target

| Sample | Model | N | Events | Brier | AUC |
|---|---|---:|---:|---:|---:|
| Month-end | Price only | 93 | 17 | 0.15548 | 0.63158 |
| Month-end | Price + VVIX | 93 | 17 | 0.15377 | 0.64706 |
| 2019-2022 | Price only | 1,008 | 203 | 0.16413 | 0.63817 |
| 2019-2022 | Price + VVIX | 1,008 | 203 | 0.16430 | 0.63973 |
| 2023+ | Price only | 931 | 99 | 0.09805 | 0.62994 |
| 2023+ | Price + VVIX | 931 | 99 | 0.09857 | 0.62956 |

### 8% / 60-session target

| Sample | Model | N | Events | Brier | AUC |
|---|---|---:|---:|---:|---:|
| Month-end | Price only | 93 | 17 | 0.14941 | 0.68421 |
| Month-end | Price + VVIX | 93 | 17 | 0.14957 | 0.67415 |
| 2019-2022 | Price only | 1,008 | 215 | 0.17747 | 0.59989 |
| 2019-2022 | Price + VVIX | 1,008 | 215 | 0.17903 | 0.59607 |
| 2023+ | Price only | 931 | 122 | 0.11571 | 0.61347 |
| 2023+ | Price + VVIX | 931 | 122 | 0.11597 | 0.58440 |

The 5% target has mixed subperiod diagnostics and no robust full-holdout improvement. The 8% target worsens in every diagnostic sample.

## Interpretation and disposition

VVIX is a plausible measure of volatility-market stress, but its fixed five-session level/change features do not improve the downside warning model reliably. The slight 5% AUC lift is not enough to offset weaker Brier and top-decile statistics; the 8% target is worse.

**Disposition: NOT PROMOTED / close this feature definition.** Do not tune alternate windows, thresholds, z-scores, or VVIX/VIX ratios against this holdout. No portfolio backtest.

## Reproducibility

- Data readiness report: research/CBOE_VVIX_DATA_READINESS_2026-12-17.md.
- Screen specification: research/CBOE_VVIX_SCREEN_SPEC_2026-12-17.md.
- Audit run 50155429680; artifact 17161559328; ZIP SHA-256 e405c821403486017c27187816db399101f2ce282073940af3ba15d1930a35b4.
- Screen run 50155677780; artifact 17164105195; ZIP SHA-256 0301188ca1c85ad4567378e8a5a7b378c889b4b6452f62583883b5c30778501e.
- Screen script/workflow: research/cboe_vvix_incremental_screen.py; .github/workflows/cboe-vvix-incremental-screen.yml.

## Limitations

- CBOE history is a current snapshot; no separate historical revision archive is supplied.
- Two one-session source omissions are handled only as stale as-of values; no raw source values are invented.
- VVIX uses Cboe Options Exchange (C1) data, not all VIX options venues.
- Daily observations and forward labels overlap, so adjacent observations are dependent.
- This is a predictive screen, not a portfolio backtest; no allocation conclusion is drawn.
