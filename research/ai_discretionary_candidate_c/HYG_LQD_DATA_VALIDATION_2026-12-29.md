# HYG/LQD Source Acquisition and Integrity Validation — 2026-12-29

## Outcome

**Pass for preliminary event diagnostics; not yet an execution-grade portfolio dataset.**

The raw file was successfully acquired from the public GitHub mirror:
https://raw.githubusercontent.com/manisahni/marketdata/main/daily_adjclose.csv

Repository:
https://github.com/manisahni/marketdata

The file contains 5,782 data rows and 28 columns (Date plus 27 symbols), from 2004-01-02 through 2026-12-24. HYG begins 2007-04-11; LQD begins 2004-01-02. There are 4,960 common HYG/LQD sessions from 2007-04-11 through 2026-12-24.

The repository README describes the file as daily dividend/split-adjusted closes sourced from yfinance (auto_adjust=True), refreshed weekly. It also explicitly says the file contains closes only, no OHLC or volume, and warns of ETF survivorship / differing inception dates. The CSV's actual last date (2026-12-24) is newer than the README's stated snapshot end (2026-11-16); the CSV itself was inspected and its actual date range is used here. Record this metadata inconsistency.

## Integrity tests

All repository-prescribed integrity checks passed:

- 5,782 rows; 28 columns.
- Dates unique and strictly ascending.
- HYG first populated date 2007-04-11.
- VIX: 82.69 on 2020-03-16; 37.32 on 2018-02-05; 80.86 on 2008-11-20 (rounded to 2 decimals).
- SPY worst daily adjusted-close return occurs 2020-03-16.
- SPY adjusted-close drawdown from 2020-02-19 to 2020-03-23 rounds to -0.337.
- 2011-09-05 (Labor Day) absent from the trading calendar.
- 2023 contains 250 sessions.

These checks are useful for catching truncation, date/calendar errors, and obvious symbol/data corruption. They do **not** independently prove every HYG/LQD historical adjustment is correct.

## Preliminary latest HYG/LQD feature readings

Using the common adjusted-close dates, through 2026-12-24:

- HYG/LQD relative total return, 20 sessions: **+1.218%**.
- HYG/LQD relative total return, 60 sessions: **-1.571%**.
- Change in the 20-session relative return versus the preceding 20-session window: **+2.672 percentage points**.
- HYG/LQD ratio drawdown from its trailing 20-session high: **0.000%** (ratio was at its trailing 20-session high).

Interpretation: short-horizon relative credit performance has improved, while the 60-session comparison remains negative. This is mixed, not a clean credit deterioration signal at the latest available date. The 20-session ratio drawdown reading is zero because the ratio reached a new 20-session high; this is not a statement that there has been no longer-term drawdown.

These are descriptive end-of-sample readings only. They are not event-study results and do not justify any allocation change.

## Independent cross-check status

The mirror's README states that its provenance is a yfinance download cache and that the data is dividend/split adjusted. SigmaField independently describes an ETF adjusted-close file sourced from Yahoo Finance chart data, but its CSV could not be retrieved through the available fetch path. Since both ultimately rely on Yahoo-derived data, they are not genuinely independent price vendors.

Spot checks surfaced in public historical-data pages are directionally consistent with the latest observations (for example, HYG close 76.37 on 2026-12-24 and LQD 2026 year-end close 103.04), but this does not validate the full historical adjusted series or dated distributions. Do not describe this as a full independent cross-vendor validation.

## What this file can and cannot support

Can support:
- HYG/LQD adjusted-close ratio and total-return momentum features.
- Event-level feature snapshots on common HYG/LQD dates.
- Daily signal observation at close.

Cannot alone support:
- Next-session opening execution prices for any portfolio.
- Intraday or gap-sensitive execution.
- Independent distribution reconstruction.
- A truly independent vendor cross-check.

Any eventual portfolio challenger must join to the existing execution panel and retain the frozen 5 bps per traded side assumption. It must be restricted to identical common dates for A, B, and the challenger.

## Next step

Join these daily features to the frozen Candidate A/B event ledger and state-matched control dates, preserving the decision-time cutoff and no-look-ahead rule. Run Stage 1 only: event counts, missingness, event/control separation, confidence intervals, and leave-one-crisis-out sensitivity. Do not tune thresholds. Do not change Candidate A or B.
