# NY Fed ACM 10-Year Term Premium Incremental Screen Specification — 2026-12-17

## Purpose

Test whether the NY Fed Adrian-Crump-Moench (ACM) 10-year Treasury term premium adds incremental warning information to the fixed SPY price-only downside predictor. This is distinct from the previously tested Treasury yield-curve slope and credit-spread signals. It does not alter Leading Candidate A or B.

## Data source

Official NY Fed daily workbook:
https://www.newyorkfed.org/medialibrary/media/research/data_indicators/ACMTermPremium.xls

Use only the ACM Daily sheet and the ACMTP10 10-year term-premium series. The current workbook contains 16,341 daily rows from 1961-06-14 through 2026-12-16.

## Data-calendar handling

The ACM daily series follows the Treasury-yield data calendar, not the XNYS calendar. In the 2007+ sample, 38 XNYS sessions have no same-day ACM observation (primarily Treasury-market holidays), while 11 ACM source dates fall outside XNYS sessions.

- Preserve all original ACM source dates and values.
- Map each ACM observation to the next XNYS session open strictly after its source date.
- On an XNYS session with no newly available ACM observation, carry forward the last published estimate and mark it stale.
- Do not interpolate or fabricate a new estimate.
- Stop if the as-of age exceeds five calendar days or any additional unexplained source gap appears.

## Availability and revision caveat

The daily estimate is treated as available at the next XNYS session open after its source date. The workbook is a current historical snapshot, not a point-in-time vintage archive. ACM values are model estimates and may be revised as the underlying model and yield data are updated. Results are exploratory and cannot be treated as a final real-time validation without historical vintages.

The NY Fed states that these estimates are not official estimates of the Federal Reserve Bank of New York, its President, the Federal Reserve System, or the FOMC.

## Frozen challenger features

1. Five-session trailing mean of the latest available ACM 10-year term premium.
2. Twenty-one-session absolute change in the latest available ACM 10-year term premium (current as-of value minus value 21 XNYS sessions earlier).

No alternative maturities, windows, thresholds, percentiles, or term-premium combinations.

## Matched predictive design

- Reuse the exact audited SPY adjusted-close panel from the prior downside-volume screen.
- Fixed SPY price features: 20-session momentum, 20-session annualized volatility, distance from 252-session high, and distance from 50-session average.
- Training ends 2018-09-28; holdout starts 2019-01-02 and ends 2026-09-18.
- Training begins when price and ACM features are available; expected sample begins 2008-01-02.
- Price-only comparator and price-plus-ACM challenger use exactly the same rows.
- StandardScaler fit on training only; L2 logistic regression C=1.0; fixed top-decile alert budget.
- Targets: next-20-session minimum SPY adjusted close <= -5%; next-60-session minimum <= -8%.
- Report Brier, AUC, top-decile precision/recall/FPR, calibration deciles, month-end, 2019-2022 and 2023+ stability.
- No holdout tuning. No portfolio test unless the predictive screen shows robust incremental improvement; any later portfolio test must compare with unchanged Leading Candidate A.

## Stop conditions

Stop if the ACM workbook schema changes, source dates duplicate, as-of age exceeds five calendar days, or any unexplained multi-session gap appears.
