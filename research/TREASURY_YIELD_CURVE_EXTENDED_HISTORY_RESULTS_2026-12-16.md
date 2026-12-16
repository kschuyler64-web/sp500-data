# Extended-History Treasury Yield-Curve Inversion / Re-Steepening Screen — Results (2026-12-16)

## Executive decision

**NOT PROMOTED.** Extending the SPY training history back to 1994 fixed the earlier training-coverage problem: the 10Y-2Y and 10Y-3M inversion/re-steepening flags now vary in training and receive nonzero fitted coefficients. However, the resulting holdout performance is not stable enough to support an actionable warning signal.

- The primary 10Y-3M combined model is clearly worse than price-only for both targets.
- The 10Y-2Y combined model shows modest full-holdout improvement for the 8%/60-session event, but the advantage reverses in the 2023+ subperiod and is not confirmed by the month-end AUC. The 5%/20-session result is also mixed.
- No portfolio overlay or allocation change is justified.

This extended-history run supersedes the earlier provisional inference that 10Y-2Y inversion features had not been tested. The earlier 2007-start run remains in the archive, but this is the correct coverage test for inversion flags.

## Run and data provenance

- Successful workflow run: [49909820651](https://github.com/kschuyler64-web/sp500-data/actions/runs/49909820651)
- Artifact: `treasury-yield-curve-extended-history-49909820651`
- Artifact ID: `17049174763`
- Artifact ZIP SHA-256: `343beb4359820cdc7a2e72929371306fb5ce4f99e9a0e5b7f0865cdecdbbb0c2`
- Script: `research/treasury_yield_curve_extended_history_screen.py`
- Specification: `research/TREASURY_YIELD_CURVE_EXTENDED_HISTORY_SPEC_2026-12-16.md`
- SPY Yahoo adjusted-close CSV SHA-256: `b5f0aba038d7cb5f37b5b84af722672b4c696cf0b8ccdfcde2304a9567c97f74`
- FRED input hashes match the previous curve screen:
  - DGS10: `aaf505975c8ba649ff8e11c4e59daf6b17fa67c28157502ed67732059925f3a8`
  - DGS3MO: `4d46cbebfcfc74ddb1ab0e5c4b43d667f5e9317f99aafb8b5ec837649343c933`
  - DGS2: `961aa0dfe3e477401b3c415a4dae4f9cdc4838fe4fb0b08e4fde7e12d107f8ca`
- SPY history: 1993-01-29 to 2026-12-16.
- Valid feature history: 1994-01-26 to 2026-09-22.
- Training: 6,214 observations, 1994-01-26 to 2018-09-28.
- Holdout: 1,941 observations, 2019-01-02 to 2026-09-22.

## Method

The extended-history run preserved the previous specification:
- Primary spread: DGS10-DGS3MO (10Y-3M).
- Confirmatory spread: DGS10-DGS2 (10Y-2Y).
- Features for each curve: current level, 20- and 63-observation changes, current inversion flag, any inversion during prior 126 observations, and positive 20-observation steepening after a recent inversion.
- SPY price features: 20-session momentum, 20-session annualized volatility, distance from 252-session high, and gap versus 50-session SMA.
- Targets: next-20-session minimum SPY adjusted close at least 5% below signal close; next-60-session minimum at least 8% below signal close.
- StandardScaler fit on training only; L2 logistic regression C=1.0.
- Fixed top-decile alert budget; month-end and 2019-2022 / 2023+ diagnostics use the same fitted models.
- FRED observations remain conservatively aligned to the second XNYS session strictly after the observation date.

## Critical feature-coverage audit

The extended training window contains actual inversion episodes:
- 10Y-3M training: 384 current-inversion observations, 1,012 recent-inversion observations, 525 steepening-after-inversion observations.
- 10Y-2Y training: 493 current-inversion observations, 1,010 recent-inversion observations, 561 steepening-after-inversion observations.

All six inversion/re-steepening feature types therefore had training variation. Unlike the earlier 2008-2018 training run, the 10Y-2Y binary features could be learned; their coefficients are nonzero in the fitted models.

## Full holdout results

| Model | Target | Brier | Brier skill vs constant | AUC | Top-decile event rate | Top-decile recall |
|---|---|---:|---:|---:|---:|---:|
| PRICE_ONLY | 5% / 20 sessions | 0.13186 | -0.0037 | **0.66039** | 27.69% | 17.88% |
| 10Y3M_ONLY | 5% / 20 sessions | 0.13452 | -0.0239 | 0.50531 | 15.38% | 9.93% |
| PRICE_PLUS_10Y3M | 5% / 20 sessions | 0.13710 | -0.0435 | 0.61102 | 22.56% | 14.57% |
| 10Y2Y_ONLY | 5% / 20 sessions | 0.13569 | -0.0328 | 0.49588 | 12.82% | 8.28% |
| PRICE_PLUS_10Y2Y | 5% / 20 sessions | **0.13011** | +0.0097 | 0.65160 | **30.26%** | **19.54%** |
| PRICE_ONLY | 8% / 60 sessions | 0.15097 | -0.0473 | 0.59106 | 17.44% | 10.03% |
| 10Y3M_ONLY | 8% / 60 sessions | 0.14970 | -0.0385 | 0.51186 | 21.54% | 12.39% |
| PRICE_PLUS_10Y3M | 8% / 60 sessions | 0.16275 | -0.1290 | 0.50233 | 16.92% | 9.73% |
| 10Y2Y_ONLY | 8% / 60 sessions | 0.14803 | -0.0269 | 0.53205 | 20.51% | 11.80% |
| PRICE_PLUS_10Y2Y | 8% / 60 sessions | **0.14902** | -0.0338 | **0.61625** | **23.59%** | **13.57%** |

Lower Brier is better; higher AUC, top-decile event rate, and recall are better.

## Subperiod and month-end stability

### 8% / 60-session target — PRICE_ONLY vs PRICE_PLUS_10Y2Y

| Sample | Price-only Brier | Price + 10Y2Y Brier | Price-only AUC | Price + 10Y2Y AUC |
|---|---:|---:|---:|---:|
| Full holdout | 0.15097 | **0.14902** | 0.59106 | **0.61625** |
| Month-end (93 observations, 17 events) | **0.15299** | 0.15078 | **0.65016** | 0.62616 |
| 2019–2022 | 0.18017 | **0.16804** | 0.59223 | **0.71875** |
| 2023+ | **0.11942** | 0.12847 | **0.53447** | 0.45727 |

The combined 10Y-2Y model improves the full holdout and 2019-2022, but it reverses in 2023+ on both Brier and AUC. Month-end Brier improves slightly, while month-end AUC declines. This is not stable enough for promotion.

### 5% / 20-session target — PRICE_ONLY vs PRICE_PLUS_10Y2Y

| Sample | Price-only Brier | Price + 10Y2Y Brier | Price-only AUC | Price + 10Y2Y AUC |
|---|---:|---:|---:|---:|
| Full holdout | 0.13186 | **0.13011** | **0.66039** | 0.65160 |
| Month-end | 0.15511 | **0.15077** | 0.62926 | 0.62539 |
| 2019–2022 | 0.16361 | **0.15684** | 0.64473 | **0.66884** |
| 2023+ | **0.09756** | 0.10124 | **0.62571** | 0.58563 |

Brier improves overall, but AUC is lower overall and both month-end and 2023+ ranking deteriorate. This is also mixed.

### Primary 10Y-3M result

Adding the 10Y-3M bundle worsens both Brier and AUC for both targets over the full holdout. It is not promoted.

## Interpretation

1. **Actual inversion/re-steepening features are now testable.** The extended training window includes multiple historical inversion episodes, and the corresponding binary features have nonzero coefficients.
2. **The 10Y-3M curve remains unhelpful in this model.** Its combined price model is materially worse than price-only.
3. **The 10Y-2Y curve has some full-sample incremental value, but it is regime-dependent.** The deeper-drawdown model looks strong in 2019-2022, then materially worse in 2023+. That reversal is a warning against promoting it.
4. **No portfolio test is justified.** The evidence does not show a stable signal that can be translated into a robust allocation benefit.

## Limitations

- Yahoo adjusted-close history is retrospectively adjusted and may be revised. The exact run input is hashed, but this is not a point-in-time raw-price archive.
- FRED current-history downloads are not a full ALFRED vintage reconstruction. Daily Treasury yields are generally not revised, but occasional recording errors can be corrected.
- 10Y-3M and 10Y-2Y are related curve definitions, not independent indicators.
- Daily forward labels overlap; metrics are screening diagnostics, not formal independent-trial inference.
- This is a predictive screen, not a portfolio simulation. No realized portfolio return, drawdown, whipsaw, or 5-bps cost impact was calculated.

## Final disposition

**Close the Treasury yield-curve inversion/re-steepening hypothesis as NOT PROMOTED in the tested form.** The longer training sample corrected the missing-episode problem, but the primary 10Y-3M model failed and the 10Y-2Y result was not stable across time. Do not tune thresholds, run a portfolio overlay, or change Candidates A/B on this evidence. Preserve both curve reports and all negative findings.
