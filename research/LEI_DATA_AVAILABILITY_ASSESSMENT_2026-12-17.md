# U.S. Leading Economic Index / OECD CLI — Data Availability Assessment (2026-12-17)

## Executive decision

**Do not run a historical LEI predictive or portfolio test yet.** The free public OECD U.S. Composite Leading Indicator (CLI) series has long historical observation coverage, but its point-in-time release/vintage record is not long enough to support the project's standard 1994/2007-to-present chronological test. The Conference Board's official LEI/BCI source documents frequent, irregular historical revisions and directs users to its full BCI data files rather than splicing old press-release tables. No paid data access is authorized.

This is a data-readiness finding, not evidence that LEI has no predictive value.

## Candidate 1 — OECD U.S. Composite Leading Indicator (CLI)

- FRED series: `USALOLITOAASTSAM`.
- Monthly, seasonally adjusted, amplitude-adjusted index; current observation history begins January 1955.
- Latest series page at research time: November 2026 observation, updated December 15, 2026.
- Public FRED table: https://fred.stlouisfed.org/data/USALOLITOAASTSAM
- ALFRED series/vintage page: https://alfred.stlouisfed.org/series?seid=USALOLITOAASTSAM
- ALFRED vintage download page: https://alfred.stlouisfed.org/series/downloaddata?seid=USALOLITOAASTSAM
- ALFRED release metadata shows the current amplitude-adjusted series was first available in its vintage record on 2018-07-17. The earlier historical observations are backfilled/reconstructed current history, not a complete 1955-onward archive of values as investors saw them at each historical release.
- OECD says CLIs are compiled and published monthly. An OECD technical reference describes CLI publication as typically about two months after the observation reference period; operational backtests should use actual publication dates/vintages, not month-end observation dates.
- OECD public API provides current data, but the current series alone does not reconstruct historic publication vintages.

## Candidate 2 — The Conference Board U.S. LEI / BCI

- The Conference Board states the U.S. LEI is released monthly, typically in the third week, and its press-release tables contain calculations for the latest six months.
- The Conference Board specifically recommends maintaining the full BCI electronic dataset rather than reconstructing a history by splicing press releases, because historical revisions are common and do not follow a regular schedule.
- The Conference Board states the BCI electronic data files are the way to obtain the full history; the official source is its website.
- Public documentation: https://www.conference-board.org/data/bci/index.cfm?id=2157
- The official page identifies member-exclusive access to the full range of products/data. We have not established a free, complete, downloadable point-in-time vintage archive for the LEI. No subscription or purchase is authorized.

## Why a current-history backtest would be invalid

1. The current OECD CLI historical series contains values that were revised after their original publication dates.
2. A model using those revised values at earlier historical dates would unknowingly use future information.
3. A generic one- or two-month lag does not solve revisions: it delays availability but still uses the final revised observation rather than the original vintage.
4. The Conference Board confirms that historical revisions are common and irregular, making a synthetic vintage from current history particularly unsafe.
5. A test limited to ALFRED vintages from July 2018 onward would provide only a short monthly sample, too few independent correction/recovery episodes to support a robust training/holdout model or portfolio-overlay decision under the project's standards.

## Decision / next action

- Mark LEI as **DATA-BLOCKED — NOT TESTED**, not rejected.
- Do not use current revised OECD CLI values as if they were historically known.
- Do not splice the latest-six-month Conference Board press-release tables into a supposed full history.
- If the user later supplies an authorized historical BCI/LEI vintage archive, or explicitly authorizes a data license, first audit its release timestamps and revision coverage. Only then preregister the LEI feature definition and run the same chronological incremental-value protocol.
- In the meantime, keep Candidates A and B unchanged. Do not promote an LEI signal or infer that macro-leading indicators are generally useless.

## Source notes

1. FRED table data for USALOLITOAASTSAM: https://fred.stlouisfed.org/data/USALOLITOAASTSAM
2. ALFRED vintage series page and release-date metadata: https://alfred.stlouisfed.org/series?seid=USALOLITOAASTSAM
3. ALFRED download/vintage selector: https://alfred.stlouisfed.org/series/downloaddata?seid=USALOLITOAASTSAM
4. OECD CLI FAQ (monthly compilation/publication): https://www.oecd.org/en/data/insights/data-explainers/2024/04/composite-leading-indicators-frequently-asked-questions.html
5. Conference Board BCI/LEI FAQ (release cadence, latest-six-month press release tables, full-history BCI datafiles, irregular revisions): https://www.conference-board.org/data/bci/index.cfm?id=2157
