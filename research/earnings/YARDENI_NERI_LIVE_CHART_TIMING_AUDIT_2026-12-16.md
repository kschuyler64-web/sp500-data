# Yardeni NERI Live Chart and Timing Audit — 2026-12-16

## Executive update
A current Yardeni chart has now been located that materially improves feasibility of the aggregate earnings-revision screen. It plots S&P 500 Net Earnings Revisions Index (NERI) monthly from 1985 through December 2026, rather than only the shorter 1995–2023 static chart previously inspected. The chart is public and sourced to LSEG Datastream/I/B/E/S, but is an image rather than a numeric data download. Yardeni's Excel-data page redirects to member login.

## Source and data characteristics
- Live chart page: https://yardeni.com/charts/us-stock-market/stock-market-forward-metrics/sp-500-nrri-neri/
- Public chart image endpoint: https://product.datastream.com/dscharting/gateway.aspx?action=REFRESH&chartname=2-S%26P+500+NET+EARNINGS+REVISIONS+INDEX&guid=7bbee147-64a2-43d0-8050-e7558b173ab2
- History visible: 1985–2026, monthly.
- Current chart legend: Dec 2026 -5.1. Treat as incomplete/partial December observation.
- Data source credit: LSEG Datastream and I/B/E/S; Yardeni Research.
- Definition: three-month moving average of the number of estimates up less number down, as a percentage of total estimates.
- Yardeni Excel archive redirects to member login. No public numeric export found.

## Latest completed reading
Yardeni's Dec 2026 Morning Briefing reports November NERI at +7.9%, positive for a 16th consecutive month, down 0.8 percentage point month-over-month from a 58-month high of +10.0% in September. This is the latest completed monthly observation found. Do not mix it with the live chart's partial December -5.1 reading.
Source: https://archive.yardeni.com/morning-briefing-2026/.

## What the chart can support
- Historical screening of whether broad analyst revision deterioration is associated with, precedes, or follows major S&P 500 drawdowns.
- Approximate monthly values can potentially be digitized from the public chart for a preliminary falsification screen.
- The visual chart shows deep negative NERI episodes around the 2001–02, 2008–09, 2020 and 2022 weakness periods. The chart alone cannot establish whether those moves occurred sufficiently ahead of market weakness to be actionable.

## What it cannot support by itself
- Exact raw point-in-time NERI values or precise trigger dates unless numeric series is obtained.
- Constituent/sector contribution, breadth distribution, analyst count, revisions by fiscal period, or point-in-time S&P 500 membership.
- Validated trading overlay or exact thresholds based on approximate pixel-derived values.

## Federal Reserve paper: timing clarification
FEDS 2024-049 (Sharpe and Gil de Rubio Cruz, 2024) is relevant but must not be overstated. Its Table 1 relates revisions in current-quarter and quarter-ahead S&P 500 bottom-up earnings forecasts to S&P 500 excess returns over overlapping roughly 3- and 6-month measurement periods. Its 118 quarterly observations run March 1994–September 2023. Results show positive, statistically significant associations, but this does not establish that NERI provided a warning before the return measurement period began.

A separate part of the paper finds that the discrepancy between a macro-model-based earnings forecast and analysts' bottom-up forecast has predictive power for 3-month-ahead returns. That is a distinct macro-versus-analyst forecast-error concept, not the same as simply using negative NERI as a drawdown alarm. The paper's accessible-materials link is public, but direct retrieval of the ZIP failed in this environment; no raw data access is claimed.

Sources:
- https://www.federalreserve.gov/econres/feds/predicting-analysts-sp-500-earnings-forecast-errors-and-stock-market-returns-using-macroeconomic-data-and-nowcasts.htm
- https://www.federalreserve.gov/econres/feds/files/2024049pap.pdf

## Preliminary research disposition
The NERI theory remains worth a preliminary test, but the test must be explicitly about lead time and incremental warning value, not correlation with recessions or same-period returns.

1. Use only completed month-end NERI observations; mark current partial month unavailable.
2. Digitize monthly chart points with original image, axis calibration, extraction method and uncertainty flag. Label all values `chart_estimate`, not `vendor_raw`.
3. Compare three predeclared signal forms: (a) NERI below zero; (b) 3-month deterioration/change; (c) consecutive negative completed months. No parameter search initially.
4. For each 5%/20-session and 8%/60-session SPY drawdown event, record whether the signal occurred 1, 2, 3, 6 or 12 months beforehand, during the drawdown, or after it. Count false alarms and persistence during non-drawdown periods.
5. Compare price-only versus price+NERI on identical dates. Use chronological splits and no random shuffling.
6. Treat positive results as hypothesis-generating until validated against numeric Zacks/I/B/E/S data.

No model candidate changed; no overlay adopted; no purchase or paid trial initiated. Zacks direct no-cost inquiry remains approved but has not been sent because a connected email action is not yet available.
