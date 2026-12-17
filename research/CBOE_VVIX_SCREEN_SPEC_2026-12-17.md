# CBOE VVIX Index Incremental Screen Specification — 2026-12-17

## Purpose

Test whether CBOE VVIX (volatility of VIX) adds incremental warning information to the fixed SPY price-only downside predictor. VVIX is a distinct volatility-of-volatility measure derived from VIX options; it is not the same as VIX level or VIX term structure. This is an independent challenger and does not alter Leading Candidate A or B.

## Data source

Official CBOE daily history:
https://cdn.cboe.com/api/global/us_indices/daily_prices/VVIX_History.csv

The current file contains 5,169 observations from 2006-03-06 through 2026-12-16. The model sample begins in 2007 to match the audited SPY panel.

## Data quality and missing-date handling

The post-2007 source has two isolated one-session omissions: 2010-11-11 and 2013-05-13. No other post-2007 XNYS dates are missing.

The raw source must remain unchanged. In the daily as-of panel only, carry forward the last actually published VVIX close for exactly each missing session, set a stale-observation flag, and do not interpolate or synthesize a new value. Any additional missing date or consecutive gap stops the screen.

## Availability

Treat each daily VVIX close as available only at the **next XNYS session open after its trade date**.

## Frozen challenger features

1. Five-session trailing mean of the latest available VVIX close.
2. Five-session absolute change in the latest available VVIX close (current as-of value minus value five XNYS sessions earlier).

No alternative windows, thresholds, z-scores, percentiles, VVIX/VIX ratios, or additional options subseries.

## Matched predictive design

- Reuse the exact audited SPY adjusted-close panel from the prior downside-volume screen.
- Fixed price features: 20-session momentum, 20-session annualized volatility, distance from 252-session high, and distance from 50-session average.
- Training ends 2018-09-28; holdout starts 2019-01-02 and ends 2026-09-18.
- Training begins at the first date when price and VVIX features are available; expected sample begins 2008-01-02.
- Price-only comparator and price-plus-VVIX challenger must use exactly the same rows.
- StandardScaler fit on training only; L2 logistic regression C=1.0; fixed top-decile alert budget.
- Targets: next-20-session minimum SPY adjusted close <= -5%; next-60-session minimum <= -8%.
- Report Brier, AUC, top-decile precision/recall/FPR, calibration deciles, month-end, 2019-2022 and 2023+ stability.
- No holdout tuning. No portfolio test unless the predictive screen shows robust incremental improvement; any later portfolio test must compare with unchanged Leading Candidate A.

## Stop conditions

Stop if any additional post-2007 source date is missing, if the two known missing sessions are not isolated one-session gaps, if the source schema changes, or if the daily as-of panel would require interpolation or more than one-session carry-forward.
