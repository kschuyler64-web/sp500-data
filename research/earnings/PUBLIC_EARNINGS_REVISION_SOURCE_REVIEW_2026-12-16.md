# Public earnings-revision data source review — 2026-12-16

**Status:** Preliminary source evaluation only. No purchase, subscription, paid API, or vendor license authorized. No candidate rules changed. No historical performance claim or allocation recommendation is made.

## Executive finding

The Estimize point-in-time specification remains the preferred research design, but the full 2012+ point-in-time history pack is not presently available without an access arrangement. A better no-purchase bridge has been identified: Factor Watch publishes an S&P 500 constituent-level analyst revision monitor built from daily consensus snapshots. Its documented S&P 500 collection begins 2026-06-10, so it can support prospective monitoring and short-window descriptive work, but it is far too short to train and validate the preregistered drawdown-warning model across market regimes. It does not replace Estimize or provide the required 2012+ test.

A secondary free source is Yahoo Finance/yfinance. Its current EPS-trend and EPS-revision fields include estimates 7/30/60/90 days ago and up/down revision counts over 7/30 days. Those are rolling lookbacks, not a retrievable historical point-in-time archive. Daily snapshots collected from now onward could create a prospective archive, but not reconstruct the past.

## 1. Estimize — preferred historical source, still blocked

Official documentation describes daily point-in-time consensus snapshots that are not restated, individual timestamped estimate revisions, stable instrument IDs, and historical coverage since January 2012. Its academic access page says historical files are supplied under a research license; Premium Plus is listed at $249/month and its data dictionary describes one-year API history. The institutional feed carries point-in-time history back to 2012.

- Data dictionary: https://www.estimize.com/data_dictionary
- Academic access: https://www.estimize.com/access/academic
- FAQ: https://www.estimize.com/data_access_faq

No free full-history entitlement is established. Do not scrape gated pages or infer that a trial permits bulk historical export. No purchase or license is authorized. Existing preregistered spec remains at `research/earnings/ESTIMIZE_POINT_IN_TIME_REVISION_SCREEN_SPEC_2026-12-16.md`.

## 2. Factor Watch — strongest public short-history alternative

Public monitor: https://factorwatch.ai/revisions.html
Methodology: https://factorwatch.ai/methodology.html

The published methodology states:
- Analyst FY consensus (EPS and revenue: mean, high, low, analyst count) is snapshotted once per market day.
- S&P 500 constituent coverage begins 2026-06-10; the broader FW 3000 collection begins 2026-07-04.
- Historical revisions cannot be backfilled; the archive exists because the publisher collected the daily snapshots.
- FY1 is the nearest fiscal year still open on the snapshot date; FY2 is the following year.
- Comparisons match the same fiscal year across snapshots so fiscal-year rolls are not counted as revisions.
- 1/5/20/60-session windows use the verified NYSE calendar and exact earlier-session endpoints.
- A constituent counts as raised/lowered when consensus changes by at least 0.1% of the earlier absolute value; names with fewer than three analysts are excluded.
- Net breadth is percent raised minus percent lowered. The publisher also reports median and clipped mean revision magnitude.

A publicly indexed Dec. 15 read reports S&P 500 FY1 2026 estimates at approximately $3.25T, nearly flat over five sessions (-0.01%), with 51 names raised and 45 lowered among 490 covered (net breadth +1.2%). This is a mildly positive but very narrow breadth reading, not a strong broad-based upgrade wave. It is a publisher-reported snapshot, not independently audited source data. The page's accessible rendering has also shown an older Dec. 9 snapshot, so any use must pin the actual as-of date and raw evidence rather than assume a page refresh.

**Research disposition:** retain as a no-cost prospective monitor / possible independent cross-check. Do not use its short history to fit or validate a predictive model. The available period is under seven months, too short for robust train/holdout evaluation and too exposed to one market regime. The public site does not expose a downloadable raw point-in-time panel in the reviewed documentation. The vendor behind the consensus feed is not identified in the methodology reviewed. Its measure also differs from the Estimize preregistered 30-day per-constituent negative revision breadth: it uses 1/5/20/60 trading-session net breadth, a 0.1% change threshold, and a three-analyst floor.

## 3. Yahoo Finance / yfinance — useful for prospective capture, not historical reconstruction

The yfinance API documents:
- EPS trend by 0q, +1q, 0y, +1y with current, 7-, 30-, 60-, and 90-day-ago values.
- EPS revision counts up/down over 7 and 30 days.
- Analyst count and GAAP/normalized methodology fields.

These are current rolling snapshots/lookbacks. A daily collector can preserve them prospectively, but querying today cannot reconstruct what Yahoo showed in 2018 or 2022. The public TickerLake project describes exactly this distinction: daily EPS consensus snapshots become a revision history only after collection begins; missed days cannot be recovered. Its historical rating-change feed is a different variable and must not be mislabeled as EPS estimate revisions.

- yfinance reference: https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.html
- TickerLake design notes: https://github.com/AndrewFSee/TickerLake

**Research disposition:** optional prospective shadow archive only. Any future implementation needs pinned constituent membership, timestamped raw snapshots, coverage counts, analyst-count thresholds, fiscal-period identity, null handling, and immutable daily files. It must not be used to manufacture a backtest before enough history accrues.

## 4. Other sources reviewed

- S&P Capital IQ Estimates Snapshot: strong point-in-time product, with snapshots every two hours since August 2016, but a commercial licensed dataset; not authorized.
- WRDS / LSEG I/B/E/S: academically used long-history source (a recent NBER paper describes monthly IBES data from 1976–2023), but access is through WRDS and is not established as publicly downloadable here.
- Gloom Data and other API catalogs: documentation advertises analyst estimate/revision endpoints and free samples, but full-history access is credit/API-gated; the free sample is not evidence of an authorized, sufficiently broad S&P 500 point-in-time history.
- SEC XBRL / company guidance: useful for realized earnings and timestamped company disclosures, but does not provide sell-side consensus revision breadth. It is not a valid substitute for analyst EPS revisions.

## 5. Current research decision

1. Keep the Estimize preregistered specification unchanged.
2. Do not purchase or subscribe to any service.
3. Do not substitute current Yahoo consensus, today's estimates, current S&P constituents backfilled historically, or non-point-in-time data into the historical screen.
4. Retain Factor Watch as the strongest publicly visible no-cost short-history source; its current breadth is mildly positive, but no predictive claim can be made from it.
5. If a prospective archive is later authorized, capture Factor Watch public snapshots where permitted and/or Yahoo/yfinance raw daily snapshots, with source terms reviewed first. Keep both as separate datasets.
6. The next meaningful historical test still requires authorized Estimize or WRDS/I/B/E/S point-in-time data. Until then the earnings-revision backtest is BLOCKED, not negative.

## Source links

- Estimize data dictionary: https://www.estimize.com/data_dictionary
- Estimize academic access: https://www.estimize.com/access/academic
- Factor Watch revisions: https://factorwatch.ai/revisions.html
- Factor Watch methodology: https://factorwatch.ai/methodology.html
- yfinance Ticker API: https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.html
- TickerLake: https://github.com/AndrewFSee/TickerLake
- S&P Capital IQ Estimates: https://www.spglobal.com/market-intelligence/en/solutions/capital-iq-estimates
- NBER Survey Data on Earnings Expectations: https://www.nber.org/system/files/working_papers/w34420/w34420.pdf
