# Second NERI / Earnings-Revisions Source Pass — 2026-12-16

## Scope

A further public-source search was performed for a downloadable numeric S&P 500 earnings-revision series or a credible substitute. Frozen Candidates A and B remain unchanged. No model test, portfolio simulation, purchase, trial, subscription, or vendor contact was initiated.

## Findings

### 1. Factor Watch: valuable point-in-time capture, but very short history

Official public methodology:
https://factorwatch.ai/methodology.html
Live revisions page:
https://factorwatch.ai/revisions.html

The methodology states:
- Daily point-in-time analyst consensus snapshots are captured for every S&P 500 constituent beginning 2026-06-10.
- The broader FW 3000 universe begins 2026-07-04.
- Stored fields include FY EPS/revenue mean, high, low and analyst count.
- Revision breadth is computed from the fraction of names raised minus the fraction lowered; windows are exact 1/5/20/60 NYSE sessions.
- The archive cannot be backfilled; its history exists because snapshots are collected daily.
- The S&P 500 series intersects broad-era snapshots with the committed S&P membership to avoid silently changing the universe.
- FY1 definition and fiscal-year roll rules matter; a name whose FY1 changes is unmatched for one window length.
- The public revisions page does not expose a CSV or JSON download link in its rendered interface.

This is a genuinely point-in-time archive, not a reconstructed backtest. However, it has only about six months of history as of 2026-12-16, far too short to test multiple bear markets/corrections or establish chronological holdout robustness. It may be a prospective research series if a reproducible raw-data export or permitted capture route is available. Do not assume permission to scrape or redistribute its raw archive. It is not a substitute for 1985+ NERI.

### 2. Macro Monitor: FactSet forward EPS revisions chart, but no raw export confirmed

Page:
https://johnewzhang.com/macro-monitor/

The public page lists a monthly ten-year chart called “Forward EPS revisions,” described as change in S&P 500 forward 12-month EPS estimate since quarter start, sourced to FactSet. The page's general notice says charts are for viewing only and data may not be copied or redistributed. The reviewed page did not expose a numeric CSV/API export or a detailed public historical data file. This is a potentially useful visual cross-check, not a data source for our own backtest without permission and a usable numeric series.

This feature is estimate-magnitude change from quarter start, not NERI's up/down estimate revision breadth. Keep definitions separate.

### 3. Commercial PIT alternatives reconfirmed

- S&P Capital IQ Estimates Snapshot: official S&P Global product describes point-in-time snapshots every two hours and all estimate database updates since August 2016. This is technically suitable, subject to commercial access and licensing. https://www.spglobal.com/market-intelligence/en/solutions/capital-iq-estimates
- LSEG I/B/E/S History Data Feed: LSEG describes historical estimates and related analyst data for quantitative research/backtesting. Commercial access. https://www.lseg.com/en/data-catalogue/company-data/ibes-estimates/actuals
- Nasdaq Data Link ZSES: premium dataset for historical estimated and actual Street earnings, daily delivery, quarterly data, history from Feb 2012, 10,000+ companies; its page describes 12 quarters of history. It is not clearly a daily point-in-time consensus revision archive and is premium. https://data.nasdaq.com/databases/ZSES
- Estimize: official data dictionary describes estimates and revisions since Jan 2012, including daily consensus history and timestamped revisions, but authorized historical access remains unresolved. https://www.estimize.com/data_dictionary

### 4. Sources explicitly rejected as historical PIT substitutes

- Factor Watch's “By year” chart uses the last consensus on record for each completed year for today's members. It is not a point-in-time historical revision path.
- Static FMP/dAgentBase consensus rows do not document historical daily as-of snapshots or revision timestamps (previously audited).
- Shiller S&P earnings and FactSet forward EPS level charts are earnings levels/forecast magnitudes, not revision breadth; they cannot be substituted for NERI without defining a distinct test.
- Earnings surprises and SEC filing counts are different concepts, not analyst estimate revision breadth.

## Disposition

No new free, numeric, long-history, point-in-time S&P 500 revision breadth series was found.

The best options remain:
1. Yardeni NERI chart, 1985+ monthly / 2006+ weekly, for carefully documented approximate digitization only if the user elects that route or a numeric export becomes accessible.
2. Direct Zacks inquiry for a no-cost sample/schema and research terms; previously approved, still unsent pending a connected email action.
3. Commercial Estimize / S&P Capital IQ / LSEG I/B/E/S data, but no paid access is authorized.
4. Factor Watch as a forward-only prospective dataset, subject to lawful, reproducible access to its raw snapshots.

## Research recommendation

Do not burn additional cycles testing proxies that are not the same feature. The next high-value step is either (a) receive a no-cost Zacks sample/schema through the already approved inquiry, or (b) explicitly authorize a chart-digitization project for Yardeni NERI. A prospective Factor Watch archive can be preserved separately, but six months is not a historical validation sample.

No NERI result has been numerically tested. No threshold has been selected. No portfolio overlay has been adopted. Candidates A and B remain frozen.
