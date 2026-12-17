# NY Fed ACM 10-Year Term Premium Incremental Screen Results — 2026-12-17

## Decision

**NOT PROMOTED.** The ACM 10-year term premium showed one potentially interesting result: the 5% / 20-session target's top-decile precision and recall improved. However, overall Brier and AUC deteriorated sharply, and the improvement was not stable across month-end and subperiod diagnostics. The 8% / 60-session target showed only a negligible top-decile lift, with worse Brier and AUC overall. The model-based historical series also lacks point-in-time vintages. No portfolio test is warranted.

Leading Candidates A and B remain frozen and unchanged.

## Frozen design

- Source: NY Fed ACM Daily sheet, ACMTP10 10-year term premium.
- Availability: each source observation becomes available at the next XNYS session open; source observations outside XNYS are retained and mapped to the next session; when no new Treasury-calendar estimate is available on an XNYS session, the last estimate is carried forward and marked stale.
- Multiple source observations mapping to the same XNYS session are resolved using the latest source date.
- Features: five-session trailing mean of latest available ACMTP10; 21-session absolute change in latest available ACMTP10.
- Training: 2008-01-02 through 2018-09-28; 2,706 observations.
- Holdout: 2019-01-02 through 2026-09-18; 1,939 observations.
- Price-only and price-plus-ACM models use identical rows.
- Fixed price features: 20-session momentum, 20-session annualized volatility, distance from 252-session high, and distance from 50-session average.
- StandardScaler fit on training only; L2 logistic regression C=1.0; fixed top-decile alert budget; no holdout tuning.
- Targets: next-20-session minimum SPY adjusted close <= -5%; next-60-session minimum <= -8%.

## Full holdout results

| Target / model | Brier (lower better) | AUC (higher better) | Top-decile precision | Top-decile recall | Top-decile FPR |
|---|---:|---:|---:|---:|---:|
| 5% / price only | 0.13240 | 0.65755 | 28.35% | 18.21% | 8.49% |
| 5% / price + ACM | 0.13607 | 0.56868 | 32.47% | 20.86% | 8.00% |
| 8% / price only | 0.14782 | 0.62055 | 24.23% | 13.95% | 9.18% |
| 8% / price + ACM | 0.14863 | 0.59356 | 24.74% | 14.24% | 9.11% |

For the 5% target, the fixed top-decile alert set improves: precision rises 4.12 percentage points, recall rises 2.65 points, and FPR falls 0.49 points. But Brier worsens by 0.00367 and AUC falls by 0.08887. This means the model concentrates more events in its highest-risk decile while ranking/calibrating the rest of the sample substantially worse.

For the 8% target, top-decile precision rises only 0.51 points, recall 0.30 points, and FPR falls 0.06 points. Brier worsens by 0.00081 and AUC falls by 0.02699. The alert improvement is too small to offset the overall deterioration.

## Stability diagnostics

### 5% / 20-session target

| Sample | Model | N | Events | Brier | AUC |
|---|---|---:|---:|---:|---:|
| Month-end | Price only | 93 | 17 | 0.15548 | 0.63158 |
| Month-end | Price + ACM | 93 | 17 | 0.16265 | 0.54721 |
| 2019-2022 | Price only | 1,008 | 203 | 0.16413 | 0.63817 |
| 2019-2022 | Price + ACM | 1,008 | 203 | 0.17204 | 0.59054 |
| 2023+ | Price only | 931 | 99 | 0.09805 | 0.62994 |
| 2023+ | Price + ACM | 931 | 99 | 0.09714 | 0.58142 |

### 8% / 60-session target

| Sample | Model | N | Events | Brier | AUC |
|---|---|---:|---:|---:|---:|
| Month-end | Price only | 93 | 17 | 0.14941 | 0.68421 |
| Month-end | Price + ACM | 93 | 17 | 0.15188 | 0.67802 |
| 2019-2022 | Price only | 1,008 | 215 | 0.17747 | 0.59989 |
| 2019-2022 | Price + ACM | 1,008 | 215 | 0.18376 | 0.56362 |
| 2023+ | Price only | 931 | 122 | 0.11571 | 0.61347 |
| 2023+ | Price + ACM | 931 | 122 | 0.11060 | 0.74072 |

The 5% target's AUC deteriorates in every diagnostic sample. The 8% target improves in the 2023+ AUC diagnostic but worsens in month-end and 2019-2022; Brier worsens in month-end and 2019-2022. The results are regime-dependent and not robust.

## Interpretation and disposition

The ACM term premium may contain useful information for identifying the very highest-risk observations, especially for the 5% drawdown target. But the severe AUC/Brier degradation and inconsistent stability results mean that the apparent top-decile lift cannot be treated as a reliable improvement. The point-in-time vintage limitation adds further uncertainty.

**Disposition: NOT PROMOTED / close this feature definition.** Do not tune alternative maturities, windows, or thresholds against this holdout. No portfolio backtest.

## Reproducibility

- Data readiness report: research/ACM_TERM_PREMIUM_DATA_READINESS_2026-12-17.md.
- Screen specification: research/ACM_TERM_PREMIUM_SCREEN_SPEC_2026-12-17.md.
- Audit run 50158018132; artifact 17164563426; ZIP SHA-256 ec210d2ac4cab430e850e91ee5a75317cc1354406ee9299f6b40de741e6eb1db.
- Screen run 50158387648; artifact 17163054859; ZIP SHA-256 cfd32441d51a6428186502548e76824134eb883efeb0c1fcc7c8d341ca85182e.
- Screen script/workflow: research/acm_term_premium_incremental_screen.py; .github/workflows/acm-term-premium-incremental-screen.yml.

## Limitations

- ACMTP10 is a model estimate, not a directly observed market price.
- The workbook is a current historical snapshot, not a point-in-time vintage archive.
- Treasury and XNYS calendars differ; the as-of carry-forward is explicit and stale flags are retained.
- Daily observations and forward labels overlap, so adjacent observations are dependent.
- This is a predictive screen, not a portfolio backtest; no allocation conclusion is drawn.
