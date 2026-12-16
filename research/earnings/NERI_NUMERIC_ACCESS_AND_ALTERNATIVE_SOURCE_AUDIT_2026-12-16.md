# NERI Numeric-Data Access and Alternative Revision-Source Audit — 2026-12-16

## Purpose and scope

Continue the exploratory test of whether aggregate S&P 500 earnings-revision breadth (Yardeni NERI) can provide actionable advance warning beyond price features. Frozen Candidates A and B are unchanged. No portfolio backtest, overlay, threshold selection, purchase, subscription, trial, or vendor contact was initiated in this audit.

## 1. Live Yardeni NERI chart: confirmed image endpoint, not a numeric feed

Current chart page:
https://yardeni.com/charts/us-stock-market/stock-market-forward-metrics/sp-500-nrri-neri

Chart image endpoint:
https://product.datastream.com/dscharting/gateway.aspx?action=REFRESH&chartname=2-S%26P+500+NET+EARNINGS+REVISIONS+INDEX&guid=7bbee147-64a2-43d0-8050-e7558b173ab2

The page exposes a clickable chart image. Opening the endpoint confirms a monthly chart spanning 1985 through 2026, with vertical scale approximately -30 to +20 and source credit LSEG Datastream / I/B/E/S. The footnote defines the plotted NERI as the three-month moving average of the number of forward earnings estimates revised up less those revised down, expressed as a percentage of total estimates.

The image endpoint responds visually in the browser, but direct download into the working container failed. The page and image do not expose a public CSV/XLS numeric payload in the reviewed interface. Yardeni's downloadable Excel area remains member-gated. Therefore, no reproducible pixel-to-value extraction or numeric historical series has yet been produced. Do not imply that the chart was digitized.

Latest completed month remains November 2026 at +7.9% per Yardeni's December 2026 Morning Briefing. The live chart legend's December 2026 value (-5.1) is a partial-month reading and must not be used as a completed month-end observation.

## 2. Additional public source: StreetStats Earnings Tracker

Page:
https://streetstats.finance/earnings/tracker

The page currently publishes:
- A 30-day table of the largest positive and negative company-level impacts on S&P 500 next-twelve-month EPS estimates.
- Weekly post-earnings estimate revision impacts, with index-level contributions calculated using company shares in the index.
- Weekly earnings reporting coverage and sector contributions.

The methodology explicitly distinguishes post-earnings revisions from the broader 30-day estimate-impact table. This is not Yardeni NERI: it measures index-weighted EPS impact in dollars, not the percentage breadth of forward estimates raised minus lowered. The publicly rendered page is a current snapshot; no historical daily/monthly archive or downloadable time series was exposed in the reviewed page. It is therefore a useful prospective cross-check/monitor, not a substitute for the 1985+ NERI history or the preregistered constituent-level point-in-time revision test.

As of the page inspected on Dec 16, 2026, the 30-day NTM EPS impact table showed large positive contributions led by NVDA, AVGO and MSFT, and negative contributions led by GOOG, MPC and AMZN. These are current snapshot examples, not a historical signal or a validated market warning.

## 3. Other public historical references reconfirmed

- Yardeni's series-history appendix lists NERI monthly from January 1985 and weekly from January 19, 2006, sourced to I/B/E/S. https://www.yardenibook.com/pub/fevp-appendix2.pdf
- Yardeni's Dec 28, 2023 archived NERI PDF provides an older chart and describes the same three-month revision-breadth definition. Its chart is visual, not a numeric downloadable series. https://archive.yardeni.com/pub/smi-spxneri.pdf
- Yardeni's description says NERI tends to turn negative during recessions and positive during recoveries, but is mixed during expansions; it also notes the three-month average is preferred because revisions are volatile around earnings seasons. This is a source characterization, not proof of advance warning. https://www.linkedin.com/pulse/yardeni-sp-500-earnings-valuation-pandemic-part-i-edward-yardeni
- Federal Reserve FEDS 2024-049 remains a distinct evidence source. Its Table 1 return regressions use overlapping revision and return measurement periods; they do not establish clean pre-drawdown warning lead time. https://www.federalreserve.gov/econres/feds/predicting-analysts-sp-500-earnings-forecast-errors-and-stock-market-returns-using-macroeconomic-data-and-nowcasts.htm

## 4. Decision and next steps

1. Do not run a numerical NERI event study from visual impressions or invent values from the chart.
2. Continue seeking a legitimate numeric export or public supplementary data. Do not scrape gated member files or bypass access controls.
3. Keep the approved no-cost Zacks information/sample inquiry ready. It remains unsent because no connected email action is available. No purchase or trial is authorized.
4. If no numeric public series is found, either obtain an authorized sample from Zacks/LSEG/Yardeni or explicitly ask the user whether to proceed with a documented approximate chart-digitization project. That project would need the actual image bytes, axis/date calibration, repeatable pixel extraction, uncertainty flags, and independent spot checks before even a preliminary timing screen.
5. StreetStats may be monitored prospectively, but only with date-stamped snapshots and its own separately defined feature. Do not splice it into NERI history.
6. Keep Candidate A and Candidate B frozen. No new signal, allocation, or execution rule is adopted.

## Conclusion

A historical aggregate NERI test is feasible in principle because a long public chart exists, but it is not yet feasible as a defensible numeric test using the accessible data obtained in this session. StreetStats adds a promising current/forward monitoring source, but its displayed data are not a historical breadth archive. The key bottleneck is still a legitimate numeric history, not a lack of plausible earnings-revision theory.
