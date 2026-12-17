# CBOE SKEW Index Incremental Screen Specification — 2026-12-17

## Purpose

Test whether the CBOE SKEW Index adds incremental warning information to the fixed SPY price-only downside predictor. SKEW is an options-derived measure of the market price of S&P 500 tail risk. This is an independent predictive challenger; it does not alter Leading Candidate A or B.

## Data source

Official CBOE daily history:
https://cdn.cboe.com/api/global/us_indices/daily_prices/SKEW_History.csv

The current history file contains daily observations from 1990-01-02 through 2026-12-16. The main model sample starts in 2007 to match the audited SPY panel. One 13-calendar-day gap occurs in 2000, before the model sample.

## Data quality and missing-date handling

The post-2007 source has five one-session omissions: 2011-02-09, 2017-09-14, 2018-12-03, 2019-07-05, and 2024-11-29. No other post-2007 XNYS dates are missing.

The raw source file must remain unchanged. In the daily as-of panel only, carry forward the last actually published SKEW close for exactly each missing session, set a stale-observation flag, and do not interpolate or synthesize a new SKEW reading. Any additional missing date or consecutive gap stops the screen.

## Availability

Treat each daily SKEW close as available at the **next XNYS session open after its trade date**. Build the daily as-of panel on XNYS sessions, shift the last available close forward one session, and retain a stale flag for the five source omissions.

## Frozen challenger features

1. Five-session trailing mean of the latest available SKEW close.
2. Five-session absolute change in latest available SKEW close (current as-of value minus value five XNYS sessions earlier).

No alternative windows, thresholds, z-scores, percentiles, SKEW/VIX ratios, or additional CBOE subseries.

## Matched predictive design

- Reuse the exact audited SPY adjusted-close panel from the prior downside-volume screen.
- Fixed price features: 20-session momentum, 20-session annualized volatility, distance from 252-session high, and distance from 50-session average.
- Training ends 2018-09-28; holdout starts 2019-01-02 and ends 2026-09-18.
- Training begins at the first date when the price and SKEW features are available; expected sample begins 2008-01-02.
- Price-only comparator and price-plus-SKEW challenger must use exactly the same rows.
- StandardScaler fit on training only; L2 logistic regression C=1.0; fixed top-decile alert budget.
- Targets: next-20-session minimum SPY adjusted close <= -5%; next-60-session minimum <= -8%.
- Report Brier, AUC, top-decile precision/recall/FPR, calibration deciles, month-end, 2019-2022 and 2023+ stability.
- No holdout tuning. No portfolio test unless the predictive screen shows robust incremental improvement; any later portfolio test must compare with unchanged Leading Candidate A.

## Stop conditions

Stop if any additional post-2007 source date is missing, if the five known missing sessions are not isolated one-session gaps, if the source schema changes, or if the daily as-of panel would require interpolation or more than one-session carry-forward.
