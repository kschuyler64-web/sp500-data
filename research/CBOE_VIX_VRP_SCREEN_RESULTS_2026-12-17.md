# CBOE VIX-Implied Minus SPY Realized-Variance Screen Results — 2026-12-17

## Decision

**NOT PROMOTED.** The VIX-implied minus trailing realized-variance proxy did not deliver a robust improvement. The 5% / 20-session target showed a tiny Brier improvement but almost no AUC gain, while top-decile precision and recall declined. The 8% / 60-session target had a better AUC but materially worse Brier, lower top-decile precision and recall, and a higher false-positive rate. The improvements are not consistent enough to justify a portfolio test.

Leading Candidates A and B remain frozen and unchanged.

## Frozen design

- 21-session annualized SPY realized variance = rolling sample variance of adjusted-close log returns multiplied by 252.
- VIX-implied annualized variance = (VIX close / 100)^2.
- VRP proxy = implied variance minus trailing realized variance.
- Features: five-session trailing mean of VRP proxy and five-session absolute change.
- Shift features one XNYS session to respect next-session-open availability.
- CBOE data restricted to XNYS sessions; 34 non-XNYS dates excluded.
- Training: 2008-01-02 through 2018-09-28; 2,706 observations.
- Holdout: 2019-01-02 through 2026-09-18; 1,939 observations.
- Price-only and price-plus-VRP models use identical rows.
- Fixed price features: 20-session momentum, 20-session annualized volatility, distance from 252-session high, and distance from 50-session average.
- StandardScaler fit on training only; L2 logistic regression C=1.0; fixed top-decile alert budget; no holdout tuning.
- Targets: next-20-session minimum SPY adjusted close <= -5%; next-60-session minimum <= -8%.

## Full holdout results

| Target / model | Brier (lower better) | AUC (higher better) | Top-decile precision | Top-decile recall | Top-decile FPR |
|---|---:|---:|---:|---:|---:|
| 5% / price only | 0.13240 | 0.65755 | 28.35% | 18.21% | 8.49% |
| 5% / price + VRP | 0.13183 | 0.65802 | 26.29% | 16.89% | 8.74% |
| 8% / price only | 0.14782 | 0.62055 | 24.23% | 13.95% | 9.18% |
| 8% / price + VRP | 0.15338 | 0.63913 | 19.59% | 11.28% | 9.74% |

For the 5% target, Brier improves by only 0.00057 and AUC by 0.00048, while top-decile precision falls by 2.06 percentage points, recall falls by 1.32 points, and FPR rises by 0.24 points.

For the 8% target, AUC improves by 0.01857, but Brier worsens by 0.00557, top-decile precision falls by 4.64 percentage points, recall falls by 2.67 points, and FPR rises by 0.56 points. The ranking improvement does not translate into better high-risk alerts or calibrated probabilities.

## Stability diagnostics

### 5% / 20-session target

| Sample | Model | N | Events | Brier | AUC |
|---|---|---:|---:|---:|---:|
| Month-end | Price only | 93 | 17 | 0.15548 | 0.63158 |
| Month-end | Price + VRP | 93 | 17 | 0.15195 | 0.63313 |
| 2019-2022 | Price only | 1,008 | 203 | 0.16413 | 0.63817 |
| 2019-2022 | Price + VRP | 1,008 | 203 | 0.16338 | 0.63808 |
| 2023+ | Price only | 931 | 99 | 0.09805 | 0.62994 |
| 2023+ | Price + VRP | 931 | 99 | 0.09767 | 0.62232 |

### 8% / 60-session target

| Sample | Model | N | Events | Brier | AUC |
|---|---|---:|---:|---:|---:|
| Month-end | Price only | 93 | 17 | 0.14941 | 0.68421 |
| Month-end | Price + VRP | 93 | 17 | 0.15484 | 0.72755 |
| 2019-2022 | Price only | 1,008 | 215 | 0.17747 | 0.59989 |
| 2019-2022 | Price + VRP | 1,008 | 215 | 0.18709 | 0.61916 |
| 2023+ | Price only | 931 | 122 | 0.11571 | 0.61347 |
| 2023+ | Price + VRP | 931 | 122 | 0.11689 | 0.64573 |

For the 5% target, subperiod Brier improves modestly but AUC is flat or worse; the full-holdout top-decile metrics deteriorate. For the 8% target, AUC improves in the subperiods, but Brier worsens in every sample and top-decile precision/recall worsen. This is not a robust warning improvement.

## Interpretation and disposition

The implied-minus-realized variance spread may contain information about the price of volatility insurance, but this fixed five-session representation does not improve the high-risk alert set. Better AUC on the 8% target is offset by materially worse calibration and weaker top-decile performance.

**Disposition: NOT PROMOTED / close this feature definition.** Do not tune alternative realized-volatility windows, VRP thresholds, or VIX ratios against this holdout. No portfolio backtest.

## Reproducibility

- Data readiness report: research/CBOE_VIX_VRP_DATA_READINESS_2026-12-17.md.
- Screen specification: research/CBOE_VIX_REALIZED_VARIANCE_SCREEN_SPEC_2026-12-17.md.
- Audit run 50156795416; artifact 17163648041; ZIP SHA-256 d9537de3f5a66bb085f9430f58de888a0c5db77bfee0313cafdf686854551633.
- Screen run 50157056846; artifact 17164720612; ZIP SHA-256 4653fc1c1a00c0eff4bcf09dba0ed231f0274dec259769e43e5f1d6ce54b108e.
- Screen script/workflow: research/cboe_vix_vrp_incremental_screen.py; .github/workflows/cboe-vix-vrp-incremental-screen.yml.

## Limitations

- This is an implied-minus-trailing-realized variance proxy, not a strict ex-ante variance risk premium.
- The FRED VIXCLS cross-check timed out and is not used.
- CBOE history is a current snapshot; no separate historical revision archive is supplied.
- Thirty-four non-XNYS dates in the source file are excluded.
- Daily observations and forward labels overlap, so adjacent observations are dependent.
- This is a predictive screen, not a portfolio backtest; no allocation conclusion is drawn.
