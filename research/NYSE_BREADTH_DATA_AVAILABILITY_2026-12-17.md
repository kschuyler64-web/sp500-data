# NYSE Advance/Decline and 52-Week High/Low Breadth Data Availability — 2026-12-17

## Decision

**DATA-BLOCKED — NOT TESTED.** A daily NYSE advance/decline and new-high/new-low breadth challenger is conceptually relevant, but a complete, consistent, freely accessible 2007–2026 point-in-time series was not established. No paid data source is authorized.

## Sources checked

1. Unicorn Research historical advance/decline archive: https://unicorn.us.com/advdec/
   - It provides historical NYSE/AMEX/NASDAQ advances, declines, unchanged issues, volume, and 52-week highs/lows.
   - The site states that its source feeds stopped providing data or stopped accepting server-side requests; historical data are available only through 2020-02-10 and no updates are available after that date.
   - The archive warns that vendors disagree on what counts as an advancing/declining issue, on the issue universe, and on the definition of unchanged. It reports median values across varying available sources rather than a single consistent exchange feed.
   - The 52-week highs/lows series began only on 2005-11-27.
   - The site also documents a volume scale discontinuity beginning 2002-06-21; volume-based breadth is therefore not suitable without additional repair.

2. McClellan Financial market breadth data: https://www.mcoscillator.com/market_breadth_data/
   - Current daily readings are public, but historical breadth, volume, and new-high/new-low datasets are available for purchase/download.
   - McClellan notes that it uses WSJ/Barron's final breadth readings and that other data providers can produce different numbers.
   - No paid historical data were purchased.

3. Pinnacle Data: https://pinnacledata2.com/orderdb.asp
   - Historical breadth databases are paid products; no purchase authorized.

## Why no partial test was run

The free Unicorn archive ends in February 2020, leaving almost the entire post-2020 holdout unavailable. The remaining public daily readings are not a substitute for a historical panel. McClellan and Pinnacle historical data are paid. Mixing vendors or backfilling later years from current snapshots would create a source discontinuity and undermine the matched holdout.

## Research disposition

Do not run a partial 2007–2020 screen and do not extrapolate or interpolate 2020–2026 breadth values. Reopen only if a complete lawful historical export from a consistent source is supplied or paid access is explicitly authorized.

Status: **DATA-BLOCKED / NOT TESTED.** Leading Candidates A and B remain frozen.
