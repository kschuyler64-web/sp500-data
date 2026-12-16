# Second-Pass Public Analyst Estimate Source Audit — 2026-12-16

## Purpose
Continue the search for a legitimate no-cost historical point-in-time analyst EPS revision dataset suitable for the preregistered constituent-level revision breadth test. No purchases, trials, scraping of gated data, or new data collection are authorized.

## Executive result
No source identified in this pass clears the requirements for a broad-universe, historical, timestamped, point-in-time revision backtest. The best-known paths remain: Estimize history pack (preferred if authorized access becomes available), I/B/E/S through institutional academic access, and commercial S&P Capital IQ Estimates Snapshot. Factor Watch and Yahoo/yfinance can support prospective capture only. Two additional leads—dAgentBase/FMP consensus panel and Gloom Data—do not solve the full-history/free-access problem.

## Source-by-source findings

### 1. dAgentBase / Financial Modeling Prep quarterly analyst consensus panel
- Listing: https://dagentbase.com/listing/25d518d1-9f64-41f8-a8f4-13a452893aae
- Publisher listing advertises 175,834 rows across 8,480 US issuers, date range 2016-01-01 to 2026-09-05, with quarterly low/average/high consensus and analyst counts for EPS, revenue, EBITDA, EBIT, net income and SG&A.
- Its methodology says the builder fetched FMP's analyst-estimates endpoint with period=quarter and limit=80, filtered dates to 2016 onward, and the result is a static snapshot reflecting what FMP had indexed as of build date.
- Schema includes symbol, date, consensus fields and analyst counts, but the listing does not document date as a historical observation/as-of timestamp or preserve multiple snapshots of each fiscal estimate as known at successive dates. Sample dates resemble quarter-end fiscal-period dates.
- Disposition: NOT a validated point-in-time revision history. Do not calculate upgrades/downgrades over time from this panel or backtest it as if date were the consensus observation date. It may have descriptive use as a latest-vintage estimate-by-period panel only, after separately confirming raw-file semantics and reuse license. No file was claimed or downloaded.

### 2. Gloom Data analyst-estimates revisions API
- Documentation: https://gloom.sh/datasets/docs/datasets/analyst-estimates
- Unlike the static FMP panel, the API documents revision records with observedOn, recordedAt, publishedAt, observedAt and asOf controls. This is structurally relevant to PIT research.
- Free tier is limited to AAPL, MSFT, NVDA, AMZN, GOOGL, META, TSLA, AMD, NFLX and JPM; from no earlier than 30 days; to within 30 days; asOf within 30 days; max 25 rows per page. Broader symbols and longer history are plan/credit-gated. The revision endpoint costs 4 credits per listing.
- Disposition: NOT a free S&P 500 breadth solution and not adequate for multi-regime historical testing. A ten-mega-cap 30-day slice would create severe universe/coverage bias. No account, paid credits or trial used.

### 3. S&P Capital IQ Estimates Snapshot
- Official product page: https://www.spglobal.com/market-intelligence/en/solutions/capital-iq-estimates
- Vendor describes snapshots every two hours and all updates since August 2016, with effective-date fields. This is a credible commercial PIT alternative, but not free/publicly downloadable. No purchase authorized.

### 4. I/B/E/S via WRDS / LSEG
- University guide: https://libguides.vu.nl/finding-data/ibes
- Guide describes US monthly Summary History from 1976 and daily analyst-level Detail History from 1983. Access is through institutional WRDS/LSEG arrangements; no unrestricted public download identified. This is potentially the strongest long-history academic path if the user has eligible institutional access, but none is assumed.

## Implications for the existing research design
- Keep ESTIMIZE_POINT_IN_TIME_REVISION_SCREEN_SPEC_2026-12-16.md unchanged.
- Keep Factor Watch (daily snapshots since June 2026) and Yahoo/yfinance (daily capture required) in the prospective-monitor category only.
- Do not substitute dAgentBase static consensus panel, Factor Watch latest-vintage completed-year earnings path, analyst ratings history, SEC reported actuals, or Gloom's 10-symbol free slice for the required historical PIT constituent-level revision panel.
- Estimize remains the preferred practical target for 2012+ history, subject to explicit access and retention/derived-output terms. I/B/E/S remains the academic alternative if institutional access exists.
- No new predictive test was run because no newly identified source meets the data-validity gate. No model or candidate was changed.

## Current disposition
BLOCKED — no authorized, free, broad-universe historical PIT revision dataset found. Next useful low-cost step is to determine whether institutional I/B/E/S access is already available to the user or to seek a no-cost sample/academic-access quote from Estimize without committing to a purchase. Do not send any request or initiate any trial without user authorization.

## Source evidence
- dAgentBase listing: https://dagentbase.com/listing/25d518d1-9f64-41f8-a8f4-13a452893aae
- Gloom API docs: https://gloom.sh/datasets/docs/datasets/analyst-estimates
- S&P Capital IQ Estimates: https://www.spglobal.com/market-intelligence/en/solutions/capital-iq-estimates
- I/B/E/S university access guide: https://libguides.vu.nl/finding-data/ibes
