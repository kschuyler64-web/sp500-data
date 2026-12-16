# Zacks Historical Earnings Estimate Data — Source Assessment — 2026-12-16

## Executive conclusion
Zacks should be treated as the highest-priority historical point-in-time earnings-estimate data lead identified so far. Its own documentation describes long histories of annual and quarterly EPS consensus, daily consensus observations, and detailed estimate revisions containing prior and new estimates with estimate dates. The stated histories reach back to 1978/1979 for annual EPS and 1982 for quarterly EPS. This may meet the historical depth needed for a robust market-regime study better than Estimize's documented 2012 start.

**Access is not confirmed free.** Zacks says history files are available through WRDS for academic research and directly through its Zacks Research System for backtesting. WRDS access normally depends on institutional entitlement. No purchase, trial, account, sample request, or vendor contact was initiated.

## Official source findings

### 1. Zacks Data FAQ
https://zacksdata.com/consensus/faq/
- Annual EPS estimate history: 1979 onward.
- Quarterly EPS estimate history: 1982 onward.
- Consensus ratings history: 1985 onward.
- Sales estimates and price targets: 2000 onward.
- History files available for academic research through WRDS and directly from Zacks in the Zacks Research System for backtesting.
- Coverage: US and Canadian companies with at least one sell-side analyst, usually around 5,000 companies.
- Two EPS definitions: Zacks BNRI and Street. Zacks says Street is intended to match the common FactSet/S&P/LSEG/Bloomberg definition; BNRI is used for quantitative backtesting in the Zacks Research System. For our external-comparability study, request Street EPS first and treat BNRI only as a separately specified sensitivity.
- FAQ states individual analyst estimates are only available to buy-side institutional clients properly entitled by brokerage firms. Do not assume that individual broker-level history is included in academic access.

### 2. Zacks Institutional Services historical data page
https://zackspro.com/historical.asp
- Detailed broker estimates include Estimate Date, Brokerage Name, Analyst Name, Estimate Type, Annual/Quarterly/LTG, Prior Estimate, New Estimate.
- Daily consensus estimates include Observation Date, Estimate Type, Annual/Quarterly/LTG, Mean, High, Low, Standard Deviation, Number of Brokers, Number of Upward Estimates, Number of Downward Estimates.
- Annual and LTG EPS history 1978 onward; quarterly EPS history 1982 onward.
- This is particularly relevant because the daily observation date and revision counts can potentially support point-in-time consensus breadth without needing individual analyst identities.

### 3. Zacks Data consensus product
https://zacksdata.com/datasets/consensus-data/
- Six consensus datasets updated daily, including quarterly and annual EPS for roughly 5,000 US/Canadian companies.
- Each includes current consensus, contributor count, recent consensus changes, and mean/median/high/low/standard deviation.
- Delivery options include API, bulk CSV, scheduled SFTP and partner DaaS. Pricing, file formats and API documentation require vendor discussion.

### 4. WRDS distribution
https://wrds-www.wharton.upenn.edu/pages/about/data-vendors/zacks/
- WRDS lists Zacks Investment Research as an available vendor dataset and links a data dictionary behind login.
- This confirms an academic distribution route, but does not establish the user's university subscription or data entitlement. Do not assume access.

## Fit to our preregistered research design
Potentially excellent, subject to schema and rights validation:
- History starts well before the 2007 SPY price sample, so a 2007+ revision panel may be possible.
- Daily consensus observation dates and upward/downward estimate counts can support month-end point-in-time revision breadth.
- Prior/new estimate fields may support direct revision counts and magnitude features if the appropriate access tier includes them.
- The universe is broader than the S&P 500, but we still need historical constituent membership by date to avoid survivorship bias. A broad vendor universe alone does not solve index membership reconstruction.

## Required validation questions before accepting any sample
1. Does the academic/WRDS entitlement include daily consensus observation history from 2007 onward, and for which EPS fields/periods?
2. Are historical observation dates true point-in-time snapshots as available on each date, or can prior observations be restated?
3. Are upward/downward counts based on analyst estimate revisions observed within the day, a rolling window, or another rule? Obtain exact definitions.
4. Does the dataset provide stable permanent security identifiers and delisted/merged entities, or only current ticker/CUSIP mappings?
5. Does academic access include daily consensus breadth fields but exclude detailed individual analyst estimates? Confirm explicitly.
6. Which EPS definition is in the historical file—Street or BNRI—and are definitions consistent through time?
7. What are retention, derived-data, publication and reproducibility permissions?
8. Can a small no-cost schema/sample be made available before any paid decision?

## Disposition
**HIGH-PRIORITY LEAD — ACCESS/SCHEMA UNCONFIRMED.** Check whether the user's university or another existing institution already has WRDS access and specifically the Zacks dataset entitlement. If not, a no-cost access/sample inquiry could be considered only with user authorization. Do not start a paid trial, purchase, or vendor request without permission. Do not change the preregistered feature specification or model candidates until data fields, timestamp semantics, coverage, membership mapping and rights are verified.

Leading Candidates A and B remain frozen. No investment model result is changed by this source discovery.
