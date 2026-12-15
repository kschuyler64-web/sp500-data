# Research continuity addendum — 2026-12-15

This addendum supplements the main continuity log and data workaround register. Frozen Candidates A and B remain unchanged.

## Completed explicit-cashflow audit

- GitHub Actions run: https://github.com/kschuyler64-web/sp500-data/actions/runs/49610733748
- Artifact ID: 16914146538; artifact SHA-256: fc01ab00c4ed421d674772442e761e0a7f6926ce14b560a1e658a83d164e2d80.
- Period 2007-06-01 to 2026-12-14, 4,916 XNYS sessions, $100,000 initial, 5 bps per traded side.
- Cashflow-position ledger validated: distribution entitlement to prior-close holders on ex-date; receivables; payable date; reinvestment; XLU split; no negative positions; weights sum to one. Max NAV bridge residual 4.66e-10; independent NAV residual 2.33e-10; no terminal receivables.
- Core performance values: A control $923,980 /12.0538% CAGR/-17.3169% MaxDD; A combined $928,219/12.0801%/-17.3169%; B control $1,064,336/12.8678%/-19.2416%; B combined $1,069,085/12.8935%/-17.0346%; SPY B&H $643,721/10.0000%/-55.0890%.
- B combined's +$4,749 end value (+0.45%), +0.0257pp CAGR, 2.207pp lower MaxDD vs B control is a modest risk-reduction challenger, not proof of durable alpha. 2018Q4 and 2022 Jan-Oct windows did not show a uniform advantage. No baseline changes.
- Full report: research/audit/CLIENT_READY_AB_BIL_EXPLICIT_CASHFLOW_AUDIT_RESULTS_2026-12-15.md (commit e316d9f6be6cce6a7ca063d1fed278f68f75d12d).

## BIL sleeve fraction test

- Varying the fraction of the 75% defensive IEF sleeve swapped to BIL from 0,25,50,75,100% reproduced 0% and 50% positions in the explicit audit within $0.05 and numerical precision.
- Candidate B + CNN results: 25% sleeve substitute ($1,085,380 /12.9810%/-18.1705% DD/Sharpe .9190); 50% ($1,069,085/12.8935%/-17.0346%/.9154); 75% ($1,052,683/12.8042%/-16.6643%/.9109); 100% ($1,036,186/12.7131%/-16.6643%/.9056). Candidate B 25% and 50% are retained as challengers only. 100% dominated 75% in this sample. Candidate A's full-period MaxDD remained its 2011 trough.
- Full report: research/audit/BIL_DEFENSIVE_SLEEVE_FRACTION_DOSE_RESPONSE_2026-12-15.md (commit a558d07a65ce3753609e7229f7db8e7134412c09). Local CSV outputs are fractional_bil_dose_response_results.csv and fractional_bil_reconciliation.csv.

## Credit and VIX predictive screens — negative

- BAA10Y run 49574534038 / artifact 16897261168: holdout Jan 2 2019–Sep 18 2026, n=1939. AUC price-only .6576/.6204; credit-only .5806/.4988; price+credit .6212/.5263 for 20-session -5% and 60-session -8% drawdown labels. Brier also worse when adding credit.
- VIX/VIX3M run 49574750132 / artifact 16898200657: same holdout. AUC price-only .6470/.6249; vol-only .6025/.5111; combined .6446/.5561. Tiny Brier movements, but ranking metrics deteriorated.
- Do not add the exact BAA10Y or VIX/VIX3M feature bundles to Candidates A/B; close these definitions on this holdout rather than tuning.
- Combined report: research/credit_vol/BAA10Y_AND_VIX_TERM_STRUCTURE_HOLDOUT_RESULTS_2026-12-15.md (commit 026f38e9ed2114eff628473a6667a71d12ebda49).

## Point-in-time quarterly corporate-profit screen

- Code: research/corporate_profits_alfred_incremental_screen.py (commit f08afcf63e6d2868c3aa17fd5a9f5a2a00be49bc).
- Workflow: .github/workflows/corporate-profits-alfred-screen.yml (commit 161016af4053449513557567c2eee4ab1512f0b4).
- Run 49623256122: https://github.com/kschuyler64-web/sp500-data/actions/runs/49623256122.
- Uses public ALFRED as-of graph endpoint to retrieve CPATAX, BEA corporate profits after tax with IVA/CCAdj. One vintage per completed XNYS month-end; each vintage only joined from its own date forward, preventing future vintage leakage. Features are current published quarterly profit year-over-year growth and its two-quarter change. Compare SPY price-only, profits-only, price+profits on same price/drawdown forecast setup; train through 2018-09-30 and 2019+ holdout.
- CPATAX is broad nominal aggregate quarterly profits, not S&P500 analyst revisions or revision breadth; daily repeated data produces serial dependence, limiting effective n. If this screen fails or lacks predictive value, do not pretend it is an analyst revision proxy.
- At last check on Dec 15, job was in progress at vintage calculation step; dependencies and pinned SPY hash check passed; no result artifact yet. Recheck run before drawing conclusions.

## Project decision

- Keep Candidate A and B as frozen. The completed accounting audit validates accounting mechanics, not a model rule adoption.
- Continue independent earnings data work only where publication dates and historical point-in-time values are verifiable. Commercial I/B/E/S, FactSet and Capital IQ data are unavailable publicly as continuous constituent-level exports; do not relabel CPATAX as analyst revisions.


## Estimize point-in-time analyst-estimate data feasibility

- Official Estimize data dictionary: https://www.estimize.com/data_dictionary. Its published documentation states that U.S. equity/ADR quarterly EPS/revenue estimates cover 3,000+ companies since January 2012, with every estimate/revision timestamped and daily consensus history; consensus snapshots are point-in-time, never restated. Stable instrument IDs should be used, not current tickers.
- Full 2012+ institutional daily files/history packs require onboarding/licensing. Premium Plus API offers only one year of history; academic/testing history packs may be available, with academic licensing required if research is published. No public full historical download has been established. Do not scrape or use gated data without authorization.
- Best identified source for real point-in-time estimate revisions. If sample/history pack obtained, test percentage of current point-in-time S&P500 constituents with downward EPS revisions, median 30/90-day next-fiscal-year consensus change, net revision breadth, and sector-neutral diffusion. Use dated membership/security IDs, minimum contributor and constituent coverage rules, and avoid including post-release estimates. Since history begins 2012, evaluate as a separate 2012+ research arm.
- Feasibility report: research/earnings/ESTIMIZE_POINT_IN_TIME_DATA_FEASIBILITY_2026-12-15.md (commit a0f6da76ddd366b7ad4b61674d6a38f44726600a).
- Source refs used: Estimize data dictionary and FAQ at https://www.estimize.com/data_dictionary and https://www.estimize.com/data_access_faq.


## Follow-up check and ALFRED retrieval optimization — 2026-12-15

- Rechecked run 49623256122 after the prior note: it remained `in_progress`; job 152824022359 remained on step 6, “Run ALFRED point-in-time corporate profits screen.” No artifact was present. The setup, dependencies, and pinned SPY input-hash validation had passed. A job-log download attempt returned a temporary-log 404, so no failure cause is established. Do not infer a model result.
- Code inspection found the current script launches one ALFRED graph CSV request for every completed XNYS month-end (approximately 239 historical vintages), with 5 workers and up to 5 retries per request. This preserves point-in-time values but is a slow retrieval design and is likely the bottleneck; this is a diagnosis from code and run state, not confirmed from logs.
- Official FRED API documentation provides a more efficient path: `fred/series/observations` supports `output_type=2` (all observations by vintage date), `output_type=3` (new and revised observations only), `output_type=4` (initial release only), and a comma-separated `vintage_dates` parameter. For non-daily series the documented CSV limit is up to 1,000 vintage dates, so the ~239 month-end dates fit in one request. The API requires a registered FRED API key. Source: https://fred.stlouisfed.org/docs/api/fred/series_observations.html (parameters and output_type definitions).
- Preferred repair if a FRED key can be securely added as a GitHub Actions secret: retrieve the CPATAX vintage panel in one batched request (or use output_type=3 to reduce repeated observations), then validate exact date/value coverage and reproduce the same feature calculations. Never hardcode the key in the repository or print it in logs. Do not silently change the current run's methodology midstream.
- ALFRED vintage-date discovery endpoint also exists but requires an API key; it returns dates on which observations were actually released or revised. Source: https://fred.stlouisfed.org/docs/api/fred/series_vintagedates.html.
- Estimize remains the strongest identified equity-level point-in-time EPS revision source, but full 2012+ history requires an approved history pack/institutional access. S&P Capital IQ Estimates also advertises point-in-time snapshot history from August 2016, but it is a commercial dataset and is not a public free substitute. Source: https://www.spglobal.com/market-intelligence/en/solutions/capital-iq-estimates.


## Keyless ALFRED batch retrieval repair — latest continuation

- User confirmed no FRED API key is available. Do not block this research on obtaining one.
- Replaced the inefficient one-request-per-month-end ALFRED retrieval in `research/corporate_profits_alfred_incremental_screen.py` with keyless batched requests to the public ALFRED graph CSV endpoint. Commit: `c4b49d341248743e785d6404dad03a5c4e7468ad`.
- The script now pairs repeated `CPATAX` IDs with comma-separated month-end XNYS vintage dates, capped at 12 per request, waits 2.1 seconds between batches, and validates the exact returned header and requested vintage count. This is important because ALFRED's graph endpoint can silently truncate batches larger than 12 or mislabel malformed requests; the code now fails closed rather than accepting shifted or missing vintages.
- This uses the public ALFRED graph CSV download, not the keyed FRED API. ALFRED's official help confirms that a vintage date returns data as it actually existed on that date and distinguishes full vintage snapshots from revised-only output. Independent endpoint testing documents repeated IDs paired one-to-one with vintage dates and the safe 12-vintage batch size.
- Estimated retrieval reduction: approximately 239 single-vintage requests becomes about 20 validated requests, with a 2.1-second pause between batches. This is a code-based estimate, not a measured run time yet.
- New workflow run was not returned by GitHub's commit-to-workflow-run lookup after the code update; GitHub App commits do not consistently trigger Actions push events. No new result is claimed. If no run appears, manually use the workflow's existing `workflow_dispatch` action in GitHub Actions; no API key or repository secret is needed.
- Sources: official ALFRED download help https://alfred.stlouisfed.org/help/downloaddata; tested public graph endpoint/batch behavior https://prismdatalab.com/posts/alfred-vintages-data-revisions.html (updated 2026-12-01).
- Existing run `49623256122` had remained `in_progress` on the old code's one-vintage-per-request step at last check and has no artifact. It must not be confused with a run of the batched code.


## 2026-12-15 — CPATAX ALFRED retrieval failure confirmed; endpoint correction and smoke test

- Runs #6 and #7 (IDs 49639711321 and 49640741598) both failed before producing artifacts. Both passed dependency installation and the pinned SPY input SHA-256 check (13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba).
- Both failed on the first three-vintage request for 2007-01-31 through 2007-03-30. The code sent that request to https://fred.stlouisfed.org/graph/fredgraph.csv; four attempts each ended in a 75-second ReadTimeout. Upload step was skipped; no result artifact exists.
- Important endpoint correction: fredgraph.csv is the current FRED graph CSV endpoint, not the public keyless ALFRED historical-vintage endpoint. The documented keyless graph route is https://alfred.stlouisfed.org/graph/alfredgraph.csv with repeated series IDs paired one-to-one with vintage_date values. The public FRED API offers vintage_dates and output_type=2/3/4, but the API requires a registered API key; user has no key. Official docs: https://fred.stlouisfed.org/docs/api/fred/series_observations.html and https://alfred.stlouisfed.org/help/downloaddata. Endpoint/batch testing reference: https://prismdatalab.com/posts/alfred-vintages-data-revisions.html.
- Do not interpret Runs #6/#7 as tests of the correct ALFRED endpoint. However, earlier correct-host attempts also timed out: run 49632854239 (batch 12, 120-second timeout) and runs 49633539703 / 49633451737 (batch 3, 75-second timeout with retries). Thus correct-host reachability remains unproven in the GitHub Actions environment.
- Added an isolated one-vintage smoke test, deliberately separate from the full screen: research/alfred_endpoint_smoke_test.py; workflow .github/workflows/alfred-endpoint-smoke-test.yml. It requests one historical CPATAX vintage (2018-12-31) from the correct ALFRED host, validates exact CSV header, sufficient observation count, numeric values, and no future observations. It does not use or require an API key and does not touch Candidate A/B.
- Smoke test commits: script 4059319c2cfbc786622e0643032e993562d5491c; workflow 65d7d82084184e9f045a16fe87cfe77c1b64cd3a. Check Actions for the smoke-test run(s) before any further full-screen attempt.
- Next step: inspect the one-vintage smoke-test run. If it passes, restore the full-screen script URL to the ALFRED host and proceed with a conservative batch design, retaining exact header/vintage/date validation. If it times out, stop retrying the same endpoint from GitHub Actions and investigate an alternate official ALFRED download route or permitted local data transfer. Do not substitute current-vintage FRED values for historical as-of vintages.
- No CPATAX predictive metrics, artifacts, or model conclusions have been produced. Leading Candidate A and all candidate definitions remain unchanged.
