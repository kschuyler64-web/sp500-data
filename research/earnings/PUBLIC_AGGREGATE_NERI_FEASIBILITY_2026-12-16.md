# Public Aggregate Earnings Revision Data: Feasibility Assessment — 2026-12-16

## Executive conclusion
**Yes: enough public historical information exists to test the earnings-revision warning theory in principle.** The lack of free constituent-level point-in-time estimate histories prevents the strongest version of the study, but it does not prevent a meaningful aggregate S&P 500 test. Yardeni Research publishes the S&P 500 Net Earnings Revisions Index (NERI), sourced to I/B/E/S by Refinitiv, with monthly history from January 1985 and weekly history from January 19, 2006. Its published definition is the three-month moving average of forward earnings estimates raised minus estimates lowered, divided by total forward earnings estimates.

The distinction is that the historical observations are available in public charts/reports, while the bulk Excel downloads appear to be member-gated. Digitizing the chart can support a preliminary falsification screen, but not a precise final portfolio backtest.

## Data sources

### 1. Yardeni S&P 500 NERI — primary public aggregate revision source
- Current chart page: https://yardeni.com/charts/us-stock-market/stock-market-forward-metrics/sp-500-nrri-neri/
- Historical chart/report: https://archive.yardeni.com/premiumdata/ts85.pdf
- Current/recent chart PDF: https://archive.yardeni.com/pub/mscinetearnrev.pdf
- NERI is explicitly defined as the three-month moving average of forward earnings estimates revised up minus those revised down, expressed as a percentage of total forward earnings estimates.
- Series history: monthly from Jan 1985; weekly from Jan 19, 2006. Source is I/B/E/S.
- Yardeni says NERI was negative during recessions and positive during recoveries, but mixed during expansions; raw readings are volatile, so the three-month average is preferred.
- Public charts are available. Yardeni's Excel download link redirects to member login, so unrestricted raw numeric data availability is not established.
- Potential workaround: digitize chart points with explicit date/value uncertainty and preserve the original chart, calibration, pixel mapping, and quality flags. This is suitable for preliminary screening/falsification only.

### 2. Federal Reserve FEDS 2024-049 — independent aggregate earnings-news evidence
- Paper: https://whenthefedspeaks.com/doc/feds_2024-049
- Authors extract S&P 500 aggregate current-quarter and quarter-ahead bottom-up earnings forecasts from LSEG I/B/E/S Weekly Aggregates Reports, published weekly since 1994. Their empirical dataset samples the first week of the third month of each quarter.
- In 1994–2023 regressions, revisions to aggregate near-term earnings forecasts show a strong positive relationship with subsequent 3- and 6-month S&P 500 returns. The paper reports 118 observations and return-regression R-squared values ranging roughly 0.21–0.50 depending on specification.
- This supports information content in aggregate earnings news, but does not prove downward revisions are a leading risk warning; revisions can be contemporaneous or may reflect market/economic news already underway. The reviewed paper page does not provide a downloadable full raw weekly series.

### 3. FactSet Earnings Insight chart reconstruction — secondary 2016+ cross-check
- Study: https://sensadvisor.com/market-notes/sp500-eps-forecasts/
- Researcher manually/programmatically read the S&P 500 calendar-year bottom-up EPS chart from 131 month-end FactSet reports, Jan 2016–Nov 2026, including Wayback Machine copies for early 2016.
- Provides aggregate estimate levels/growth expectations, not revision breadth. Useful as a secondary cross-check for deterioration in forward earnings expectations from 2016 onward; not a replacement for NERI.

## Recommended exploratory test
Keep all frozen Candidate A/B rules untouched. Treat earnings revisions as a separately named challenger feature and evaluate incremental predictive information before any portfolio overlay.

1. Primary feature: published monthly S&P 500 NERI, Jan 1985 onward. Secondary frequency: weekly NERI from Jan 19, 2006 if chart extraction can be reliably calibrated.
2. Do not optimize thresholds initially. Test the published zero line (NERI below zero), three-month deterioration/change, and persistence below zero as distinct, predeclared variants.
3. Compare three models on identical dates: fixed price-only comparator; NERI-only; price plus NERI. Use forward 1-, 3-, and 6-month SPX/SPY returns and fixed forward drawdown labels (e.g., 5% over 20 sessions; 8% over 60 sessions, aligned to existing project definitions where appropriate).
4. Examine temporal ordering: how often does NERI turn negative before a drawdown, during it, or after it? Measure lead time and false alarms, not merely correlation.
5. Chronological validation and regime splits; do not randomly shuffle. Report uncertainty from chart digitization and missing/ambiguous observations. Do not use digitized approximate values to set exact live triggers.
6. Only if incremental warning value survives out-of-sample tests should a separate overlay challenger be applied to frozen Candidates A/B. No baseline changes without user approval.

## What this can and cannot establish
- Can test whether aggregate earnings-revision deterioration contains historical warning information across multiple market regimes.
- Can screen whether the feature is mostly coincident/lagging and therefore not worth pursuing further.
- Cannot establish which sectors or individual constituents drove the aggregate move, whether breadth is concentrated in mega-caps, or how historical constituent membership affects the signal.
- Cannot claim audited, exact point-in-time constituent-level revision performance from chart-digitized NERI.

## Zacks follow-up
User approved a no-cost direct inquiry to Zacks. Zacks FAQ identifies Adam Cohen (adamc@zacks.com) for Zacks Research System backtesting and says historical annual EPS consensus reaches 1979 and quarterly EPS consensus 1982. Ask for a free sample/schema and access/retention terms for Street EPS daily consensus and revision files, including whether aggregate daily up/down counts are available without individual broker entitlements. The inquiry has not yet been sent because no email connector is connected. No purchase or trial authorized.

## Disposition
Proceed with an aggregate NERI exploratory test using best-available public chart history, clearly labeled approximate if digitization is required. In parallel, send the Zacks no-cost inquiry once an email connection is available. Candidate A/B remain frozen.
