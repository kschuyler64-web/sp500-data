# CPATAX ALFRED Point-in-Time Incremental Screen — 2026-12-15

## Executive disposition

**No CPATAX overlay is promoted.** The supplied ALFRED historical-vintage workbook enabled the point-in-time test. Adding aggregate corporate-profit growth and its two-quarter acceleration to the fixed SPY price-feature model did not improve overall out-of-sample warning quality. The result is negative for the 20-session warning target and mixed-to-negative for the 60-session target. This is a predictive screen only; it does not alter Leading Candidate A or any other candidate.

## Source workbook and validation

- User-supplied workbook: `CPATAX_2.xlsx`
- Workbook SHA-256: `06c6f878f8602d296aa726e1987c93313973be6011845cfae181140ee3640a78`
- Series: CPATAX, Corporate Profits After Tax with Inventory Valuation Adjustment (IVA) and Capital Consumption Adjustment (CCAdj).
- Source: U.S. Bureau of Economic Analysis via FRED/ALFRED.
- Unit: quarterly seasonally adjusted annual rate, billions of dollars.
- Workbook metadata says “Observations by Vintage Date, All Observations.”
- 379 vintage columns; all 379 column dates exactly match the README vintage-date list.
- Vintage span: 1980-12-23 through 2026-11-25.
- 323 unique quarterly observation dates, 1946-01-01 through 2026-07-01.
- Across all 379 vintages, no populated observation date is later than its source vintage date.
- One source vintage, 2009-07-31, contains only 57 observations beginning in 1995, while surrounding vintages contain substantially longer history. The five-quarter history needed for the tested features is present in that vintage, so the July 2009 feature row was retained but flagged as a source-column truncation.
- Derived panel contains 239 completed XNYS month-end rows from 2007-01-31 through 2026-11-30, drawing from 155 distinct source vintages. Where no new release was available by a month-end, the latest prior vintage was carried forward. December 2026 is excluded because the month had not completed as of the data cutoff.

The reproducible derived panel is stored at:
`research/earnings/CPATAX_MONTH_END_VINTAGE_FEATURES_2007-2026.csv`

## Tested features and methodology

CPATAX features:
1. Latest available quarterly CPATAX value divided by its value four quarters earlier, minus one.
2. Current year-over-year growth minus year-over-year growth two quarters earlier.

SPY price features:
- 20-session momentum.
- 20-session realized volatility.
- Distance below the trailing 252-session high.
- Gap versus the 50-session simple moving average.

Models:
- PRICE_ONLY
- PROFITS_ONLY
- PRICE_PLUS_PROFITS

Fixed model: standardized logistic regression, L2 regularization, C=1.0. The holdout alert budget is the top decile of predicted risk. Targets are the minimum forward SPY drawdown over the next 20 sessions of at least 5%, and over the next 60 sessions of at least 8%.

Training cutoff: 2018-09-30. To prevent outcome-label leakage, training observations whose 60-session target horizon extends beyond the cutoff are purged. Actual training sample: 2,646 sessions, 2008-01-02 through 2018-07-05. Holdout: 1,939 sessions, 2019-01-02 through 2026-09-18. The price input is the pinned Yahoo adjusted-close Parquet source, SHA-256 `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`.

## Full holdout results

| Target | Model | Events | Brier | AUC | Top-decile event rate | Top-decile recall |
|---|---|---:|---:|---:|---:|---:|
| 5% / 20 sessions | PRICE_ONLY | 302 | 0.132798 | 0.657351 | 27.84% | 17.88% |
| 5% / 20 sessions | PROFITS_ONLY | 302 | 0.133908 | 0.370103 | 0.83% | 0.66% |
| 5% / 20 sessions | PRICE_PLUS_PROFITS | 302 | 0.136270 | 0.609415 | 17.53% | 11.26% |
| 8% / 60 sessions | PRICE_ONLY | 337 | 0.148827 | 0.618239 | 24.74% | 14.24% |
| 8% / 60 sessions | PROFITS_ONLY | 337 | 0.145217 | 0.472061 | 0.96% | 0.59% |
| 8% / 60 sessions | PRICE_PLUS_PROFITS | 337 | 0.149131 | 0.626952 | 15.46% | 8.90% |

All three models had negative Brier skill versus the constant-event-rate benchmark on both targets. For the 20-session target, adding profits materially worsened both AUC and Brier. For the 60-session target, the combined model improved AUC by only 0.0087 versus price-only, while Brier worsened and top-decile event rate and recall fell. The profits-only model had poor ranking performance for both targets.

## Robustness checks

### Holdout subperiods

| Period | Target | Model | n | AUC | Brier |
|---|---|---|---:|---:|---:|
| 2019–2022 | 5% / 20 sessions | PRICE_ONLY | 1,008 | 0.6389 | 0.1647 |
| 2019–2022 | 5% / 20 sessions | PRICE_PLUS_PROFITS | 1,008 | 0.5793 | 0.1709 |
| 2023–2026 | 5% / 20 sessions | PRICE_ONLY | 931 | 0.6264 | 0.0983 |
| 2023–2026 | 5% / 20 sessions | PRICE_PLUS_PROFITS | 931 | 0.5892 | 0.0987 |
| 2019–2022 | 8% / 60 sessions | PRICE_ONLY | 1,008 | 0.5990 | 0.1791 |
| 2019–2022 | 8% / 60 sessions | PRICE_PLUS_PROFITS | 1,008 | 0.5941 | 0.1806 |
| 2023–2026 | 8% / 60 sessions | PRICE_ONLY | 931 | 0.6060 | 0.1161 |
| 2023–2026 | 8% / 60 sessions | PRICE_PLUS_PROFITS | 931 | 0.6303 | 0.1151 |

The only favorable pocket is the 2023–2026 60-session target; the improvement is not consistent across subperiods or horizons.

### Month-end-only holdout sample

To reduce the influence of overlapping daily labels, the final observation in each holdout month was evaluated separately (93 monthly observations):

| Target | Model | AUC | Brier |
|---|---|---:|---:|
| 5% / 20 sessions | PRICE_ONLY | 0.6285 | 0.1561 |
| 5% / 20 sessions | PRICE_PLUS_PROFITS | 0.6169 | 0.1587 |
| 8% / 60 sessions | PRICE_ONLY | 0.6819 | 0.1506 |
| 8% / 60 sessions | PRICE_PLUS_PROFITS | 0.6718 | 0.1515 |

The monthly-only check also fails to show incremental improvement from CPATAX. Its sample is small and descriptive.

## Interpretation and limitations

- CPATAX is an aggregate national-accounts measure, not S&P 500 analyst EPS revisions, constituent-level earnings revisions, or revision breadth.
- Quarterly data is carried forward between releases, so daily records contain repeated macro features and highly overlapping target windows. Effective sample size is materially smaller than the daily row count.
- The month-end feature panel is built from the user-supplied ALFRED vintage matrix, and only the latest vintage available by each completed XNYS month-end is used.
- The 2009-07-31 vintage has a truncated historical column as described above.
- The screen is not a portfolio simulation and says nothing directly about realized returns, drawdowns, or the efficacy of Candidate A.
- The source workbook's README points users to FRED terms of use; preserve attribution and review terms before any external redistribution.

## Decision and next steps

1. Close this exact CPATAX feature bundle as **not promoted**. Do not retune it against this same holdout.
2. Preserve the month-end feature panel and workbook hash for reproducibility.
3. Keep point-in-time analyst revisions (e.g., licensed Estimize history) as a separate research lead. That is a more direct test of the analyst-revision breadth hypothesis, but access/licensing must be resolved.
4. Leading Candidate A remains frozen and unchanged.

## Run and artifact

- Initial successful GitHub Actions run #10: `49647261036`; results were reproduced unchanged in clean rerun #11.
- Final clean run #11: `49647654353`; all steps passed and the pandas chained-assignment warnings were eliminated.
- Final artifact ID: `16929802294`
- Final artifact SHA-256: `3d9a5abd13ea409c61af9187284ee4b7a6081bd840bf9efadef7a1bdc83a842d`
- Final month-end vintage-feature input SHA-256: `53dbf1c84cc043c1ea69fdf32617a4c5b0633f3a028bf9426865de1aab20c899`
- Run URL: https://github.com/kschuyler64-web/sp500-data/actions/runs/49647654353
