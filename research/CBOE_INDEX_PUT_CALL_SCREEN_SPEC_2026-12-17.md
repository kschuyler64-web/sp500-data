# CBOE Index Put/Call Ratio Incremental Screen Specification — 2026-12-17

## Purpose

Test whether CBOE index-options put/call activity adds incremental warning information to the fixed SPY price-only downside predictor. This is a predictive screen only. It does not alter Leading Candidate A or B.

## Data source and scope

- Legacy official CBOE file: index options volume and put/call ratios, 2006-11-01 through 2019-10-04.
- Current official CBOE dated daily JSON endpoint: /data/us/options/market_statistics/daily/YYYY-MM-DD_daily_options, with the INDEX PUT/CALL RATIO field. Historical samples indicate it is available from 2019-10-07 onward.
- Join legacy history through 2019-10-04 with daily JSON from 2019-10-07 onward.
- CBOE's legacy file states that index volume through 2012-05-31 is based on cleared OCC volume and from 2012-06-01 onward is preliminary reported volume. Main model sample therefore begins after the methodology change.
- The CBOE data are exchange-specific and are not a complete measure of all U.S. index-option trading. CBOE disclaims a guarantee of accuracy for its convenience data.

## Availability

The ratio is a daily trade-date statistic. Treat each value as available only at the **next XNYS session open after its trade date**, avoiding any assumption that the end-of-day data were available before the same day's close.

## Frozen challenger features

Use only the CBOE **INDEX PUT/CALL RATIO** (not equity, total, VIX, or individual-index subseries).

1. Five-session trailing mean of the daily index put/call ratio.
2. Five-session absolute change: current ratio minus the ratio five trading sessions earlier.

Compute these features only from observations on/after 2012-06-01 so the moving window does not cross the documented 2012 volume-methodology break. The first complete feature date is after five post-break observations.

No alternative moving-average lengths, thresholds, z-scores, percentile bands, other put/call subseries, or feature sweeps.

## Matched predictive design

- Reuse the exact audited SPY adjusted-close panel from the prior downside-volume screen.
- Fixed SPY price features: 20-session momentum, 20-session annualized volatility, distance from 252-session high, and distance from 50-session average.
- Training ends 2018-09-28; holdout starts 2019-01-02 and ends 2026-09-18.
- Training begins at the first date when both the four fixed price features and the two post-2012 CBOE features are available; expected first usable date is around 2012-06-11.
- Price-only comparator and price-plus-CBOE challenger must use exactly the same rows.
- StandardScaler fit on training only; L2 logistic regression C=1.0; fixed top-decile alert budget.
- Targets: next-20-session minimum SPY adjusted close <= -5%; next-60-session minimum <= -8%.
- Report Brier, AUC, top-decile precision/recall/FPR, calibration deciles, month-end, 2019-2022 and 2023+ stability.
- No holdout tuning. No portfolio test unless the predictive screen shows a robust incremental improvement; any subsequent portfolio test must compare against unchanged Leading Candidate A.

## Stop conditions

Stop and classify DATA-BLOCKED / NOT TESTED if the combined source has missing XNYS dates, invalid ratios, duplicate dates, or unresolved legacy-to-current source gaps. Do not fill missing source dates with synthetic values. The daily as-of panel may carry forward only the last valid, already-published observation between sessions.
