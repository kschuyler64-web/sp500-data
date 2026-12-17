# CFTC TFF S&P 500 Futures Positioning — Data Readiness — 2026-12-17

## Decision
**DATA GATE: PASS WITH CONDITIONS for a limited predictive screen.** This is not a result and does not authorize a portfolio overlay. Use only contemporaneous TFF reports from the live TFF era, apply a conservative publication lag, and exclude the pre-launch backcast history and the new semiweekly cadence transition.

## Official source and selected market
- Official CFTC Public Reporting Environment filtered view: TFF Futures Only, dataset ID `gpe5-46if`.
- Dataset includes E-mini S&P 500 futures, contract market name `E-MINI S&P 500`, CFTC contract market code `13874A`.
- Use Futures Only, not TFF_All (which combines Futures Only and Futures-and-Options Combined rows) and not Combined. This prevents duplicate inclusion of the same contract under two reporting formats and avoids options exposure in the first pass.
- Required fields: report date, contract name/code, open interest, Asset Manager long/short positions, Leveraged Money long/short positions, and reportable trader counts / position percentages where available.
- Official filtered dataset: https://publicreporting.cftc.gov/Commitments-of-Traders/TFF-Futures-Only/gpe5-46if
- CFTC describes the API/download environment as public and supports CSV/RDF/RSS/TSV/XML exports without a required API token.

## History and classification controls
- TFF was introduced in July 2010. The currently displayed historical TFF data are extended back to June 13, 2006 using later trader classifications (backcasting). CFTC explicitly warns that it does not maintain historical large-trader classifications and that backcasting becomes less accurate further back in time.
- Exclude all report dates before 2010-07-22. Do not use the backcast 2006–July 2010 segment in a model.
- TFF classification is based on trader business purpose, not a definitive label for each position's speculative/hedging intent. Leveraged Money typically includes hedge funds, CTAs, CPOs and certain other money managers; Asset Manager includes institutional investors and portfolio managers. Treat both as imperfect group-level proxies.
- CFTC states that historical COT data are not updated once published. However, its explanatory notes acknowledge that classification/reporting changes can occur and corrections may be published. Preserve each retrieved raw snapshot and hash; audit any announced historical correction before accepting it.

## Point-in-time availability convention
- Through the old weekly regime, report positions were measured Tuesday and generally released Friday at 3:30 p.m. ET. CFTC does not provide a complete historical release-date list (only the most recent 13 months).
- For the retrospective screen, use a conservative fixed knowledge date: **report date + 7 calendar days**, then make the feature available at the next XNYS session open. This deliberately sacrifices several days of signal freshness but avoids treating Tuesday's position date as the publication date and provides a buffer for ordinary holiday delays.
- CFTC began semiweekly publication on 2026-12-16: Monday data publish Wednesday and Wednesday data publish Friday, both at 3:30 p.m. ET. Exclude report dates on/after 2026-12-14 from the historical weekly test to avoid mixing cadence regimes. Any future live monitor must separately encode the semiweekly schedule and actual release dates.
- The seven-day convention is a conservative research assumption, not a reconstructed historical timestamp. If a verified historical release archive becomes available, it should replace the proxy in a separate audit, not silently change the screen.

## Sample and proposed fixed features
- Proposed live-TFF sample: report dates 2010-07-22 through 2026-12-09 inclusive (subject to first actual valid report date and data completeness).
- Primary contract: E-mini S&P 500 futures only, code 13874A.
- Fixed normalized positions: (Leveraged Money long - short) / total open interest; (Asset Manager long - short) / total open interest.
- Fixed change features: four-report change in each normalized net-position measure. No threshold/percentile sweeps, no alternative contracts, no combined-report variants.
- Validate duplicate report dates, missing weeks, contract code/name stability, positive open interest, position totals, nulls, field units, and whether any missing rows reflect reporting-threshold exclusions. Do not silently forward-fill missing reports.
- Join each observation to SPY only from its conservative knowledge date onward. Never align features to the Tuesday report date.

## Research design if data audit passes
- Predictive screen only, incremental to price-only. Use the established project targets: next 20 sessions minimum SPY adjusted close <= -5%; next 60 sessions minimum <= -8%.
- Keep the established price-only feature set, chronological split, model family, regularization and top-decile alert budget fixed from the prior screens; no tuning on the holdout.
- Training begins only after the TFF live period and feature warm-up, ending 2018-09-28; holdout starts 2019-01-02. Report sample sizes and event counts explicitly; the shorter training window is a material limitation.
- Report daily and month-end results, plus 2019–2022 and 2023+ stability. Any predictive improvement is not sufficient for a portfolio change; only a separate matched portfolio test against frozen Leading Candidate A could establish practical value.

## Sources
- CFTC COT overview and FAQ: https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm
- TFF explanatory notes: https://www.cftc.gov/sites/default/files/idc/groups/public/%40commitmentsoftraders/documents/file/tfmexplanatorynotes.pdf
- TFF Futures Only data: https://publicreporting.cftc.gov/Commitments-of-Traders/TFF-Futures-Only/gpe5-46if
- CFTC announcement of TFF launch: https://www.cftc.gov/PressRoom/PressReleases/5943-10
- CFTC semiweekly launch announcement: https://www.cftc.gov/PressRoom/PressReleases/9336-26
- CFTC release schedule: https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm

## Project controls
Leading Candidates A and B remain frozen. No new allocation, signal, or execution rule is adopted. This assessment registers only a data-feasible research screen.
