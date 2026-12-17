# CBOE VIX-Implied Minus SPY Realized Variance Incremental Screen Specification — 2026-12-17

## Purpose

Test whether the volatility risk premium proxy—CBOE VIX-implied variance minus trailing SPY realized variance—adds incremental warning information to the fixed SPY price-only downside predictor. This is distinct from testing VIX level or VIX term structure. It does not alter Leading Candidate A or B.

## Data source and alignment

- Official CBOE VIX history: https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv
- CBOE file contains 9,339 rows from 1990-01-02 through 2026-12-16.
- Post-2007, the file contains 5,055 rows; 5,021 match XNYS sessions exactly. There are no missing XNYS sessions.
- The CBOE file also includes 34 dates outside the XNYS calendar (mainly U.S. market holidays). Preserve them in the raw snapshot but exclude them from the SPY-aligned model series.
- The FRED VIXCLS cross-check attempt timed out at the public FRED host; no FRED values are used. CBOE remains the primary source.
- Treat each VIX close as available only at the next XNYS session open.

## Frozen feature definition

At each CBOE/XNYS session t:

1. Compute 21-session annualized SPY realized variance from adjusted-close log returns: sample variance of the last 21 daily returns multiplied by 252.
2. Compute VIX-implied annualized variance: (VIX close / 100)^2.
3. Define the volatility-premium proxy: VRP_t = VIX_implied_variance_t - SPY_realized_variance_21d_t.
4. Compute a five-session trailing mean of VRP.
5. Compute five-session absolute change in VRP: VRP_t - VRP_(t-5).

The two model features are the five-session mean and five-session absolute change. Shift both to the next XNYS session to respect the availability convention.

No alternative realized-volatility windows, lookbacks, thresholds, percentiles, ratios, or interactions.

## Matched predictive design

- Reuse the exact audited SPY adjusted-close panel from the prior downside-volume screen.
- Fixed SPY price features: 20-session momentum, 20-session annualized volatility, distance from 252-session high, and distance from 50-session average.
- Training ends 2018-09-28; holdout starts 2019-01-02 and ends 2026-09-18.
- Training begins when both the fixed price features and VRP features are available; expected sample begins 2008-01-02.
- Price-only comparator and price-plus-VRP challenger use exactly the same rows.
- StandardScaler fit on training only; L2 logistic regression C=1.0; fixed top-decile alert budget.
- Targets: next-20-session minimum SPY adjusted close <= -5%; next-60-session minimum <= -8%.
- Report Brier, AUC, top-decile precision/recall/FPR, calibration deciles, month-end, 2019-2022 and 2023+ stability.
- No holdout tuning. No portfolio test unless the predictive screen shows robust incremental improvement; any later portfolio test must compare with unchanged Leading Candidate A.

## Stop conditions

Stop if the CBOE source schema changes, any XNYS session is missing, duplicate dates appear, or the VIX series cannot be aligned to the same SPY calendar without interpolation.
