# Yardeni NERI Chart Retrieval and Preliminary Timing Audit — 2026-12-16

## Purpose

Test whether the published Yardeni S&P 500 Net Earnings Revisions Index (NERI) chart can be retrieved in a form suitable for a reproducible preliminary screen. This is separate research; frozen Candidates A and B are not changed.

## Retrieval outcome

- The current interactive chart page is accessible: https://yardeni.com/charts/us-stock-market/stock-market-forward-metrics/sp-500-nrri-neri/
- Its image endpoint was tested directly:
  `https://product.datastream.com/dscharting/gateway.aspx?action=REFRESH&chartname=2-S%26P+500+NET+EARNINGS+REVISIONS+INDEX&guid=7bbee147-64a2-43d0-8050-e7558b173ab2`
  Direct container download failed and the browser open returned an access error. Do not claim the current image bytes were downloaded.
- A separate, publicly accessible Yardeni PDF was successfully opened and rendered in the web research environment:
  https://www.yardenibook.com/pub/ptmcctchap13earnings.pdf
  March 7, 2024, Chapter 13 Charts: Predicting Corporate Earnings, PDF page 3 / Figure 6 (zero-indexed PDF page 4 in the rendering tool).
- Figure 6 plots monthly S&P 500 NERI from 1985 through the latest chart endpoint in that March 2024 publication. The chart is visually readable and the PDF can be opened/rendered, but no image file was saved into the research container and no pixel-level digitization was performed.
- Yardeni's chart footnote defines NERI as the three-month moving average of the number of forward earnings estimates revised up less those revised down, expressed as a percentage of total forward earnings estimates. Source is I/B/E/S data by Refinitiv/LSEG.
- Yardeni's series history table states monthly NERI begins January 1985 and weekly NERI begins January 19, 2006. See https://www.yardenibook.com/pub/fevp-appendix2.pdf#page=1 and https://archive.yardeni.com/premiumdata/ts85.pdf#page=45.

## Preliminary visual timing assessment (not a quantified test)

The Figure 6 bars show deep negative episodes around major market/economic weakness, including the early-1990s recession, 2001–02, 2008–09, 2020 and 2022. On visual inspection, these negative episodes do not appear to provide a consistent, clearly early warning well ahead of market weakness. In several major episodes the pronounced negative reading develops during or after the equity decline has already begun.

This is a qualitative chart-reading observation only. It does not establish exact lead/lag, predictive performance, or a trading threshold. The chart is not sufficient to support portfolio-level backtesting or model adoption.

## Implications for the research question

1. NERI remains worth screening as a possible *confirmation* or *risk-state* feature, not presumed to be an early exit signal.
2. The relevant question is not whether NERI becomes negative during recessions, but whether completed-month NERI deterioration arrives early enough to improve the frozen model's decisions without adding false exits or delaying reentry.
3. Do not tune thresholds from the visual chart. If a digitization is undertaken, record the source image, axis calibration, monthly date mapping, pixel-to-value transform, estimated-value uncertainty and independent spot checks. Mark all extracted observations `chart_estimate`, never `vendor_raw`.
4. First-stage research should remain an event-timing audit: identify fixed drawdown start dates, classify NERI as leading / concurrent / lagging, record approximate lead time and false alarms, and only then decide whether a numeric screen is worthwhile.
5. For any eventual numeric model comparison, use the same observation dates and fixed price-only comparator; chronological holdout; no random shuffling; no baseline or candidate changes.
6. Yardeni's chart values and the Federal Reserve FEDS 2024-049 study must not be conflated. The Fed paper's earnings revision and return windows overlap materially, so it is not clean evidence that NERI warns before the return period begins.

## Separate Factor Watch access check

Factor Watch's public revisions page currently exposes a short daily history and selected summary statistics. Its methodology says raw snapshots are committed to git, but the public methodology/revisions pages reviewed do not identify a public repository URL or direct CSV/JSON download in their rendered links. Do not infer that the raw archive is publicly downloadable or licensed for reuse. Its documented S&P 500 PIT series begins 2026-06-10 and is too short for multi-cycle validation.

## Decision / status

- Live Yardeni image direct binary retrieval: failed.
- Historical Yardeni PDF retrieval/rendering: succeeded.
- NERI visual chart reviewed: yes.
- Numeric digitization: not performed.
- Quantified lead/lag test: not performed.
- Portfolio overlay or allocation change: none.
- Candidates A and B: frozen and unchanged.
- No vendor inquiry, purchase, trial, subscription or paid access initiated.

## Sources

- Yardeni current NERI chart: https://yardeni.com/charts/us-stock-market/stock-market-forward-metrics/sp-500-nrri-neri/
- Yardeni PDF Figure 6, March 7, 2024: https://www.yardenibook.com/pub/ptmcctchap13earnings.pdf
- Yardeni series-history table: https://www.yardenibook.com/pub/fevp-appendix2.pdf#page=1
- Yardeni NERI data coverage table: https://archive.yardeni.com/premiumdata/ts85.pdf#page=45
- Factor Watch methodology: https://factorwatch.ai/methodology.html
- Factor Watch live revisions page: https://factorwatch.ai/revisions.html
- Federal Reserve FEDS 2024-049: https://www.federalreserve.gov/econres/feds/predicting-analysts-sp-500-earnings-forecast-errors-and-stock-market-returns-using-macroeconomic-data-and-nowcasts.htm
