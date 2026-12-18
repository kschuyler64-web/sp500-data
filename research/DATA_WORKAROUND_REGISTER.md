# Data Sources, Workarounds, and Resolved Inconsistencies

**Status date:** 2026-12-07. This is a preservation register. Check existing Library files and GitHub artifacts before any new retrieval.

## 1. Primary data path and durable workaround

### Canonical S&P 500 / ETF Parquet
- Upstream: https://github.com/Johnbrick123/sp500-data
- User fork: https://github.com/kschuyler64-web/sp500-data
- Release asset: https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet
- Table: `data/prices.parquet`; documented fields include `date,ticker,open,high,low,close,volume,adj_close,dividends,stock_splits,source`.
- `adj_close` is split- and dividend-adjusted. `close` is source-dependent: Yahoo is already split-adjusted; Tiingo/WIKI/CRSP may be as-traded. Never double-adjust Yahoo splits.
- Dataset claims 12,285,625 records, 1,895 tickers, 1,742 historical S&P 500 members; 3,019 suspended/missing constituent-days are explicitly identified. CRSP comparison reports 99.990% of roughly 6.94m member-days within 0.5 percentage points. Membership provenance has different confidence by era; 2019 onward was reconstructed from Wikipedia change logs in the upstream documentation. Treat point-in-time provenance by date, not as uniformly proven.

### Proven local Parquet workaround
The local runtime previously lacked a working Parquet reader and package installation failed due to DNS/network restrictions. **Do not retry local pip installation or ask the user to install Python.** Use GitHub Actions on the connected fork to read the public Parquet release, run the script, write CSV/JSON outputs, and upload a workflow artifact. Download and inspect the artifact; preserve it in the Library. This workaround was successfully used for multiple ETF and input audits.

## 2. Sources used for Leading Candidate A assets

### SPY and XLU
- Canonical source: upstream Parquet release, extracted by hosted GitHub Actions.
- Dec 7 input audit: SPY 8,034 rows (1995-01-03–2026-12-03); XLU 7,030 rows (1998-12-22–2026-12-03); both Yahoo source; zero missing expected NYSE sessions, unexpected dates, null/nonpositive prices in audited range.
- Yahoo `close` is already split-adjusted for these extracted series; do not apply splits twice. The source audit reported SPY 128 dividend event rows, no split event; XLU 112 dividend event rows and one 2-for-1 split dated 2025-12-05. `adj_close` internal return arithmetic matched `(close + dividends) / prior_close - 1` to floating-point tolerance in the audited rows. This confirms internal consistency, not independent truth of every dividend event.
- Canonical source extract audit artifact: workflow run `47834218285`, artifact `16064529445`, SHA-256 `cd243048c006c1945358e428fa2f03408169ea08b1fb1d58827952d1c8c98efe`; script commit `d3a47171623873739ad4a497e1951f4a05d4efc5`, workflow commit `6301f2ef08c83e467c8a14ec44e55fbb31c2ab48`.

### IEF
- Price input extracted from canonical upstream Parquet via GitHub Actions.
- Official iShares/BlackRock distribution history was reconciled to Yahoo. In 2007-05-30–2026-12-03, 235 official events existed; Yahoo had 234 and omitted 2026-12-01 distribution $0.305785. Use official issuer value, not rounded Yahoo event value.
- Input audit commit `a734e020cb2e3187b362147eabb27941743dd1a4`; workflow run `47865237543`; artifact `16079068690`.

### XLP
- Price data from canonical Parquet/Yahoo: 7,030 rows, 1998-12-22–2026-12-03; 4,911 expected XNYS sessions in the aligned portfolio window; no missing bars in audited window.
- State Street official API response and official historical distribution workbook each contain 111 rows; dates and total amounts match across all 111; all ex-dates match Yahoo event dates.
- One amount conflict remains: 2009-12-18 official SSGA $0.171410 versus Yahoo $0.249. Use official issuer amount in the cashflow ledger and retain the anomaly; do not silently overwrite. None of the tested rotation portfolios held XLP on that date.
- Commit `fc436261a79c22d6ef757ef68b6e0a167013f0d2`; run `47878229880`; artifact `16084574572`; SHA-256 `294696975b075e8678c6ed40884a548e4963a7d1fefc07dcf16287394053a743`.

### BIL (historical/side research; not active Model A allocation)
- Yahoo split-adjusted, dividend-excluded daily OHLC: 2007-05-30–2026-12-04, 4,912 rows. Portfolio common calendar through 2026-12-03 (4,911 sessions).
- Official SSGA workbook has 234 BIL ex-date rows. BIL reverse split 1-for-2 effective 2017-11-30; double pre-split distribution amounts to align with current-share Yahoo price basis.
- Explicit exception: SSGA workbook lists zero on 2022-03-01, while Yahoo and DivTrkr list $0.022. Reconciled ledger adds $0.022 and flags override; corrected 2022 total $1.235786 across nine payments, consistent with DivTrkr rounded $1.24 / nine payments.
- SSGA records $0.29709 on 2026-12-01, absent from Yahoo dividend action field. Use issuer ledger.
- Marilux BIL adjusted OHLC was a cross-check, not primary execution input. Reconstructed close is within 1.13 bps max absolute error of Yahoo Close; reconstructed open within 6.53 bps. Marilux adjustment convention is not equivalent by definition to explicit cashflow total return.
- Library files: `BIL_day_adj_2007-05-30_2026-12-04.csv`, `BIL_official_SSGA_distribution_ledger_2007-2026.csv`, `BIL_distribution_ledger_reconciled_2026-12-07.csv`, `BIL_reconstructed_price_and_explicit_TR_validation_2026-12-07.csv`, `BIL_reconstruction_validation_manifest_2026-12-07.json`.

## 3. Additional known sources

- Marilux daily ETF pages (already discovered Dec 2; do not rediscover): https://marilux.dev/en/data/SPY/ ; https://marilux.dev/en/data/XLU/ ; https://marilux.dev/en/data/BIL/ . Provider offers adjusted/unadjusted history and distributions. Use as cross-check unless the precise adjustment convention is reconciled.
- State Street historical ETF distributions page: https://www.ssga.com/us/en/individual/resources/documents/etf-dividend-distributions ; workbook: https://www.ssga.com/library-content/products/fund-data/etfs/us/spdr-etf-historical-distributions.xlsx . Direct API and workbook successfully used for XLP and SSGA workbook for BIL.
- BlackRock/iShares official IEF distribution records: use issuer values for IEF cashflows.
- FRED: DGS10 and DGS2 used in descriptive historical rate attribution only; not an active Model A signal.
- CNN Fear & Greed CSV: https://raw.githubusercontent.com/whit3rabbit/fear-greed-data/main/datasets/cnn_fear_greed.csv . Historical diagnostic only; no filter adopted.
- GDELT 2.1 document/GKG archives: https://data.gdeltproject.org/gdeltv2/ and masterfile list https://data.gdeltproject.org/gdeltv2/masterfilelist.txt . Archived sentiment research only; do not resume.
- Point-in-time constituent/breadth inputs: user fork and upstream Parquet/membership files; use exact membership era/provenance and never substitute broad-universe breadth for S&P 500 breadth without labeling it a proxy. Not part of current Model A.

## 4. Resolved and unresolved data / engine problems

### A. Source-dependent close and double split adjustment
- Problem: Yahoo `Close` is already split-adjusted; applying split factors again caused severe false returns (an upstream example showed AAPL off by 56x and phantom basket alpha).
- Workaround: use `source` and corporate-action metadata. Preserve Yahoo's already split-adjusted basis; restate as-traded sources only once. Keep price-only signals distinct from total-return series.

### B. Yahoo adjusted-close restatements
- Problem: Yahoo Adj Close can be silently restated after new dividends, making old results irreproducible.
- Workaround: preserve raw OHLC plus dated corporate-action ledger and immutable input snapshot/hash. The upstream dataset derives its own adjusted series; record the exact data snapshot for every experiment.

### C. Ticker recycling / survivorship bias
- Problem: symbols can be reused after delisting/acquisition; current constituents carried backward create survivorship bias.
- Workaround: use point-in-time membership intervals, recycled-ticker checks, delisted history, and no-trade/exit-gap files. Upstream docs flag 17 recycled tickers and publish `no_trade_days.csv` and `exit_gaps.csv`. Never assume the membership history is equally reliable across all eras; 2019 onward Wikipedia bridge is documented as a caveat.

### D. Look-ahead sizing and benchmark alignment
- Problem: legacy `qbt/engine.py` used same-day close NAV to size orders then filled at same-day open; benchmark could initialize at adjusted close while strategy entered next open.
- Workaround: use next-session open execution with sizing based only on information and opening value available then; align benchmark first entry and valuation dates exactly. Do not quote legacy open-fill results without a corrected engine.

### E. Adjusted-open approximation and ex-dividend entitlement
- Problem: `adjusted_open = raw_open * adjusted_close / raw_close` is an approximation. On ex-date, prior-close holders own the distribution receivable while a new buyer at open does not. Audited max existing-holder opening-value proxy error: SPY 3.46 bps, XLU 5.00 bps, BIL 0.16 bps.
- Workaround: use split-adjusted dividend-excluded raw OHLC for execution/marking, credit official cash distributions to prior-close holders before opening NAV, then reinvest distributions at close on non-rebalance days. Do not silently mix proxy-engine and explicit-cashflow results.

### F. Old monthly engine warm-up and cutoff defects
- Problem: `three_asset_monthly.py` trimmed SPY/XLU history to first common BIL date, losing ten valid 10-month signals; conflated signal cutoff with valuation end; could reset non-positive NAV to starting capital; did not independently prove SPY calendar completeness.
- Workaround: corrected `three_asset_monthly_explicit.py` preserves SPY/XLU pre-BIL warm-up, separates `signal_cutoff_month` and `valuation_end_date`, requires independently supplied expected common-session calendar, fails on missing prices, and raises on non-positive NAV. First valid signal 2007-04-30, executed 2007-05-30; 236 monthly signals through 2026-11-30. Ten synthetic tests passed; synthetic tests validate mechanics only.
- Important scope note: this explicit-cashflow engine was built for the separate SPY/XLU/BIL Candidate A/E experiment. It has not been proven to be the canonical engine for active Leading Candidate A's SPY/XLU ratio + IEF/XLP defensive allocation. Do not claim otherwise or silently substitute it.

### G. Distribution reconciliation exceptions
- BIL: reverse-split rescaling; 2022-03-01 $0.022 override; 2026-12-01 SSGA $0.29709 omitted by Yahoo.
- IEF: 2026-12-01 $0.305785 issuer distribution omitted by Yahoo.
- XLP: 2009-12-18 SSGA $0.171410 vs Yahoo $0.249; official issuer value used, conflict preserved.
- Do not use rounded third-party distribution amounts when issuer records exist. Do not silently overwrite conflicts.

### H. CNN benchmark compounding error
- Problem: a separate buy-and-hold benchmark multiplied two simple returns.
- Correct formula: `(1 + overnight_return) * (1 + intraday_return) - 1`.
- Strategy rows in that CNN diagnostic were reported unaffected; the benchmark row was withdrawn. A corrected completed benchmark artifact was not confirmed in the last record. Do not quote the invalid benchmark or claim a rerun without inspecting a completed workflow artifact.

### I. GDELT archive-format error (archived research only)
- Problem: a prior parser expected 27 fields but read GDELT 1.0 daily compatibility archives with 11 columns, reporting zero records. Those zeros were parser failures, not no data.
- Workaround: corrected to GDELT 2.1 15-minute GKG/document archives, verified against official master-file list MD5, byte size, 27-column schema, and timestamp prefix. Historical audit runs `47919700656` and `47920137502`; current snapshot run `47920813521`; matched-time comparison run `47920955770` was last observed in progress. This entire GDELT arm is now ARCHIVED at user's instruction; preserve the correction but do not poll, extend, or use it for Leading Candidate A.

## 5. Known input / artifact inventory (Library)

Search the Library by exact filename before requesting a re-upload. Known items include:

### Active model / CNN diagnostic
- `RESEARCH_HANDOFF_PROMPT_2026-12-07.md` (current canonical handoff) and `RESEARCH_HANDOFF_PROMPT_2026-12-07_LEGACY.md` (preserved old version).
- `xlu-ratio-momentum-results_2026-12-06.zip` in `/Research/Artifacts/` (7,612,267 bytes; SHA-256 `c17ba0ba537facd9bd73d2e6c98dd9fddaf7ffa2669252b10df1ee1e270eba37`; run `47709090615`; artifact `16012188418`). Direct inspection confirms the active `IEF75_XLP25` row: 5-bps ending $886,913.76 / CAGR 11.5825% / maxDD -17.3093%; 10-bps ending $860,662.70 / CAGR 11.4143% / maxDD -17.3093%. Methodology uses adjusted-close ratio and adjusted-open approximation.
- `FROZEN_A_E_EXPLICIT_PACKAGE_2026-12-07.zip` and `FROZEN_A_E_EXPLICIT_BACKTEST_REPORT_2026-12-07.md` (historical different model; not active A).
- CNN workflow run `47899479198`, artifact `16096117064`; prior local path `/mnt/data/leading-candidate-a-cnn-results.zip` was reported, but Library persistence was not confirmed in the prior record.
- User-shared `sentiment.xls` and related images (archive only; not active A inputs).

### ETF data and cashflow packages
- `BIL_day_adj_2007-05-30_2026-12-04.csv`
- `BIL_official_SSGA_distribution_ledger_2007-2026.csv`
- `BIL_distribution_ledger_reconciled_2026-12-07.csv`
- `BIL_reconstructed_price_and_explicit_TR_validation_2026-12-07.csv`
- `BIL_reconstruction_validation_manifest_2026-12-07.json`
- `SPY_XLU_BIL_explicit_cashflow_inputs_2007-05-30_2026-12-03.csv`
- `SPY_XLU_BIL_explicit_cashflow_manifest_2026-12-07.json`
- `SPY_XLU_BIL_explicit_cashflow_inputs_2007-05-30_2026-12-03.csv`
- `xlu-ratio-momentum-results.zip`
- `IEF_vs_BIL_rotation_research_package_2026-12-07.zip`, `IEF_vs_BIL_rotation_report_2026-12-07.md`, `IEF_vs_BIL_rotation_manifest_2026-12-07.json`
- `SIDE_TEST_B_XLP_RESEARCH_PACKAGE_2026-12-07.zip`, `SIDE_TEST_B_XLP_RESULTS_2026-12-07_REPORT.md`
- `REGIME_CHANGE_ONLY_EXECUTION_PACKAGE_2026-12-07.zip`, `REGIME_CHANGE_ONLY_EXECUTION_REPORT_2026-12-07.md`
- `FLAWED_PROTOCOL_FULL_XLU_CANDIDATE_MATRIX_2026-12-07.csv` and associated report/addendum; historical only.

### Earlier breadth / timing and research files
- `SPY_BIL_backtest_run8_results.zip`
- `sp500-breadth-research-run2.zip`, `sp500-breadth-research-run8.zip`, `sp500_breadth_v21.csv`
- `breadth_weekly_jump_quality_audit.csv`, `breadth_jump_crosscheck.csv`
- `asymmetric_turning_point_events.csv`, `asymmetric_continuous_quintiles.csv`, `asymmetric_episode_turning_point_audit.csv`, `asymmetric_signal_event_summary.csv`
- `three_asset_xlu_engine.zip`, `BACKTEST_PROTOCOL.md`, `EXPLORATORY_SPY_XLU_SHY_SCREEN.md`
- `prepare_spy_bil_data*.py`, `spy_bil_backtest_harness*.py`, `generate_provisional_signals*.py`, `run_benchmark_controls*.py`, `inspect_uploaded_parquet.py`
- `membership_intervals.parquet` and `membership_intervals(1).parquet` were named in prior handoff; verify actual Library presence before relying on them.

The list is a known inventory, not a claim that every artifact is present in every current Library view. Use Library search/list to verify exact file ID, version, and path before materializing. Preserve duplicates if they are distinct source snapshots; identify canonical copies in the project index.

## 6. Additional Library files and user-shared materials to preserve

The Dec 7 Library inventory also surfaced the following research files and user-shared materials. They are historical records, not a new active test queue:

- User-provided handoff/source notes: `Pasted text (1).txt` through `Pasted text (7).txt` (the Dec 7 `Pasted text(7).txt` is the user-provided master handoff that establishes the exact current Leading Candidate A and resolves the model-name collision).
- User-shared sentiment workbook: `sentiment.xls`; archive with the retired GDELT sentiment work, not an active Leading Candidate A input.
- User-shared screenshots/images: `image(1).png` through `image(10).png`, `image(20261207-174137).png`, `image(20261207-183624).png`, `image(20261207-190522).png`, and `download.png`. Retain for historical context; inspect only if a future request specifically depends on their contents.
- `AUDITED_HYBRID_AUTOMATIC_REDEPLOYMENT_2026-12-07.zip` and `REPORT.md` (historical hybrid-exit/deployment study; not active A).
- `SIDE_TEST_B_PRELIMINARY_PACKAGE_2026-12-07.zip`, `SIDE_TEST_B_PRELIMINARY_REPORT_2026-12-07.md`, `SIDE_TEST_B_XLP_RESEARCH_PACKAGE_2026-12-07.zip`, `SIDE_TEST_B_XLP_RESULTS_2026-12-07_REPORT.md`.
- `REGIME_CHANGE_ONLY_EXECUTION_PACKAGE_2026-12-07.zip`, `REGIME_CHANGE_ONLY_EXECUTION_REPORT_2026-12-07.md`.
- `IEF_vs_BIL_rotation_research_package_2026-12-07.zip`, `IEF_vs_BIL_rotation_report_2026-12-07.md`, `IEF_vs_BIL_rotation_manifest_2026-12-07.json`.
- `FLAWED_PROTOCOL_FULL_XLU_CANDIDATE_MATRIX_2026-12-07.csv`, `FLAWED_PROTOCOL_FULL_XLU_CANDIDATE_MATRIX_SUMMARY_2026-12-07.csv`, `FLAWED_PROTOCOL_FULL_XLU_CANDIDATE_MATRIX_REPORT_2026-12-07.md`, `FLAWED_PROTOCOL_RESEARCH_ADDENDUM_2026-12-07.md`, `FLAWED_PROTOCOL_DEFENSIVE_EPISODE_RETURNS_2026-12-07.csv`, `FLAWED_PROTOCOL_DEFENSIVE_EPISODE_FOLLOWUP_2026-12-07.md`.
- Breadth and signal audit data: `sp500_breadth_v21.csv`, `sp500-breadth-research-run2.zip`, `sp500-breadth-research-run8.zip`, `breadth_weekly_jump_quality_audit.csv`, `breadth_jump_crosscheck.csv`, `asymmetric_turning_point_events.csv`, `asymmetric_continuous_quintiles.csv`, `asymmetric_episode_turning_point_audit.csv`, `asymmetric_signal_event_summary.csv`.
- Older execution packages and scripts: `SPY_BIL_backtest_run8_results.zip`, `sp500_backtest_stage_v22.zip`, `three_asset_xlu_engine.zip`, `prepare_spy_bil_data(2).py`, `build_sp500_breadth(2).py`, `generate_provisional_signals.py`, `test_spy_bil_backtest_harness(1).py`, `run_benchmark_controls(1).py`, `spy_bil_backtest_harness(1).py`, `README_spy_bil_backtest_harness(1).md`.
- Older project documentation: `HISTORICAL_DATA_PIPELINE_AUDIT_2026-12-04.md`, `INDICATOR_ROLE_AND_VALIDATION_CHECKPOINT.md`, `MOMENTUM_FAMILY_DEFINITION_AUDIT.md`, `EXPLORATORY_SPY_XLU_SHY_SCREEN.md`, `ENGINE_AUDIT_2026-12-07.md`.

The Library may contain duplicate files in the root, `/Research/`, `/Research/Artifacts/`, and `/Research_Artifacts_2026-12-07/`. Preserve distinct snapshots. When using one, record its exact Library path, file ID, version, byte size, and hash where practical. This is a known inventory from the inspected Library view, not a claim that no other prior uploads exist; search the Library for the subject or exact filename before asking the user to upload anything again.

## 6. QQQ monthly RSI Restore Point (2026-12-07)

- Canonical Parquet contains all required symbols SPY, XLU, QQQ, IEF, and XLP over the test window. No separate Yahoo download was required.
- Corrected workflow run 47927686642, artifact 16108861549, SHA-256 74f8b4149e0fd8d219b4404f19042b481cf94e478f82268aa492e81633844ee5. QQQ series and RSI calculation executed successfully.
- The two-year pre-start data window is used only to initialize the 14-month Wilder RSI. Do not use that pre-start window to initialize the frozen Candidate A SPY/XLU 10-month signal; its in-sample warm-up begins at portfolio start, with first valid signal month-end 2007-11-30.
- The challenger shares the Candidate A adjusted-open proxy limitation: adjusted_open = raw_open * adjusted_close / raw_close. It is not a fully reconciled explicit distribution cashflow ledger. Keep this caveat attached to reported results.
- Corrected paired outputs are included in artifact 16108861549; QQQ RSI Restore Point report in research/QQQ_RSI_RESTORE_POINT_REPORT_2026-12-07.md.


## QQQ issuer distribution retrieval workaround (2026-12-08)

- Invesco's official product page exposes a distribution table with ex-date, record date, pay date, $/share, and distribution character. The page has a "View since inception" control; browser-rendered text showed recent rows but not the complete dynamic history.
- A public open-source connector documents Invesco's keyless JSON API host `https://dng-api.invesco.com`: `/product/search` resolves ticker to CUSIP; the per-fund endpoint is `/cache/v1/accounts/en_US/shareclasses/{CUSIP}/distribution?idType=cusip&productType=ETF&loadType=initial`. Its parser identifies `distributions[]` with `exDate`, `recordDate`, `payDate`, `distributionAmountPerUnit`, `ordinaryIncomeDistribution`, `shortTermCapitalGainsDistribution`, `longTermCapitalGainsDistribution`, and `returnOfCapitalDistribution` fields. This is a documented third-party connector implementation of Invesco's public API, not an issuer API specification.
- Added a no-secret GitHub Actions extraction workflow and script to capture the raw JSON, normalized per-share CSV, date/duplicate/null checks, and hashes. The workflow is manual-dispatch only and remains unrun. Do not treat the source as verified until the artifact is retrieved and checked against Invesco's published page and an independent history.
- Files: `research/qqq_invesco_distribution_audit.py`; `.github/workflows/qqq_invesco_distribution_audit.yml`. Commits `85f0ad756179bc2663c184a140b019850dd016b6` and `29c8c85fb182b924e701fc2bfbc0a4af83d192db`.


## QQQ Invesco API request failure and correction (2026-12-08)

- Two manual workflow attempts failed at the Invesco product catalog request: run `48075758477` and run `48075798753`. Both returned HTTP 406 before any distribution endpoint call; no output artifact exists.
- Root cause: Invesco edge WAF requires a non-browser identifying User-Agent and `Referer: https://www.invesco.com/`; a spoofed Chrome UA is rejected. The CDN can cache 406 responses by exact URL. This behavior and workaround are documented in Query.Farm's independently maintained connector client (`src/client.ts`).
- Script corrected to use identifying UA + Referer + Accept, rotate query parameter order after 406, and retry transient 5xx. Commit `74acd55b2cf3040c857dcc138a63d234bae6f917`.
- Awaiting a new manual dispatch. No QQQ ledger retrieved yet.


## QQQ Invesco issuer distribution ledger retrieved (2026-12-08)

- Corrected manual workflow succeeded twice: run #3 48076265340 and run #4 48076306870. Run #4 artifact 16173488564 (qqq-invesco-official-distribution-audit), SHA-256 069c6f0e91068810da42e14b862b8e0d2da684f12af34d24f2ee6104348900bc.
- The Invesco public catalog resolved QQQ to CUSIP 46090E103; issuer distribution endpoint returned 89 rows, 2003-12-24 through 2026-09-21. 89 unique ex-dates, sorted chronologically; no missing ex-dates, amounts, record dates, or pay dates.
- Normalized CSV SHA-256: c10b971789727aba9001831e3c053b16d6b6b7d4811574226914a6cad69cfd05. Raw issuer JSON SHA-256: 25807607a7def041ee754a1ba9bce47cad78197213ad115095226712cd9a9ea7. Manifest SHA-256: fd41ba12ad247a6c0bb68464c3c1ac5233d794a31a4d135bf21d2679c08c4132.
- Preserve issuer values as USD/share; do not adjust or transform distribution amounts. One tax-character anomaly requires reconciliation: 2023-12-27 $0.21584 total distribution has ordinary income 0 and blank capital-gain/return-of-capital classifications. Do not infer a category; the total amount remains the issuer-reported distribution.
- Files preserved in Library /Investment_Research/: QQQ_Invesco_official_distributions.csv, QQQ_Invesco_distribution_manifest.json, QQQ_Invesco_raw_distribution_response.json, and qqq-invesco-official-distribution-audit.zip.
- Earlier HTTP 406 failures (48075758477, 48075798753) remain documented as resolved by identifying User-Agent + Invesco Referer + query rotation. Corrected script commit 74acd55b2cf3040c857dcc138a63d234bae6f917.

## SPY State Street issuer endpoint probe (2026-12-08)

- State Street's public historical-distributions endpoint identified from the independent SPDR data updater: https://www.ssga.com/bin/v1/ssmp/fund/dividend-distribution?country=us&language=en&role=intermediary&product=etfs&ticker=SPY.
- Added schema-preserving probe script research/spy_ssga_distribution_probe.py and manual workflow .github/workflows/spy_ssga_distribution_probe.yml. Script commit 345bb9398f0f84712b13eef070e29d9422452004; workflow commit 1897cd8e6d8584b7b343ad09c6d0b85f970950ea.
- Pending user dispatch. It saves the raw response and schema manifest without normalizing or assuming field names. Do not treat SPY issuer distributions as retrieved until a successful run and artifact inspection.


## SPY State Street issuer distribution ledger retrieved (2026-12-08)

- Manual schema probe succeeded: run 48077013864, artifact 16174812522 (spy-ssga-distribution-schema-probe), artifact ZIP SHA-256 0e9f6d8e4688ceb9cab7f22e97f7a159348e8b6467390eaebcf2e2dc5d18ef63.
- Endpoint returned HTTP 200 and 136 rows, newest-first, with fields exDate, recordDate, dividend, payableDate, shortTeamCapital, longTeamCapital. The first row is 2026-09-18; oldest event is 1993-03-19.
- Normalized to 136 unique ex-dates, sorted oldest-first, no missing dates/amounts, no duplicate dates, no nonpositive amounts. Issuer dividend values preserved to six decimals as USD/share; capital gain fields retained separately and not added to dividend amount.
- Raw issuer response SHA-256 885ef8f37a93f79e21f1c752126981787ceb62c9c161bfff2bbdb45d34323051. Normalized CSV SHA-256 4f273344ea5f183ce460f934e1a3afa6c072a02dfb7f61e2d4e219e8509e4c94. Probe manifest SHA-256 26647540375f979472fa93ebb8023098b5d035f5b400aeb7d99033b96278a9f9.
- CSV, raw response, manifest, and probe ZIP preserved in Library /Investment_Research/.
- Added reproducible full-ledger retrieval/normalization script research/spy_ssga_official_distribution_audit.py (commit 93df8627800ff78c364f833a4095b3bb816b7d29) and manual workflow .github/workflows/spy_ssga_official_distribution_audit.yml (commit 4ff0337053c633632a1e45921212c5edba69c708). This new workflow has not yet been dispatched; the ledger currently derives from the successful raw schema-probe artifact.
- Required next step: compare the issuer ledger to canonical Parquet SPY dividend events and independently reconcile the 1995+ test window before explicit-cashflow backtesting.


## Combined SPY/QQQ issuer-to-Parquet reconciliation workflow (2026-12-08)

- Added research/spy_qqq_issuer_parquet_reconciliation.py (commit ec0bb4bd34a9d0c809443097ba1193cc5171d56a) and manual workflow .github/workflows/spy_qqq_issuer_parquet_reconciliation.yml (commit 9fee9013c9827e39396f147655f8111ac86c92ce).
- Workflow reruns both issuer-ledger retrievals, downloads the canonical Parquet release via GitHub-hosted runner, extracts SPY/QQQ dividend and split action rows with DuckDB, and writes per-ticker event/date/amount comparisons plus split metadata and input hash. It does not run a portfolio backtest.
- **Pending manual dispatch.** Run https://github.com/kschuyler64-web/sp500-data/actions/workflows/spy_qqq_issuer_parquet_reconciliation.yml and inspect the artifact before using either ledger in explicit cashflow testing. Amount differences are diagnostic only; do not auto-correct or assume split basis.


## 2026-12-08 — Absolute trend filter challenger execution record

- Reused canonical Parquet release and GitHub Actions + DuckDB hosted-runner workaround; no local Parquet installation attempted.
- Script: `research/absolute_trend_filter_challenger.py`; workflow: `.github/workflows/absolute_trend_filter_challenger.yml`.
- Run `48083613241` completed successfully; artifact `16178845638`, 602,501 bytes, SHA-256 `c367888683616cf0cfa85d26041ba2dbee1fc9f1c316f414d422a9971a23bb14`.
- Canonical source URL: `https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet`. Required symbols SPY, XLU, QQQ, IEF, XLP. All five passed exact XNYS session equality for 5,012 portfolio sessions (2007-01-03–2026-12-03); duplicate date/ticker, null/nonpositive price, and required ticker checks passed.
- Execution uses the established adjusted-open proxy, raw open × adjusted close / raw close. This remains a proxy, not issuer cashflow-based total-return accounting. Do not treat this experiment as the outstanding explicit-distribution audit.
- Output hashes are recorded in `research/CHALLENGER_4_ABSOLUTE_TREND_FILTER_REPORT_2026-12-08.md` and artifact `output_hashes.json`.


## 2026-12-08 — Point-in-time breadth source refresh and reproducibility

- The prior stored breadth dataset from 2026-12-05 was generated with prices Parquet SHA-256 6ef9671e9fed082d9614ffb83fe8696e3b1ce4229b4eeeeeccbba76708a7142e and membership intervals SHA-256 bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa. Its point-in-time membership and breadth coverage were valid, but the price snapshot was no longer the current published release.
- Rebuild using the upstream public release assets in GitHub Actions (hosted runner + DuckDB; do not retry local Parquet reader installation):
  - prices SHA-256: 2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d
  - membership intervals SHA-256: bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa
  - rebuilt breadth CSV SHA-256: fb451988f0b1784f2ff5f1741d31c02903ec600b8fe2f8cd930fda7af5930d1e
- Build uses research/breadth_v21/build_sp500_breadth_v21.py with --membership-mode point-in-time; one primary source per ticker, supplemental patch/splice records merged; duplicate date/ticker and overlapping membership interval checks; SPY session calendar; split-adjusted dividend-excluded technical prices.
- Quality: 5,012 sessions 2007-01-03–2026-12-03; active universe 498–508; minimum 50d coverage 98.80%, 200d coverage 98.41%; both metric flags pass all sessions. Volume coverage only 84.14%, so do not use historical volume breadth as a complete series without a separate validated source/coverage solution.
- Workflow run 48106082874, artifact 16189120206, artifact ZIP SHA-256 06d8c94e6759b1b06dbd16338fcc7e4c26b2b0e4d6a1b5057a5c31b7fc77daf9. Preserve exact hashes and artifact ID.


## 2026-12-08 — VIX source reconciliation and calendar handling

- CBOE official daily VIX history used as primary source; FRED VIXCLS used as independent cross-check. 9,332 overlapping observations matched exactly (maximum absolute difference 0.0; no values differed by >0.01).
- CBOE history contains 34 observations after the 2005 indicator warmup on dates absent from the canonical SPY calendar (mostly US equity holidays). Do not treat these as SPY trading sessions or create weekly bars from them. Filter CBOE history to actual SPY Parquet dates before computing weekly VIX.
- exchange_calendars XNYS calendar in the runner starts 2006-12-08, insufficient for the full pre-2007 weekly-indicator warmup. Use actual SPY Parquet dates for the 2005+ warmup calendar, then independently validate the 2007-2026 test window against exchange_calendars.
- GitHub Actions gh release download hit unauthenticated GitHub API rate limit (HTTP 403). Use direct public release URL with curl -fL: https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet.
- VIX input hashes: CBOE ed206c6bbe61fbb2fb21c634110d6da2914536db1855611ca3ffb1f08f44402a; FRED 03fa53d5fd67a71b5da09d9d00ad3168bbdb7c3cf75ca0ab7c02d1a2a96db3f4. Canonical price hash 2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d.
- Successful workflow run 48108330552; artifact 16189036801; ZIP SHA-256 631a0f7cbe9641fe5b88c213b266097fcb4fd21f715bb8f882a17a6ccf1a517a.



## 2026-12-08 — CNN/BIL overlay data path and successful workarounds

- CNN daily history source: https://raw.githubusercontent.com/whit3rabbit/fear-greed-data/main/datasets/cnn_fear_greed.csv; exact test-window SHA-256 6a62024e6d3b699ad8caf3934794d3fb8a234dd711b01ff83e5f80a51b3bc937. Test period is limited to 2021-02-01–2026-12-03 because the preserved series begins 2021-02-01. The source contained a duplicated latest-date row on 2026-12-08, outside the fixed test cutoff; successful parser filters to the test window before enforcing unique dates. Do not broaden test cutoff without rechecking duplicates.
- The canonical S&P constituent Parquet does not contain BIL. Do not expect a BIL ticker in that file. Reuse the user's /BIL_day_adj_2007-05-30_2026-12-04.csv and /Research_Artifacts_2026-12-07/BIL_official_SSGA_distribution_ledger_2007-2026.csv. Test slices preserved in GitHub data/research_inputs/BIL_daily_raw_2021-02-01_2026-12-03.csv and data/research_inputs/BIL_official_distributions_2021-2026.csv.
- BIL daily slice SHA-256 94950d1016b8d74ba1de2445ee95077825930539d36945fa17442b5bf6646663; official distribution slice SHA-256 b98446de5d10b97a2f819953e3f1d10d77c9d97d6a3e84fd977aa071a22022ab. BIL test dates were checked against all 1,468 XNYS sessions. BIL distributions credited to prior-close holders on ex-date before open; intraday BIL return uses raw open-to-close.
- Files extraction note: the Library parser surfaced a worksheet metadata line before the BIL distribution CSV header. When creating the filtered CSV slice, replace that metadata line with the explicit original header: index,FUND NAME,TICKER,CUSIP,EX-DATE,RECORD DATE,PAYABLE DATE,DIVIDEND ($),SHORT TERM CAPITAL GAIN ($),LONG TERM CAPITAL GAIN ($),FREQUENCY,total_cash_distribution_raw. Without this, pandas will not find EX-DATE.
- Successful overlay run: 48116845176; artifact 16193343180; ZIP SHA-256 5f946977f841e4f10d0dccb7280fb6ca49b9588a0f56090f934a072fbc83f3fa. Failed preliminary runs due missing BIL in Parquet, metadata/header issue, and duplicate CNN row are superseded; use only successful run above.

## 2026-12-08 — CNN historical archive and full-history BIL path


- User directed that the oldest available historical Fear & Greed dataset be selected and used, accepting that the older gauge readings are sufficiently useful for this broad threshold-based overlay. Selected the combined `whit3rabbit/fear-greed-data/fear-greed.csv`, earliest observation 2011-01-03. Its README states that 2011-01-03–2021-01-29 is a frozen archive derived from HackingtheMarkets and OpenStockAlert, while 2021-02-01 onward comes from the direct CNN endpoint. Pre-2021 values are therefore archived/reconstructed readings, not direct CNN endpoint records.
- Extended the same four-candidate 10% BIL overlay diagnostic to 2011-01-03–2026-12-03: 4,004 XNYS valuation sessions / 4,003 return observations; $100,000 initial capital; 5 bps per traded side.
- Used the same thresholds: Extreme Greed >=75 exits; Neutral 45–55 inclusive re-enters. The archived implementation funds a 10%-of-NAV BIL sleeve pro-rata across the current candidate allocation. This is not yet a literal 10% trim of one selected leading holding; preserve this distinction and clarify before any such corrected rerun.
- BIL full-history data path: Yahoo Finance daily OHLC with `auto_adjust=False` (split-adjusted, dividend-excluded OHLC) plus the user's reconciled SSGA distribution ledger `data/research_inputs/BIL_distribution_ledger_reconciled_2007-2026.csv`, which includes share-basis conversion and the 2022-03-01 override. The ledger was committed at `db3bad30a5e58cea868745ade096f1bd68f08da3`.
- Results: Candidate A base $586,742.30 / 11.7594% CAGR / -17.3093% max DD; overlay $568,172.34 / 11.5338% / same max DD. Challenger 1 base $652,724.56 / 12.5103% / -19.0680%; overlay $630,312.63 / 12.2636% / same DD. Challenger 2 base $622,758.03 / 12.1785% / -17.1934%; overlay $602,071.48 / 11.9407% / same DD. Challenger 3 base $605,431.97 / 11.9798% / -16.5447%; overlay $585,761.66 / 11.7477% / same DD.
- The overlay reduced ending wealth by 3.16%–3.43%, reduced CAGR by 0.226–0.247 pp, did not improve max drawdown, modestly reduced volatility, and slightly reduced Sharpe for all four candidates. Thirty exits and thirty re-entries per candidate; BIL sleeve active for 876 sessions (21.88%). Decision: exclude this pro-rata overlay in tested form; no threshold optimization or persistence additions.
- The full-history run's 2021-02 onward matched-base results reproduce the earlier base candidate results. Overlay values differ from the old 2021-only artifact because the BIL price source/accounting was upgraded to split-adjusted Yahoo OHLC plus reconciled SSGA distributions; do not treat the old and new overlay wealth values as identical-input comparisons.
- Report: `research/CNN_EXTREME_GREED_10PCT_BIL_OVERLAY_FOUR_CANDIDATES_2011_FORWARD_REPORT_2026-12-08.md`. Workflow run 48123863215; artifact 16197021982; artifact ZIP SHA-256 `c9014d0e7fdced41f824bb8d51c80791d39f8bb0a1c5bd3c11882339c4de6af3`; expires 2027-03-08. Workflow commit `43c81298edc2a64db58f9c1e66cd1e117ee2420a`; script calculation commit `51e0f4c96701594812446c91ab7caa9c0cd5fba6`; methodology caveat clarification commit `a1aeb8978cae2a8b0f97447a05a82c0446a60393`.
- Input SHA-256s: combined Fear & Greed `ec603e64311dfd57bfc1e9bbe52caa146cd61d7fdeadb59b37ecdf01c3d8e76e`; canonical Parquet `2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`; BIL Yahoo OHLC `1f1103f8ee5ce913cc63ab502a72d434d033eb0c10787ce3983155ac28400746`; reconciled BIL distributions `a630442ac2452eed9a822298f4926b2487d89752714d8a77e7d353109c420d6a`.


## 2026-12-08 — SPY buy-and-hold benchmark cost correction

- Reused the Library input `SPY_XLU_BIL_explicit_cashflow_inputs_2007-05-30_2026-12-03.csv`, SHA-256 `c64466137eb696f2f71547bf3bf07b04a274b52db19340ff0ca88ef96da5d3b9`. SPY rows provide split-adjusted, dividend-excluded OHLC plus Yahoo action-field distributions for all 5,012 XNYS sessions from 2007-01-03 through 2026-12-03.
- Reproduced the original no-cost SPY buy-and-hold ending value of $749,938.50 using close-to-close total return `(close_t + dividend_t) / prior_close - 1`, with the initial valuation at the 2007-01-03 close. Applied one 5-bps buy-side fee at inception ($50 on $100,000); no terminal sale fee because the portfolio is marked to market. Corrected ending wealth $749,563.53; CAGR 10.6437%; maximum DD -55.2014%.
- The candidate daily equity curves were not recalculated; they were read from four-candidate artifact run 48073029405 / artifact 16173965560 (ZIP SHA-256 `c116d5b11ad01f18412288dd22c02b37d38bdd62709a0c602371d9ca1a303fb2`). Candidate paths already include 5 bps per traded side on allocation turnover.
- Reproducible script: `research/spy_5bps_cost_correction.py`; outputs: costed SPY daily equity, matched-cost summary, 11 event-window returns, and 11 event-window worst drawdowns. SPY input and candidate daily-equity hashes are recorded in the report.
- Report: `research/SPY_5BPS_COST_CORRECTION_AND_DRAWDOWN_REVIEW_2026-12-08.md`. This is a benchmark correction, not a new strategy test. SPY distributions remain Yahoo action-field data, not an issuer-level audited ledger; candidate accounting remains adjusted-open proxy.
- Library archive: `/Investment_Research/SPY_5BPS_BENCHMARK_CORRECTION_2026-12-08/`. Preserve the CSV outputs and report with the existing candidate artifact.

 
- Initial-entry caveat: the four-candidate engine starts with 100% SPY already held and does not charge a separate setup purchase at the first valuation; this correction applies a 5-bps initial buy fee to SPY buy-and-hold only. For strict initial-entry symmetry, multiply candidate curves by 0.9995 as well (terminal wealth reductions: $443.46 for A, $512.36 for 100% QQQ, $480.19 for 50% QQQ, and $462.31 for 25% QQQ). This scaling leaves percentage drawdowns, event returns, recovery dates, and relative wealth ratios unchanged.


## 5. Independent audit phase 1 — Candidate A + 100% QQQ overlay (2026-12-08)

This audit applies only to frozen Leading Candidate A with the 100% QQQ-when-leading risk-on overlay. Portfolio window 2007-01-03–2026-12-03; 5 bps per traded side for every trade, including initial purchase. No higher-cost sensitivity cases or strategy variations are in scope.

### Issuer distribution reconciliation findings

The first reconciliation uses existing separate source extracts; it is not yet the final immutable five-ETF snapshot.

- **SPY:** State Street SSGA API ledger has 136 rows overall; 79 issuer events fall in the portfolio window. All 79 event dates match Yahoo. One material amount conflict: 2021-12-17 Yahoo $1.633 versus SSGA $1.636431. Preserve both and use the issuer value provisionally.
- **XLU:** State Street historical distribution workbook has 111 rows overall; 79 events fall in the portfolio window. XLU had a 2-for-1 split effective 2025-12-05. The workbook's pre-split per-share amounts must be multiplied by 0.5 to align with the canonical Yahoo OHLC, which is already split-adjusted. After this conversion all 79 dates match; maximum amount difference is $0.000415. Do not apply the split to Yahoo OHLC again.
- **IEF:** iShares/BlackRock ledger has 292 rows overall; 239 issuer events fall in the portfolio window. Yahoo has 238; the missing event is 2026-12-01, $0.305785. Use issuer value.
- **XLP:** State Street historical distribution workbook has 111 rows overall; 79 events fall in the portfolio window. All 79 dates match. Preserve the 2009-12-18 amount conflict: SSGA $0.171410 versus Yahoo $0.249; use the issuer value provisionally.
- **QQQ:** Invesco official ledger has 89 rows overall; 81 events fall in the portfolio window (2007-03-16 through 2026-09-21). The ledger has no duplicate ex-dates or missing amounts. A preserved canonical Yahoo QQQ price/action extract and split-basis reconciliation are still required.

Audit outputs:
- `research/audit/phase1_distribution_reconciliation_summary.csv`
- `research/audit/phase1_issuer_vs_yahoo_distribution_reconciliation.csv`
- `research/audit/phase1_manifest.json`

### Existing execution-engine limitations confirmed

The QQQ sizing diagnostic code uses `adjusted_open = raw_open * adjusted_close / raw_close`, not an explicit position-level execution/cashflow ledger. It starts with 100% SPY but does not charge the initial 5-bps purchase; the first daily return is hard-coded to zero. Its `one_way_turnover` field is the sum of absolute weight changes (gross buys plus sells); true one-way turnover is half that figure. The daily output has no shares, cash, receivables, transaction-level trade ledger, or separate fee ledger. The output also contains a partial December 2026 monthly signal label even though prices end December 3.

Do not treat the old performance run as audit-passed. Replace the proxy engine with a position-level explicit-cashflow engine, charge the initial trade, preserve a full input snapshot and ledger, and independently reconstruct all results before making an audited performance claim.


## 6. Independent audit Phase 1B — pinned five-ETF source snapshot (2026-12-08)

### Canonical price snapshot

- Source URL: `https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet`
- Source Parquet SHA-256: `2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`
- Source bytes: 236,489,492; ETag `"0x8DF5504173FCC6A"`; Last-Modified `Tue, 08 Dec 2026 08:20:16 GMT`
- Retrieved: 2026-12-08 18:35:04 UTC.
- GitHub Actions run `48131883038`; artifact `16199848517`; ZIP SHA-256 `0701801bf819f9ed65e4d48d58e16df8a2a2db891ca7f55f14bbee71ba4afffc`.
- Extracted five-ETF OHLC/action CSV: 35,199 rows; 4,857,148 bytes; SHA-256 `96b28d03acfbf0f5044a2de74bc938965b7825c0c15f8dce345c8a8984585bd9`.
- All five ETFs have 5,012 expected XNYS sessions in 2007-01-03–2026-12-03, with no missing or extra sessions. The OHLC source is already split-adjusted and dividend-excluded; split factors must not be applied to these prices again.
- QQQ split: 2-for-1 on 2000-03-20, before the portfolio window and before the first Invesco ledger event.
- XLU split: 2-for-1 on 2025-12-05; multiply pre-split issuer distributions by 0.5 to align with the already split-adjusted OHLC price basis.

### Distribution and total-return exceptions

- SPY: 79 issuer / 79 Yahoo events, all dates match. 2021-12-17 amount: SSGA $1.636431 vs Yahoo $1.633.
- QQQ: 81 issuer / 82 Yahoo events; 80 dates match. Invesco-only 2020-09-21 $0.38824; Yahoo-only 2010-06-25 $0.089 (likely duplicate of 2010-06-18 issuer $0.08930); Yahoo-only 2011-12-27 $0.049 (third-party corroboration, issuer confirmation pending). 2009-12-18: Invesco $0.07760 vs Yahoo $0.073.
- IEF: 239 issuer / 238 Yahoo events; Yahoo omits 2026-12-01 $0.305785.
- XLU: 79 / 79 dates match after applying the pre-2025-12-05 0.5 share-basis factor; maximum amount difference $0.000415.
- XLP: 79 / 79 dates match; 2009-12-18 SSGA $0.171410 vs Yahoo $0.249.

Using official distributions, maximum daily total-return differences versus Yahoo adjusted-close returns in the portfolio window are QQQ 19.63 bps, IEF 33.37 bps, and XLP 29.24 bps. These differences are material enough that the final indicator and portfolio series must be reconstructed from reconciled issuer distributions rather than blindly using Yahoo adjusted close.

### Audit implementation caution

The downloaded OHLC is on a split-adjusted, dividend-excluded share basis. It is suitable for an internally consistent historical share ledger if all issuer distribution amounts are converted to the same basis. It is not the original unadjusted as-traded share denomination; document that normalized basis explicitly. The extracted CSV is currently held in a 90-day GitHub Actions artifact; archive it permanently before relying on it as a long-term research input.


### QQQ special-distribution follow-up — 2026-12-08

The earlier characterization of the 2010-06-25 QQQ $0.089 event as a likely duplicate is withdrawn. Multiple independent histories list both 2010-06-18 ($0.0893) and 2010-06-25 ($0.089) as distinct events; DRIPCalc reports a 2010-06-30 payment for the latter. Multiple independent histories also list 2011-12-27 ($0.049), with DRIPCalc reporting 2011-12-29 payment. These are provisionally corroborated events omitted by the current Invesco API ledger, not assumed duplicates. Keep them as separate, explicitly sourced events pending official issuer/SEC confirmation. References: Finabase QQQ dividend history; DRIPCalc QQQ distributions; StocksPriceHistory QQQ event history. No final cashflow ledger has yet been adopted.


## 2026-12-08 — Audit accounting policy and synthetic primitive tests

- Added `research/audit/EXPLICIT_CASHFLOW_ACCOUNTING_POLICY.md`. It specifies actual-price execution reconstruction from split-adjusted source OHLC, 5-bps costs on every buy/sell including initial entry, ex-date receivables based on prior-close shares, payable-date cash receipt and reinvestment at close into the current target allocation with a 5-bps purchase cost, fractional shares, and daily NAV reconciliation.
- Important split correction: canonical source OHLC is split-adjusted. For actual as-traded XLU execution prices, multiply pre-2025-12-05 OHLC by 2; double actual XLU share count on the 2-for-1 split date. Keep split-adjusted signal series and reconstructed as-traded execution series separate.
- The frozen signal convention remains unchanged: Candidate A's 10-month ratio lookback begins in-sample at Jan 2007; first valid signal 2007-11-30, executed 2007-12-03. Original two-year RSI warm-up is preserved; full-history RSI is diagnostic only.
- Added `research/audit/audit_accounting_core.py` and `test_audit_accounting_core.py`. Eight synthetic primitive tests passed in GitHub Actions run `48133494584` (commit `44a9182662d2452f5e63a51a17f8545eec9c6965`). These tests validate isolated primitives, not the full daily historical engine.
- QQQ 2010-06-25 $0.089 and 2011-12-27 $0.049 are independently corroborated by Yahoo, Finabase, DRIPCalc, and StocksPriceHistory; treat them as distinct provisional distributions, not duplicates. Added a 83-event provisional reconciled QQQ ledger (81 Invesco API rows + 2 secondary-corroborated rows), SHA-256 `667a6e393ee8ddf5ffe77d52e5507d6acddab0851cf91cbfff241c7b64f2502e`. Direct issuer/SEC confirmation remains open.
- Including these two provisional events reduces the QQQ daily total-return vs Yahoo adjusted-close maximum mismatch from 19.63 bps to 14.55 bps, now on 2020-09-21 because the Invesco $0.38824 event is missing from Yahoo's action field.
- The full explicit-cashflow daily engine and its end-to-end tests remain to be built. Do not report audited portfolio performance yet.


## 7. Phase 2A — Rule A explicit-cashflow audit run (2026-12-08)

### User-approved rebalancing convention

Rule A: rebalance only when the model's discrete allocation state changes. The states are 100% SPY, 100% QQQ, and 75% IEF / 25% XLP. Same-state month-end signals do not resize positions; weights drift naturally. Distribution cash is reinvested at close into the current state's target holdings and does not reset existing holdings. 5 bps applies to every buy and sell, including initial purchase and reinvestment.

### Reproducibility

- Workflow run `48135891025`; artifact `16202026866`; ZIP SHA-256 `d402276dbffb5623bf041b0064655d25be545a0b6db184f5b186f8b81d1ce72e`.
- Signal reproduction: 239 completed months; 0 base-signal mismatches; 0 QQQ-lead mismatches; max RSI difference SPY 0.0009392 / QQQ 0.1688423; no partial December 2026 signal.
- Portfolio period 2007-01-03–2026-12-03, 5,012 sessions, $100,000 initial, 5 bps per traded side.
- Mechanical NAV bridge max residual $0.0000000002; zero rows > $0.000001. Trade-ledger fee sums reconcile to summary fees within about $0.00000000003. Terminal receivables zero.

### Preliminary results

| Measure | Candidate A control | Candidate A + 100% QQQ |
|---|---:|---:|
| Ending value | $857,791.36 | $993,160.75 |
| CAGR | 11.3956% | 12.2182% |
| Maximum drawdown | -17.3169% | -19.2323% |
| Annualized volatility | 12.2568% | 14.1697% |
| Sharpe, rf=0 | 0.9462 | 0.8883 |
| State changes | 30 | 43 |
| Fees | $10,822.22 | $19,461.81 |

The overlay ended $135,369.39 (15.78%) above the control, but had a deeper maximum drawdown, higher volatility, and lower Sharpe. This is a preliminary result, not audit sign-off.

### Known remaining issues

- QQQ 2010-06-25 $0.089 and 2011-12-27 $0.049 are separately corroborated by multiple secondary histories and included as provisional events; direct Invesco/SEC confirmation remains open.
- QQQ 2020-09-21 $0.38824 issuer event absent from Yahoo action field is included from Invesco.
- SPY 2021-12-17, XLP 2009-12-18 amount discrepancies and IEF 2026-12-01 Yahoo omission are handled using issuer records, with both source values preserved.
- Complete an independent performance reconstruction and end-to-end test where a distribution payable date coincides with a state-transition execution date.
- Final audit sign-off remains pending.


## 2026-12-08 — Independent audit Phase 2: explicit-cashflow engine and preliminary results

### Scope and constraints
- Audit only frozen Leading Candidate A with the 100% QQQ-when-leading overlay, plus unchanged Candidate A as the paired control.
- All trades use 5 bps per side, including initial purchase and payable-date dividend reinvestment purchases. No higher-cost sensitivity tests.
- Do not develop alternate models, add indicators, optimize parameters, or change the frozen testing protocol.
- The QQQ overlay remains an audit subject/preferred challenger; no formal strategy adoption decision is made by this audit entry.

### Frozen model rules
- Candidate A monthly SPY/XLU total-return ratio versus 10 completed months earlier; ratio strictly higher = risk-on; otherwise 75% IEF / 25% XLP.
- In risk-on state, 14-month monthly Wilder RSI: QQQ strictly greater than SPY = 100% QQQ; otherwise 100% SPY.
- Signals use completed month-end data and execute at next XNYS open.
- In-sample base lookback begins January 2007; first valid signal 2007-11-30, first execution 2007-12-03.
- Original two-year RSI warm-up preserved; full-history RSI only a diagnostic.
- Trade only on allocation state changes. Do not rebalance price drift when the target state is unchanged.

### Data and accounting foundation
- Pinned source Parquet SHA-256: `2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`.
- Pinned extracted five-ETF CSV SHA-256: `96b28d03acfbf0f5044a2de74bc938965b7825c0c15f8dce345c8a8984585bd9`; 35,199 rows, all 5,012 XNYS portfolio sessions present for every ETF.
- Normalized five-ETF distribution ledger: `research/audit/official_distributions_normalized.csv`, SHA-256 `5dd44cf016568388f7e28a2475975a7f01f6c39ebc800ca46484795be6e3cb50`.
- QQQ provisional distribution ledger: 91 rows total, 83 in portfolio period, 8 in the two-year RSI warm-up; SHA-256 `22c1f2933c8f6e6a61181ddff6ca274a8ba666da0ccd7d19e84a35d99d578828`.
- Source OHLC is split-adjusted. Reconstruct XLU pre-2025-12-05 as-traded OHLC by multiplying by 2; double share count on the 2-for-1 split date. Keep signal and execution price bases separate.
- Position-level ledger: initial 100% SPY at 2007-01-03 open; 5-bps initial fee; prior-close share distribution entitlement; payable-date cash; reinvest at close into current target allocation with 5-bps purchase fee; fractional shares; cash/receivables earn zero interest.
- Full policy: `research/audit/EXPLICIT_CASHFLOW_ACCOUNTING_POLICY.md`.

### Signal reproduction results
- 239 overlapping completed months, Jan 2007–Nov 2026.
- Candidate A base-signal mismatches versus archived exploratory signal export: 0.
- QQQ-lead decision mismatches: 0.
- Maximum RSI numeric difference: SPY 0.00094 points; QQQ 0.16884 points.
- No partial December 2026 signal emitted.
- The initial prototype that rebalanced every month despite unchanged state was rejected. The accepted engine is transition-only, matching the archived implementation and the Rule A state-transition integration test.

### Preliminary transition-only engine results
| Measure | Candidate A control | Candidate A + 100% QQQ overlay |
|---|---:|---:|
| Ending value | $857,791.36 | $993,160.75 |
| CAGR | 11.3956% | 12.2182% |
| Maximum drawdown | -17.3169% | -19.2323% |
| Annualized volatility | 12.0385% | 13.7574% |
| Sharpe, zero risk-free | 0.9462 | 0.8883 |
| Total fees | $10,822.22 | $19,461.81 |
| Allocation state changes | 30 | 43 |
| Average QQQ weight | 0.00% | 41.15% |

- Overlay terminal wealth is $135,369.39 higher (+15.78%) and CAGR is 0.823 percentage points higher, but maximum drawdown is 1.915 percentage points deeper and Sharpe is lower.
- Candidate A maximum DD: 2011-04-29 to 2011-08-08; recovery 2012-08-06.
- QQQ overlay maximum DD: 2021-12-27 to 2022-10-20; recovery 2023-12-08.
- The 11 frozen event-window returns are in `event_window_returns.csv`.

### Audit status
- Daily NAV bridge max absolute residual < $3e-10; zero rows exceed $1e-6.
- Eight synthetic accounting primitive tests and one Rule A state-transition integration test pass locally.
- Full GitHub Actions audit workflow now pins the source Parquet hash, extracts the data, fetches the archived signal reference, runs the engine, and verifies signal decisions, no partial month, initial cost, state-transition-only trading, 22 event-window rows, and NAV bridge residuals.
- The preliminary results are not final audit sign-off. Outstanding: successful reproduction of the latest exact run in GitHub Actions, official/SEC confirmation or explicit exception approval for the two provisional QQQ special distributions, a genuinely independent second implementation, fuller end-to-end synthetic tests, and external independent review.
- Do not report the model as independently audited or validated for live investment use.


### 2026-12-08 audit update — full GitHub reproduction passed

- Full workflow run `48136196527` succeeded; artifact `16203205115`; ZIP SHA-256 `e61491a11c07c67984e6c92ab81c92911d142352133dd1f525c267bd7513ee88`.
- GitHub Actions independently downloaded the pinned Parquet source, verified its expected SHA-256, extracted all five ETFs, downloaded the archived original signal reference, ran the explicit-cashflow engine, and passed all acceptance checks.
- Local and GitHub outputs match byte-for-byte for daily portfolio ledger, distribution entitlement ledger, event-window returns, monthly signal ledger, summary JSON, and trade/event ledger. The signal reproduction JSON differs only in the literal local-vs-workflow reference path; all numerical results are identical.
- Workflow checks passed: Rule A state-transition integration, 239 completed months, zero base and QQQ-lead signal mismatches, no partial December signal, $49.975 initial fee, 30/43 transition-only allocation changes, 22 fixed event-window rows, and daily NAV bridge residual under $1e-6.
- Remaining audit gates are now only: official/SEC confirmation or explicit exception approval for QQQ 2010-06-25 and 2011-12-27 special distributions; a genuinely independent second implementation; fuller end-to-end synthetic tests; and external independent review.


## 2026-12-08 — Rule A end-to-end distribution timing test passed

- Added a second integration test to `research/audit/test_rule_a_state_transition.py`.
- The test places an SPY ex-date before a model state change and sets the distribution payable date equal to the state-transition execution date.
- It verifies that the ex-date receivable is based on prior-close SPY shares; the receivable is excluded from the opening rebalance's spendable NAV; the model sells SPY and enters 75% IEF / 25% XLP at the open; the distribution is settled only at the close; and the paid cash is reinvested into IEF/XLP at the close with a 5-bps fee.
- The two Rule A integration tests passed in GitHub Actions run `48136823980`.
- This closes the end-to-end payable-date/state-transition timing test. Remaining work is independent reconstruction of results and formal disposition of the provisional QQQ special distributions / other source exceptions.


## Final validated artifact pointer (2026-12-08 19:00 UTC)

The final run after adding strategy identifiers to every distribution-entitlement record is GitHub Actions run `48136823980`, artifact `16201103769`, ZIP SHA-256 `c0d9b28900f83052723226d985121a5dcdd04f05bea1b7b93aebc77d7e134eed`. Two Rule A integration tests passed in that workflow. This final artifact supersedes earlier Phase 2A ZIPs and includes the strategy-tagged distribution-entitlement ledger. The summary statistics are unchanged.


### 2026-12-08 — official-only QQQ input correction and full audit workflow passed

- Two QQQ secondary-only claims (2010-06-25 $0.089 and 2011-12-27 $0.049) are now **excluded** from audited signal and cashflow inputs. Neither has a verified Invesco issuer record, record date, or payable date; quarterly totals and issuer-aligned history do not support them as additional distributions. They are preserved in `research/audit/QQQ_secondary_unverified_distribution_exceptions.csv`.
- Current QQQ input uses 89 Invesco issuer events total: 81 in the portfolio period, 6 in the two-year RSI warm-up, and 2 before the warm-up. The normalized five-ETF distribution file has 611 records.
- Official-only local run and GitHub Actions run match byte-for-byte for daily portfolio ledger, trade ledger, distribution entitlement ledger, monthly signal ledger, event-window returns, and summary JSON. Signal-check JSON differs only in the literal local/workflow reference-file path.
- Successful workflow: `48138021515`; artifact `16201888057`; ZIP SHA-256 `f778188c644b1011ae37798ce0e443dd4f7b269dab8b28a3fc0f0f1a0a47dd4b`.
- All workflow tests passed: 8 synthetic accounting primitive tests, 2 Rule A integration tests, pinned source hash, 239 completed-month signal reproduction with zero discrete mismatches, no partial month, 5-bps initial/trade/reinvestment fee checks, transition-only rebalancing, 22 event-window rows, and daily NAV bridge.
- Official-only results: Candidate A control $857,791.36 ending value, 11.3956% CAGR, -17.3169% max drawdown; QQQ overlay $991,100.52, 12.2065% CAGR, -19.2323% max drawdown. The overlay's ending value is 15.54% higher, but max drawdown is 1.915 percentage points deeper and Sharpe is lower.
- Current audit manifest: `research/audit/audit_run_2026-12-08_official_only_manifest.json`. The earlier provisional-input run manifest is marked superseded.
- Remaining gates: genuinely independent second implementation; expanded end-to-end synthetic coverage; external independent review. Do not describe the work as third-party audited.


## 7.1. Phase 2B final official-only audit and second-engine reproduction (2026-12-08)

The user-approved Rule A audit now has a successful official-only full-period run, eight accounting primitive tests and two Rule A integration tests passed, 14 independent ledger-reconstruction checks passed, and a second independent full-period engine reproduced the daily path.

Final workflow `48138440255`; artifact `16203620629`; ZIP SHA-256 `5caf45b9083d2dfd40cf87e06dd54b7fed7192bd3e61e8fe4af49713548ac1ef`.

Final official-only results (2007-01-03–2026-12-03, 5,012 sessions, $100,000 initial, 5 bps per traded side):
- Candidate A control: $857,791.36 ending; 11.3956% CAGR; -17.3169% max DD; 12.2568% volatility; 0.9462 Sharpe; 30 state changes; $10,822.22 fees.
- Candidate A + 100% QQQ overlay: $991,100.52 ending; 12.2065% CAGR; -19.2323% max DD; 14.1699% volatility; 0.8876 Sharpe; 43 state changes; $19,422.35 fees.
- Overlay ends 15.54% higher but has deeper drawdown, higher volatility, and lower Sharpe.

The official normalized distribution ledger includes 87 QQQ events (81 portfolio period, 6 RSI warm-up); the raw Invesco ledger has 89 events, with two pre-warm-up events omitted. The two secondary-only Yahoo/third-party claims (2010-06-25 $0.089 and 2011-12-27 $0.049) are excluded and retained in the exception register. The 2020-09-21 Invesco issuer-only event is included.

An intermediate trade/event ledger had malformed row-level rebalance fee allocations due to a vector/scalar indexing error. The final engine uses the execution-date scalar; the final workflow asserts every actual trade fee equals 5 bps of its own notional. Maximum row-level fee residual is approximately $1.14e-11.

The independent second engine matched all 5,012 daily portfolio states with zero state mismatches; maximum daily equity difference $5.24e-9, daily return difference 5e-11, and daily fee difference 5.82e-11. All 229 valid base-signal months and all 239 QQQ-lead decisions matched.

Final archive: `/Investment_Research/Independent_Audit_2026-12-08/Phase_2B_Final_OfficialOnly/`. No strategy adoption or replacement of Leading Candidate A is authorized; this remains an audit of the combined model only.


### 2026-12-08 — independent second implementation passed

- Added `research/audit/independent_second_implementation.py`, a separately coded signal and position/cashflow engine. It does not import the primary engine; it uses an independent monthly signal path and bisection-based transaction-cost solver.
- Local reconciliation: 239 monthly signals, zero base/QQQ decision or missingness mismatches; 10,024 daily portfolio rows; maximum daily NAV difference $0.0000000091; 1,883 trade rows with zero missing/extra keys; 1,114 distribution entitlement rows with zero missing/extra keys; zero payable-date/payment-session mismatches; 22 event-window rows with zero missing/extra keys.
- Trade-notional max difference $0.0000000087; fee max difference $0.0000000000024; distribution cash amount max difference $0.000000000011; peak-to-trough event return difference < 5e-16.
- Full two-engine GitHub Actions workflow succeeded: run `48139757056`, artifact `16203302133`, ZIP SHA-256 `12f0cc3962b2d4a40070195ef3e01e19e1465812ad9892ac968562b4f052df0f`.
- Workflow ran 8 synthetic accounting primitive tests, 2 Rule A end-to-end integration tests, primary explicit-cashflow engine, independent second engine, and full signal/trade/distribution/NAV/event reconciliation. All passed.
- Current audit report: `research/audit/INDEPENDENT_AUDIT_READINESS_REPORT_2026-12-08.md`. Current run manifest: `research/audit/audit_run_2026-12-08_official_only_manifest.json`.
- Remaining gates: broaden synthetic edge-case coverage; prepare evidence package for external independent reviewer. This is not yet a third-party audit opinion.


## 7.2. Sparse membership event-snapshot correction and official effective-date overrides (2026-12-15)

The membership bridge's `members.parquet` is a sparse **event-snapshot** table, not a daily membership table. The `build_intervals()` routine defines each interval as [start,end), with end equal to the next snapshot date. Do not rebuild these intervals by assuming every trading day is present in `members.parquet`.

Two S&P DJI announcements exposed a recurring source-table problem: the archived change log can record the addition date and deletion date as one row date even when the official effective dates differ by one session.

- BHF: add/continue on 2019-04-02; remove before 2019-04-03 open. Source: S&P DJI March 26, 2019 Dow/Brighthouse release.
- FLR: CTVA added 2019-06-03; FLR removed before 2019-06-04 open. Source: S&P DJI May 28, 2019 Corteva/Fluor release.

Reproducible fix: `research/membership_provenance/build_membership_official_date_fixes_v2.py`, workflow `49552421390`. The script adds the missing ticker to the original event snapshot and inserts the next event snapshot with that ticker removed, then rebuilds intervals using the exact sparse-snapshot semantics. It asserts that only the two intended ticker intervals change. Do not overwrite the original source release.

For downstream true-high/low breadth, paired rebuild workflow `49552608593` uses identical pinned price and recycled-ticker inputs on baseline and corrected membership intervals. Differences are confined to 2019-04-02 and 2019-06-03. Corrected series: `/Investment_Research/sp500_true_new_high_low_corrected_membership_v2_2019.csv`.

The full 155-row event ledger is not yet fully audited; keep all remaining post-2019 events provisional until independently matched to S&P DJI primary sources.


## 7.3. SW/WRK merger price lineage and common-session lookback (2026-12-15)

SW membership begins 2024-07-08 and WRK membership ends 2024-07-08, but the selected SW Yahoo history starts 2008-06-17 even though SEC/company filings say SW ordinary shares first traded on the NYSE July 8, 2024 and there was no earlier U.S. public market. SW Yahoo and WRK Tiingo histories are not interchangeable (182 common dates; adjusted-close correlation 0.763; 91.8% differ by >5%; daily return correlation 0.262). Bloomberg reported S&P's statement that WestRock was the index survivor, but the underlying S&P primary communication has not been located.

At SW's first S&P membership date, 251 prior Yahoo observations span 692 calendar days and 473 SPY sessions. The high/low builder's 251-row window counts available rows, not common-market sessions. For a valid 52-week high/low feature, build a common trading-session calendar and require 251 prior actual sessions with valid prices, or use a validated corporate-action chain (one SW share plus $5 cash per WRK share). Do not directly rename WRK to SW, and do not use prelisting SW history as established NYSE SW history. The true-high/low output and prior validation remain provisional until this is resolved.


## 7.4. Source selection must be recency- and calendar-aware (2026-12-15)

The true-high/low builder's max-row-count source choice can select a stale source. HWM is the confirmed example: selected `kaggle-splice` has 5,206 rows but ends 2016-10-31; Yahoo has 2,543 rows from 2016-11-01 through 2026-12-14. HWM is currently an S&P 500 member. A 251-row rolling window on the stale source can incorrectly satisfy the history count while the current ticker has no recent prices.

A corrected source-coverage audit replicated the builder's exact `high>0 AND low>0` filter and source-selection tie-break. It found one false-eligible current constituent (HWM) on 2026-12-14. An earlier audit omitted the OHLC filter and falsely selected CRSP splice rows for AEE/FE/MCO; that preliminary result is superseded.

SW has a separate source-lineage issue: Yahoo SW begins 2008 but NYSE SW began trading July 8, 2024; the 251 observations before its first S&P membership span 473 SPY sessions. A common market-session calendar is required; `ROWS BETWEEN 251 PRECEDING` is not a 251-session lookback for sparse series.

See `research/true_new_high_low/TRUE_HIGH_LOW_SOURCE_SELECTION_AUDIT_2026-12-15.md`. Do not rely on the current true-high/low output or its incremental diagnostic until source selection considers recency, valid-session coverage, and price-lineage continuity, and lookback eligibility is calculated on a common trading calendar.


## 2026-12-15 — Chicago Fed NFCI research input

- FRED series NFCI provides the Chicago Fed National Financial Conditions Index, weekly ending Friday. Negative readings indicate looser-than-average financial conditions; positive readings indicate tighter-than-average conditions.
- Chicago Fed release convention: Wednesday 8:30 a.m. ET for the prior Friday; Thursday when a Wednesday/earlier-week holiday affects release. For the preliminary early-entry gate screen, use observation date + 6 calendar days as a conservative availability date. Do not use the observation date as if it were available that day.
- Download URL used: https://fred.stlouisfed.org/graph/fredgraph.csv?id=NFCI
- Screen input SHA-256: e359d520835439a1749f3bd0f96bb7ccddd873160011cf5dd541a5ad295ce936. Last available observation in the run: 2026-12-04, value -0.422, availability date 2026-12-10.
- Historical NFCI revisions are possible; current FRED history is not a point-in-time ALFRED vintage. This is acceptable for preliminary theory screening only. If the NFCI or a related financial-conditions theory shows material incremental value, obtain vintage/release-date history before promoting it.
- Successful screen workflow 49557339803; artifact 16886287958; report research/NFCI_EARLY_ENTRY_GATE_SCREEN_REPORT_2026-12-15.md. The tested NFCI < 0 gate did not improve ending wealth or maximum drawdown and is excluded in this form; do not run threshold optimizations.


## 2026-12-15 — Chicago Fed NFCI Credit Subindex (NFCICREDIT)

- FRED series NFCICREDIT is a weekly Friday-ending credit-conditions subindex. The Chicago Fed states that positive values indicate tighter-than-average conditions for the corresponding subindex; the index is standardized around zero. It is released Wednesday at 8:30 a.m. ET for the prior Friday, with Thursday releases when a holiday affects the normal schedule.
- Download URL: https://fred.stlouisfed.org/graph/fredgraph.csv?id=NFCICREDIT
- Preliminary screen file SHA-256: f628fb143749319264866dcb50dfce9e4304b65226ca2eeb9c4334df28f61b86. Latest observation available in the 2026-12-15 run: 2026-12-04, +0.007, released 2026-12-09; the model uses +6 calendar days as conservative availability date.
- Historical observations are revised. Current-history FRED download is not a point-in-time ALFRED reconstruction. This is acceptable for preliminary screening only; if a related credit hypothesis proves promising, use vintage/release-date history before promotion.
- Tested rule NFCICREDIT < 0 as an early-entry-only gate; it materially reduced ending wealth and did not improve maximum drawdown. Rejected; do not optimize the threshold. See research/NFCI_CREDIT_SUBINDEX_EARLY_ENTRY_GATE_SCREEN_REPORT_2026-12-15.md.


## 2026-12-15 — CNN Fear & Greed archive and publication-lag handling

- Pinned source: https://raw.githubusercontent.com/whit3rabbit/fear-greed-data/2e6bcba4cb7f7fd7d57c1f47738c68c1b80b67f2/fear-greed.csv
- Source repository states 2011-01-03 through 2021-01-29 is a frozen archive derived from HackingtheMarkets and OpenStockAlert; 2021-02-01 onward is refreshed from CNN's endpoint. Do not describe pre-2021 rows as direct CNN observations.
- CNN early-entry gate test used only 2021-02-01 onward. Each observation was made available on the next XNYS session; the model uses the previous-session reading at the signal close. On any session where an exact prior-session observation was unavailable, the gate was disabled rather than forward-filling a stale value.
- Coverage in the test: 99.9322% exact prior-session availability during 2021-02-01 through 2026-12-14. The pinned CSV ended 2026-12-11, available to the model on 2026-12-14.
- CSV SHA-256: d21365e1ac273153c94661961ab1e8e458b9c345baf2e8f2182732e455b082b1. Test report research/CNN_FEAR_GREED_EARLY_ENTRY_GATE_SCREEN_REPORT_2026-12-15.md. The tested score >25 early-entry gate was rejected; no threshold tuning.
- Note separately: the user's extreme-greed 10% trim / neutral re-entry idea is a different overlay. Older archive test used pro-rata total-portfolio trim; literal 10% of currently held leading position remains to be tested on current A/B if requested.


## 2026-12-15 — BIL inputs reused for current A/B CNN overlay screen

- Reused the previously reconciled SSGA BIL distribution ledger at data/research_inputs/BIL_distribution_ledger_reconciled_2007-2026.csv (SHA-256 a630442ac2452eed9a822298f4926b2487d89752714d8a77e7d353109c420d6a). No ledger changes were made.
- Refreshed Yahoo BIL split-adjusted dividend-excluded OHLC through 2026-12-14 for the client-ready A/B overlay screen (SHA-256 b7dcf23d3a8faf54faf387dab1a0d536564c68b045a21e2b256082f032a7afd5). SSGA distributions are credited to prior-close BIL holders in the overnight gap. The test remains a preliminary mixed-source proxy; if an overlay had shown promise, BIL price/distribution alignment would require a deeper audit.
- Literal CNN Extreme Greed 10% leading-position trim overlay on current A/B was rejected; see research/CNN_EXTREME_GREED_10PCT_LEADING_POSITION_OVERLAY_CLIENT_READY_AB_REPORT_2026-12-15.md.


## 2026-12-15 — DGS10 daily yield trend and release timing

- FRED series DGS10 (10-Year Treasury Constant Maturity Rate) download: https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10
- Screen CSV SHA-256: a7fd97300ceab88575e387043854d621e6bdfad10d8a31e70de268d02a8dd8f5. Corrected H.15 release timing: observation date -> next Federal business day release at 4:15 p.m. ET -> next XNYS session after release as usable date. The initial next-calendar-day shortcut was too early.
- The 13-week trend uses the release-aware as-of daily series and a 65-XNYS-session lag. The signal is evaluated at completed month-end and applied only to risk-off defensive allocation. This is a current-history FRED series, not an ALFRED point-in-time vintage. Special federal closures 2018-12-05 and 2025-01-09 are included.
- Latest raw observation: 4.88% for 2026-12-11, released 2026-12-14 at 4:15 p.m. and usable 2026-12-15 close. Latest usable at 2026-12-14 close: 4.93% for 2026-12-10, with 65-session change +0.10 percentage points.
- BIL data and distribution lineage reused: Yahoo split-adjusted OHLC SHA-256 b7dcf23d3a8faf54faf387dab1a0d536564c68b045a21e2b256082f032a7afd5; SSGA reconciled distribution ledger SHA-256 a630442ac2452eed9a822298f4926b2487d89752714d8a77e7d353109c420d6a. The ledger is reconciled, but the BIL OHLC/ledger alignment was not re-audited in this run.
- DGS10/BIL challenger results are regime-dependent and not adopted. See research/DGS10_13W_TREND_DEFENSIVE_BIL_SUBSTITUTION_SCREEN_2026-12-15.md.


## 2026-12-15 — official SSGA BIL NAV/distribution reconciliation

- Official NAV history workbook: https://www.ssga.com/library-content/products/fund-data/etfs/us/navhist-us-en-bil.xlsx (SHA-256 a131ea8e91354abc93849b2e797b105aeee20b4908c83cdf1be566105c9da115).
- Official historical distribution workbook: https://www.ssga.com/library-content/products/fund-data/etfs/us/spdr-etf-historical-distributions.xlsx (SHA-256 7012b78bb2fea80ba3c341f571c26e22a90f60923a94cabfcf6ed2c900efdc3a).
- Yahoo BIL OHLC SHA-256 7a3d4e67f50017d15d1b390f406a556f59736b14573eb606429fd4e3df859c39; existing ledger SHA-256 a630442ac2452eed9a822298f4926b2487d89752714d8a77e7d353109c420d6a.
- Official NAV has 4,921 rows; Yahoo has 4,918 XNYS sessions; all Yahoo dates have NAV. Three extra NAV dates (2012-10-29, 2012-10-30, 2014-04-18) are non-XNYS exchange closures.
- NAV share-basis split adjustment: multiply SSGA NAV by 2 before 2017-11-30, 1 from 2017-11-30 onward. Median Yahoo/NAV ratio is 2.00008 before and 1.00007 after; all ledger split factors match.
- After split adjustment, average Yahoo market premium is +0.0090%, median +0.0059%; maximum +0.6491% on 2008-09-29, minimum -0.2738% on 2008-12-29. These are market price/NAV divergences, not automatically data errors.
- Yahoo close+distribution vs SSGA NAV+distribution mean absolute daily return difference 1.51 bps, 95th percentile 4.46 bps; cumulative total-return multiple difference -0.00089x (about -0.089%) over full history. BIL market-price data is broadly consistent with official NAV.
- Distribution ledger has 234 ex-dates; official SSGA workbook has 234; no missing/extra dates. Raw amounts match 234/234. One split-adjusted exception is 2022-03-01: ledger retains a $0.022 override although the SSGA workbook row is zero. Public dividend sources corroborate $0.022 (one vendor says $0.0215); keep the override flagged, not described as directly confirmed by SSGA.
- Audit report: research/BIL_OFFICIAL_SSGA_NAV_DISTRIBUTION_AND_DGS10_TIMING_AUDIT_2026-12-15.md. Script research/audit_bil_official_nav_distribution_lineage.py; workflow .github/workflows/audit-bil-official-nav-distribution-lineage.yml.
- DGS10 H.15 release at 4:15pm ET is after equity close; the next-calendar-day availability convention used for the monthly signal is appropriate for post-close calculation and next-session execution. Current observation 4.88% (2026-12-11), 65-session change -0.07pp as of 2026-12-14.


## 2026-12-15 — BIL official NAV validation and DGS10 release timing correction

### BIL
- Independent BIL audit script: research/audit_bil_official_nav_distribution_lineage.py; official SSGA NAV history workbook SHA-256 a131ea8e91354abc93849b2e797b105aeee20b4908c83cdf1be566105c9da115; official SSGA distribution workbook SHA-256 7012b78bb2fea80ba3c341f571c26e22a90f60923a94cabfcf6ed2c900efdc3a; Yahoo BIL OHLC SHA-256 7a3d4e67f50017d15d1b390f406a556f59736b14573eb606429fd4e3df859c39; reconciled ledger SHA-256 a630442ac2452eed9a822298f4926b2487d89752714d8a77e7d353109c420d6a.
- Official SSGA NAV spans 2007-05-30 to 2026-12-14 (4,921 rows); Yahoo OHLC spans same dates (4,918 rows) and exactly matches XNYS sessions. Three SSGA-only valuation dates are 2012-10-29, 2012-10-30, 2014-04-18.
- BIL 1-for-2 reverse split effective 2017-11-30; multiply pre-split NAV and SSGA distribution amounts by 2 to compare with Yahoo current-share basis. Distribution ledger split factors match all official dates.
- Official SSGA workbook vs ledger: 234 matching dates, all raw amounts match within 1e-6. One split-adjusted exception is the explicitly flagged 2022-03-01 $0.022 corroborated by Yahoo and DivTrkr; keep as override, do not call it official SSGA amount.
- SSGA NAV total return and Yahoo adjusted-close cumulative multiples differ by only about 5.57 bps over full period; market-close plus official distribution vs NAV total return differs by about 8.86 bps. Use Yahoo OHLC for fills and SSGA NAV as independent valuation check.
- Audit run 49563810172; artifact 16891761901; report research/BIL_OFFICIAL_SSGA_NAV_DISTRIBUTION_LINEAGE_AUDIT_2026-12-15.md.

### DGS10 H.15 availability
- Federal Reserve H.15 is published daily Monday-Friday at 4:15 p.m. ET, after the 4:00 p.m. ET US equity close; it is not posted on holidays or when the Board is closed. Example: H.15 release dated 2026-12-14 includes Treasury yields through 2026-12-11. Official H.15 calendar says the Dec 5, 2018 release was postponed to Dec 6 and the Jan 9, 2025 release was postponed to Jan 10.
- Therefore a DGS10 observation for date T is not available at the T close. It is published at 4:15 p.m. ET on the next Federal business day after T, and is first usable by a close-based XNYS signal at the close of the next XNYS session after that H.15 release date. Do not use observation_date+1 calendar day as availability: for a Friday observation, this can leak Friday's value into Monday's close before Monday's 4:15 p.m. release.
- Corrected script research/dgs10_yield_trend_defensive_bil_half_substitution_corrected_release_screen.py implements next Federal business day + next XNYS session after release. Federal Reserve holiday exceptions include 2018-12-05 and 2025-01-09; add these to the standard Federal holiday calendar in final version. See Fed H.15 schedule references and official dated release calendar.


## 2026-12-15 — H.15 release-aware DGS10 correction

- The initial one-calendar-day DGS10 availability shortcut used in the first rising-yield BIL screens was too early because H.15 publishes at 4:15 p.m. ET on the next Federal business day, after the equity close. Corrected availability: observation date -> next Federal business day H.15 release -> next XNYS session after release. Include special closures 2018-12-05 and 2025-01-09.
- Authoritative corrected screen: research/DGS10_H15_RELEASE_AWARE_HALF_IEF_BIL_SCREEN_2026-12-15.md; script research/dgs10_yield_trend_defensive_bil_half_substitution_corrected_release_screen.py; workflow .github/workflows/dgs10-h15-release-corrected-half-bil-screen.yml; successful run 49564885833; artifact 16892323196; digest 73b0adfeb172800bd7588c51098f6928c230228effa916426d576e6467371b25.
- Latest raw DGS10 4.88% (2026-12-11), H.15 release 2026-12-14 4:15 p.m., usable 2026-12-15 close. Latest usable at 2026-12-14 close was 4.93% (2026-12-10), 65-session change +0.10pp. The current base model remains 100% SPY risk-on, so this has no current allocation effect.
- Earlier scripts research/dgs10_yield_trend_defensive_bil_screen.py and research/dgs10_yield_trend_defensive_bil_half_substitution_screen.py used the premature one-calendar-day shortcut; treat as preliminary/superseded. The full 75% BIL replacement has not yet been rerun under the corrected calendar.


## 2026-12-15 — corrected DGS10 H.15 convention adopted for combined tests

- Supersedes all earlier next-calendar-day DGS10 availability notes. The Federal Reserve H.15 release is at 4:15 p.m. ET on the next Federal business day after the observation, after the 4:00 p.m. ET equity close. The observation becomes usable for a close-based XNYS signal at the close of the next XNYS session after H.15 release.
- Standard Federal holidays plus special Board closure dates 2018-12-05 and 2025-01-09 are included. Official Board calendars show H.15 releases postponed on those dates to Dec 6, 2018 and Jan 10, 2025 respectively.
- Corrected implementation: research/dgs10_yield_trend_defensive_bil_half_substitution_corrected_release_screen.py and research/combined_cnn_extreme_fear_dgs10_half_bil_ablation.py. Use DGS10 `release_date` and `available_date` columns; do not infer availability from observation date +1 calendar day.
- The final corrected 2x2 ablation run 49565263891 (artifact 16892198801) uses the corrected H.15 convention. Full report research/COMBINED_CNN_EXTREME_FEAR_DGS10_HALF_BIL_2X2_ABLATION_REPORT_2026-12-15.md. DGS10 timing impact report research/DGS10_H15_RELEASE_TIMING_CORRECTION_2026-12-15.md.
- DGS10 FRED input SHA-256 in the corrected 2x2 run: a7fd97300ceab88575e387043854d621e6bdfad10d8a31e70de268d02a8dd8f5. Current history is not ALFRED vintage history; point-in-time release timing is corrected, but vintage revision risk remains.


## 2026-12-15 — BIL 2008 payable-date correction for explicit cashflow

- SSGA historical distributions workbook row for BIL ex-date 2008-03-03 / amount $0.086739 incorrectly repeats record date 2008-02-05 and payable date 2008-02-11 from the February distribution. This is chronologically impossible (payable before ex-date).
- Three independent public dividend-history sources corroborate record date 2008-03-05 and payable date 2008-03-11: TradersUnion (https://tradersunion.com/etfs/dividends/bil/), FinanceCharts (https://www.financecharts.com/etfs/BIL/dividends/dividends), and DividendSpot (https://dividendspot.com/bil). Keep SSGA ex-date and amount unchanged; correct only record/payable dates and flag `date_override=true`.
- Builder: research/audit/build_bil_cashflow_distribution_ledger.py. The original SSGA workbook remains preserved. This date correction is separate from the $0.022 2022-03-01 amount override. Explicit cashflow engine must preserve both flags separately.


## 2026-12-15 — Mutable upstream release asset / true breadth snapshot

- The upstream `Johnbrick123/sp500-data` GitHub release tag `data` is not a reliable immutable snapshot pointer: the `prices.parquet` asset changed after the Dec 12 run. The expected Dec 12 hash `6500676c1304b9989343e5c15dd49a0425e78fe33b99ffd05638b4e27b439ce5` failed against the current asset; the workflow correctly stopped before running analysis.
- Successful Dec 15 snapshot hashes from run 49570920962: prices `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`; membership intervals `bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa`; recycled tickers `58cf35bc54c5c7d93c5ea60039965bc4293cf8fdfb29bedef0b8aac369c16375`. Record release date, all input hashes, and artifact digest; never rely on tag name alone.
- Builder lookback workaround: use a canonical SPY session ordinal and DuckDB `RANGE BETWEEN 251 PRECEDING AND 1 PRECEDING`, not `ROWS BETWEEN 251 PRECEDING AND 1 PRECEDING` over each ticker's own available rows. Require 251 valid high and low observations; do not forward-fill missing constituent bars. Keep current-price coverage and complete-lookback eligibility coverage separate.
- The Dec 15 paired breadth artifact is run 49570920962 / artifact 16896071905 / ZIP digest `5791828ae8d2e67e9c8765bcf4eb8264dfc8442b5edd4b4b3743fc9bec5a176b`. It includes baseline and corrected BHF membership variants.
- Dedicated breadth workflow was updated to pin Dec 15 and export SPY adjusted-close prices from the same Parquet snapshot. A successful run of that export is still required before calling the predictive screen fully snapshot-matched.


## 2026-12-15 — Credit-spread data availability / long-history proxy

- FRED's ICE BofA high-yield OAS `BAMLH0A0HYM2` and investment-grade OAS `BAMLC0A0CM` now expose only a rolling three-year history following the April 2026 ICE licensing change. A current FRED download cannot support a full 2007+ test. Do not fill the missing 2021-2023 interval from an undocumented third-party archive and label it canonical.
- Long-history fallback: FRED `BAA10Y`, daily from 1986-01-02, defined as Moody's seasoned Baa corporate bond yield less 10-year Treasury constant maturity. It is a broad credit-stress proxy, not high-yield OAS; it includes Treasury-yield movement. FRED page: https://fred.stlouisfed.org/data/BAA10Y.
- Conservative availability: BAA10Y rows stamped at the 4 p.m. close are first usable on the next XNYS session. No same-close use. Current FRED series is not a complete ALFRED point-in-time vintage reconstruction; historical revisions remain a limitation.
- Raw BAA10Y data is subject to Moody's source licensing restrictions. Fetch at runtime, hash it, do not upload or redistribute the raw series. Store derived model metrics only.
- Screen implementation: `research/credit_spread_baa10y_incremental_screen.py`; workflow `.github/workflows/credit-spread-baa10y-screen.yml`; PR #4 merged as `8eacd11e6a44f7b74f78e9fbfe3581afcd910434`. The workflow uses the pinned Dec 15 SPY Parquet snapshot and tests price-only vs credit-only vs combined models on a 2019+ chronological holdout. No successful run is yet confirmed; manually dispatch the workflow if no automatic run appears.


## 2026-12-15 — CBOE VIX/VIX3M options-implied term structure

- Long-history public data: FRED `VIXCLS` (CBOE VIX daily close) and `VXVCLS` (CBOE S&P 500 3-month volatility daily close; VIX3M). `VXVCLS` begins 2007-12-04, so it supports a long chronological test from 2009 after warm-up.
- Both are CBOE copyrighted/licensed series. Fetch at workflow runtime; do not retain or redistribute raw series in the artifact. Retain derived features, output metrics, and input hashes only.
- Availability: FRED/CBOE pages show prior session's close updated around 8:38 a.m. CT on the next business day. The next XNYS session's open is a conservative usable timestamp; do not use the value on the observation date close.
- Feature set: five-year VIX percentile; 5- and 20-session VIX change; VIX/VIX3M ratio; 5-session ratio change; inversion flag (VIX > VIX3M). A ratio >1 denotes near-term implied volatility above three-month implied volatility.
- Implementation: `research/options_vol_term_structure_incremental_screen.py`; workflow `.github/workflows/options-vol-term-structure-screen.yml`; merged PR #5 commit `4d73445bccc24d361ef6c83710e55e43cabbfff7`. Uses pinned Dec 15 SPY Parquet hash `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`; train 2009 through 2018-09-30, purge 60 sessions, 2019+ holdout.
- Latest visible Dec 11, 2026: VIX 23.25; VIX3M 24.22; ratio ~0.960 (not inverted). Values are context only, not a tested signal.
- Workflow has not yet been confirmed executed; manually dispatch if no push run appears.


## 2026-12-15 — BIL substitution fraction sensitivity data

- Reproducible experiment varied substitution of the IEF defensive sleeve with BIL over 0/25/50/75/100%, retaining exact baseline state path and explicit cashflow methodology. Use only as a challenger analysis; no model changes.
- Dose response in A/B, CNN off/on is recorded in continuity log and results table. Candidate B + CNN with 25% IEF-sleeve substitution (18.75% total portfolio BIL in defensive state) produced $1,085,380 ending value, 12.9810% CAGR, -18.1705% MaxDD, Sharpe .9190; B control was $1,064,336, 12.8678%, -19.2416%, .9123. Candidate B + CNN with 50% sleeve substitution produced $1,069,085, 12.8935%, -17.0346%, .9154. 75% produced -16.6643% MaxDD but lower ending wealth/CAGR; 100% gave same MaxDD as 75% but worse return and Sharpe.
- Replication: 0% and 50% fractions reproduce explicit-cashflow audit metrics within machine precision for ratios and <$0.05 on terminal NAV; residuals <7e-10.
- Keep 25% and 50% as named challenger sizes for chronological holdout. Not selected/promoted. Full data/reconciliation CSVs accompany the audit.


## 2026-12-15 — Execution status correction: credit and volatility artifacts now verified

- The BAA10Y workflow did run successfully: run 49574534038; artifact 16897261168; results are recorded in research/credit_vol/BAA10Y_AND_VIX_TERM_STRUCTURE_HOLDOUT_RESULTS_2026-12-15.md.
- The VIX/VIX3M workflow did run successfully: run 49574750132; artifact 16898200657; same report. Earlier notes saying execution was pending are superseded.
- BAA10Y credit and VIX/VIX3M term-structure bundles both failed to add out-of-sample predictive value versus the respective price-only benchmark. Do not repeat the same model/feature bundle on the same holdout or promote to a portfolio overlay.


## 2026-12-15 — CPATAX ALFRED retrieval failure confirmed; endpoint correction and smoke test

- Runs #6 and #7 (IDs 49639711321 and 49640741598) both failed before producing artifacts. Both passed dependency installation and the pinned SPY input SHA-256 check (13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba).
- Both failed on the first three-vintage request for 2007-01-31 through 2007-03-30. The code sent that request to https://fred.stlouisfed.org/graph/fredgraph.csv; four attempts each ended in a 75-second ReadTimeout. Upload step was skipped; no result artifact exists.
- Important endpoint correction: fredgraph.csv is the current FRED graph CSV endpoint, not the public keyless ALFRED historical-vintage endpoint. The documented keyless graph route is https://alfred.stlouisfed.org/graph/alfredgraph.csv with repeated series IDs paired one-to-one with vintage_date values. The public FRED API offers vintage_dates and output_type=2/3/4, but the API requires a registered API key; user has no key. Official docs: https://fred.stlouisfed.org/docs/api/fred/series_observations.html and https://alfred.stlouisfed.org/help/downloaddata. Endpoint/batch testing reference: https://prismdatalab.com/posts/alfred-vintages-data-revisions.html.
- Do not interpret Runs #6/#7 as tests of the correct ALFRED endpoint. However, earlier correct-host attempts also timed out: run 49632854239 (batch 12, 120-second timeout) and runs 49633539703 / 49633451737 (batch 3, 75-second timeout with retries). Thus correct-host reachability remains unproven in the GitHub Actions environment.
- Added an isolated one-vintage smoke test, deliberately separate from the full screen: research/alfred_endpoint_smoke_test.py; workflow .github/workflows/alfred-endpoint-smoke-test.yml. It requests one historical CPATAX vintage (2018-12-31) from the correct ALFRED host, validates exact CSV header, sufficient observation count, numeric values, and no future observations. It does not use or require an API key and does not touch Candidate A/B.
- Smoke test commits: script 4059319c2cfbc786622e0643032e993562d5491c; workflow 65d7d82084184e9f045a16fe87cfe77c1b64cd3a. Check Actions for the smoke-test run(s) before any further full-screen attempt.
- Next step: inspect the one-vintage smoke-test run. If it passes, restore the full-screen script URL to the ALFRED host and proceed with a conservative batch design, retaining exact header/vintage/date validation. If it times out, stop retrying the same endpoint from GitHub Actions and investigate an alternate official ALFRED download route or permitted local data transfer. Do not substitute current-vintage FRED values for historical as-of vintages.
- No CPATAX predictive metrics, artifacts, or model conclusions have been produced. Leading Candidate A and all candidate definitions remain unchanged.


## 2026-12-15 — ALFRED one-vintage smoke test failed; stop GitHub-host retries

- Smoke-test run 49645150485 failed. Job 152902425601 completed with failure; setup, checkout, Python setup, and requests installation succeeded. The isolated request to the correct keyless endpoint https://alfred.stlouisfed.org/graph/alfredgraph.csv for CPATAX vintage 2018-12-31 ended in urllib3/requests ReadTimeout after 45 seconds. No CSV was returned; no artifact was produced.
- This is the fourth confirmed failure against the correct ALFRED host from GitHub Actions (earlier full-screen attempts: 49632854239, 49633539703, 49633451737; smoke test: 49645150485). Do not run more retries or larger batch experiments from the same GitHub-hosted runner unless the network path changes.
- A direct browser fetch through the available web retrieval interface also could not access the CSV URL (internal fetch error); this is not evidence that the ALFRED service itself is down. Independent public research reports the same keyless endpoint and multi-vintage request format, but that is not a substitute for our own retrieved data. Official ALFRED help confirms that the downloadable vintage form supports “Observations by Vintage Date” and zipped tab-delimited text/Excel outputs: https://alfred.stlouisfed.org/help/downloaddata. The endpoint behavior/batch semantics are independently documented at https://prismdatalab.com/posts/alfred-vintages-data-revisions.html.
- Next route: investigate the official ALFRED series download form for CPATAX and whether it can export the full set of historical vintages in one zipped tab-delimited file. If it can, use a permitted manual download and upload/transfer into the repository or analysis environment; validate the README, requested vintage dates, observation/vintage columns, and as-of cutoffs before using it. If the form cannot supply the needed vintages in one file, pause CPATAX rather than substitute revised current FRED values or fabricate vintage histories. An FRED API key is an alternate official route but user has no key; do not assume one.
- The CPATAX screen remains unrun: no predictive metrics, no artifacts, no conclusions. Candidate A and all frozen/challenger model definitions remain unchanged. The separate Estimize point-in-time analyst-revisions feasibility lead remains available for further research.


## 2026-12-15 — CPATAX ALFRED historical-vintage workbook received; point-in-time screen completed

- User supplied `CPATAX_2.xlsx`; workbook SHA-256 `06c6f878f8602d296aa726e1987c93313973be6011845cfae181140ee3640a78`. The workbook contains an ALFRED “Observations by Vintage Date, All Observations” matrix: 379 vintage columns, all exactly matching the 379 README vintage dates (1980-12-23 through 2026-11-25); 323 quarterly observation dates (1946-01-01 through 2026-07-01). No populated observation is later than its source vintage date.
- One source column (2009-07-31) is truncated to 57 observations starting 1995-01-01. Its latest five-quarter history used for the two features is present, so the row was retained and flagged; this anomaly is documented in the report and is not silently repaired.
- Built and committed the 239-row completed-XNYS-month-end panel, 2007-01-31 through 2026-11-30, using the latest source vintage available by each session. 155 distinct source vintages were used. December 2026 excluded because the month was incomplete. File: `research/earnings/CPATAX_MONTH_END_VINTAGE_FEATURES_2007-2026.csv`, commit 52bd13dea94067ae314fa8c66ba0865f06f747df.
- The first code push (run #9, 49647129917) failed because a string-block replacement accidentally removed the SPY loader and SHA helper. Both were restored. Run #10 (49647261036) completed successfully and produced the metrics. A follow-up code hardening changed chained assignment to `.loc` and recorded input hashes; clean run #11 (49647654353) completed all steps successfully with no chained-assignment warnings and identical metrics.
- Final run #11 artifact ID 16929802294; digest `sha256:3d9a5abd13ea409c61af9187284ee4b7a6081bd840bf9efadef7a1bdc83a842d`. Pinned SPY Parquet hash remains `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`; final derived-panel input hash `53dbf1c84cc043c1ea69fdf32617a4c5b0633f3a028bf9426865de1aab20c899`.
- Method includes a 60-session purge at the 2018-09-30 training cutoff to ensure the full 60-session target horizon for every training row is observable by the cutoff. Train: 2,646 sessions, 2008-01-02 through 2018-07-05. Holdout: 1,939 sessions, 2019-01-02 through 2026-09-18.
- Full holdout results: for 5%/20-session events, PRICE_ONLY AUC .657351/Brier .132798; PROFITS_ONLY .370103/.133908; PRICE_PLUS_PROFITS .609415/.136270. For 8%/60-session events, PRICE_ONLY .618239/.148827; PROFITS_ONLY .472061/.145217; PRICE_PLUS_PROFITS .626952/.149131. All Brier skill vs constant is negative. Combined model's top-decile event rate/recall fell versus price-only on both targets: 20-session 17.53%/11.26% vs 27.84%/17.88%; 60-session 15.46%/8.90% vs 24.74%/14.24%.
- Robustness: month-end-only holdout sample (93 observations) showed PRICE_PLUS_PROFITS below PRICE_ONLY AUC for both targets (.6169 vs .6285 for 20-session; .6718 vs .6819 for 60-session) and worse Brier. Subperiod results were mixed; only 2023-2026 60-session AUC/Brier improved modestly, not consistently across horizons or periods.
- Decision: CPATAX growth and two-quarter acceleration do not add robust incremental warning value to the fixed SPY price-feature baseline. Close this exact feature bundle; do not tune it on the same holdout and do not promote an overlay. CPATAX is aggregate national-accounts profits, not S&P constituent analyst EPS revisions. Keep the licensed point-in-time Estimize revision-history lead separate.
- Full report: `research/earnings/CPATAX_ALFRED_POINT_IN_TIME_INCREMENTAL_SCREEN_RESULTS_2026-12-15.md`, final report commit a20b9cbf7c873672bfd551c0def706b08d98e22f.
- Leading Candidate A and all other candidate definitions remain unchanged.


## 2026-12-16 — Estimize access and point-in-time revision screen specification

- Rechecked current official Estimize documentation. Data dictionary states daily consensus rows are dated end-of-day snapshots and never restated; estimate revisions are new timestamped records; datetimes are UTC; instrument IDs are stable while ticker/CUSIP are export-date identifiers; standard EPS files are split-adjusted. It lists Premium Plus API history as one year, institutional bulk history back to 2012, and academic/trial history packs for research/backtests. Official sources: https://www.estimize.com/data_dictionary; https://www.estimize.com/access/academic; https://www.estimize.com/data_access_faq.
- Current academic access page describes a research license and downloadable historical files for the period of the study; publication requires an academic license. Do not infer a free full-history entitlement. Premium Plus is currently listed at $249/month, with 21-day trial and API key, but the data dictionary says one year of history; it is not the preferred route for a 2012+ constituent breadth backtest. No subscription/license has been authorized.
- Added preregistered specification: research/earnings/ESTIMIZE_POINT_IN_TIME_REVISION_SCREEN_SPEC_2026-12-16.md (commit b567256e20fc4b7faed037bd0daec71037f24e5a). It defines minimum files, stable-ID and point-in-time membership requirements, monthly cutoff, 30/90-day revision features, coverage thresholds, drawdown labels, chronological split/purge, identical price-only comparator, metrics, and stop/promotion rules. No data or result is claimed yet.
- Current status: PENDING / BLOCKED on obtaining an authorized historical research sample or academic history pack plus permitted retention/derived-output terms. The next useful action is a vendor request for 2012–2026 history and sample/schema, not another proxy model. Leading Candidate A remains frozen and unchanged.


## 2026-12-16 — earnings revision public-source alternatives

- **Factor Watch** (https://factorwatch.ai/revisions.html; methodology https://factorwatch.ai/methodology.html): public daily analyst FY EPS/revenue consensus snapshot monitor. Methodology says S&P 500 daily snapshots start 2026-06-10; same-FY comparisons over 1/5/20/60 NYSE sessions; minimum 0.1% revision magnitude and at least 3 analysts. Publicly indexed Dec 15 read: 51 raised /45 lowered of 490, net breadth +1.2%, FY1 expected earnings magnitude -0.01% over five sessions. Treat as publisher-reported and short-history only; do not use for historical backtest. Public page sometimes renders an older as-of date; pin snapshot date before recording.
- **Yahoo/yfinance** (https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.html): current EPS trend fields (current, 7/30/60/90 days ago) and up/down revisions over 7/30 days. No retrievable archive of prior snapshots; daily collection is required to create a forward-only archive. TickerLake notes the same limitation: missed snapshots cannot be recovered. Prospective capture only, not a 2012+ history substitute.
- **Estimize** remains the preferred historical PIT source; academic/institutional history access arrangement required. No license or purchase authorized. Keep the preregistered spec; do not scrape gated sources.
- **S&P Capital IQ Estimates Snapshot**: point-in-time history since Aug 2016, commercial dataset; no purchase authorized.
- **WRDS/I/B/E/S**: long-history academic dataset but access-gated; not a public download in this environment.
- **SEC XBRL**: actual earnings and company guidance filings only; not sell-side estimate revision consensus.
- Source review: research/earnings/PUBLIC_EARNINGS_REVISION_SOURCE_REVIEW_2026-12-16.md.


## 2026-12-16 — additional earnings estimate source audit

- dAgentBase/FMP quarterly analyst consensus dataset (2016–2026) is a static snapshot of FMP's indexed estimate panel; documentation does not establish historical as-of timestamps or revision history. Its date field is not documented as a snapshot date. Not admissible as a point-in-time revision backtest source.
- Gloom Data revisions endpoint documents point-in-time fields, but free access is limited to 10 named symbols and 30 days; broad S&P coverage and longer history require paid access. Not a no-cost full-universe solution. No paid use authorized.
- S&P Capital IQ Estimates Snapshot is commercial PIT since 2016; I/B/E/S offers long academic history but requires WRDS/LSEG institutional access. No unrestricted free historical PIT source found in this pass.
- Preserve the distinction: current/short-window revision data can support prospective monitoring; static historical estimate panels, latest-vintage earnings paths, analyst rating events and reported actuals are not substitutes for historical point-in-time EPS consensus revisions.


## 2026-12-16 — Zacks historical analyst-estimate data identified (high-priority lead)

- Zacks was not included in the prior public-source audit; this omission is corrected here. Official Zacks Data FAQ states annual EPS estimate history since 1979, quarterly EPS history since 1982, and consensus ratings history since 1985. It explicitly says history files are available for academic research through WRDS and directly from Zacks as part of the Zacks Research System for backtesting. Source: https://zacksdata.com/consensus/faq/.
- Zacks Institutional Services historical-data page specifies detailed broker estimates with estimate date, brokerage, analyst, estimate type, prior estimate and new estimate; daily consensus observations with observation date, mean/high/low, standard deviation, broker count, upward-estimate count and downward-estimate count; annual/LTG EPS history 1978+ and quarterly EPS history 1982+. Source: https://zackspro.com/historical.asp.
- Zacks says its coverage universe is US/Canadian firms with at least one sell-side analyst (typically ~5,000), and supports both Zacks BNRI and Street EPS definitions. For comparability to FactSet/S&P/LSEG and the existing preregistered EPS-revision concept, request the Street-definition data, while asking for BNRI only as a separately labeled sensitivity if permitted. Official FAQ: https://zacksdata.com/consensus/faq/.
- Zacks official data product page describes six daily consensus estimate datasets and history files; delivery options include API, bulk CSV, scheduled SFTP and partner DaaS. Access/pricing/schema are by request. https://zacksdata.com/datasets/consensus-data/.
- WRDS lists Zacks Investment Research as an available dataset; its current vendor page says data updated monthly and links the data dictionary behind login. This establishes a WRDS distribution path, not that this user has entitlement. https://wrds-www.wharton.upenn.edu/pages/about/data-vendors/zacks/. No institutional access is assumed.
- Critical distinction: the Zacks individual analyst detail history is only available to buy-side institutional clients with brokerage entitlements per the FAQ. Aggregate daily consensus history and revision counts may be accessible under different terms. We must request field-level access details rather than assume the detailed broker history is included in academic or retail access.
- Disposition: Zacks is now a HIGH-PRIORITY historical PIT source candidate and may be a better practical fit than Estimize because its documented history reaches back to 1978/1982 and explicitly includes daily observations and prior/new estimate revisions. It is not confirmed free. No purchase, trial, account, sample request, or vendor contact initiated. Next step is determine existing WRDS institutional eligibility and, if user authorizes, request a no-cost schema/sample/academic access discussion from Zacks. Keep the preregistered test design unchanged pending field definitions, timestamp semantics, membership coverage, and access/retention terms. Candidates A/B remain frozen.


## 2026-12-16 — WRDS unavailable; direct Zacks route retained

- User confirmed no WRDS access through their university/institution. Do not pursue WRDS as the immediate route unless a different institutional affiliation/access is later identified.
- Rechecked official Zacks sources. Zacks Data says historical annual EPS consensus from 1979 and quarterly from 1982 is available directly from Zacks as well as through WRDS; daily consensus datasets include contributor count and recent consensus changes. Direct delivery options include API, bulk CSV and scheduled SFTP. Pricing, formats and API documentation are by inquiry. https://zacksdata.com/datasets/consensus-data/ ; https://zacksdata.com/delivery/.
- Zacks Institutional Services specifies daily consensus estimate fields (observation date, estimate type, mean/high/low, standard deviation, number of brokers, upward/downward counts) and detailed broker revision fields (estimate date, broker, analyst, estimate type, prior estimate, new estimate), with annual/LTG history 1978+ and quarterly history 1982+. https://zackspro.com/historical.asp.
- Zacks also exposes separate current and historical estimate-revision file types (`current.rvc` / dated `yyyymmdd.rvc`). This confirms a dedicated revision-file product exists, but the public listing does not disclose full schema, date semantics, historical depth, pricing or access terms. https://www.zackspro.com/db_down.asp.
- Northwestern Kellogg's public dataset catalog states its Zacks subscription includes EPS Consensus and EPS Details, but this is Northwestern's institutional entitlement and does not grant the user access. https://www.kellogg.northwestern.edu/academics-research/research-support/dataset?DB=zacks-history.
- Decision: because user has no WRDS access, next feasible route is a no-cost information/sample inquiry to Zacks direct, but do not submit any inquiry, contact vendor, request sample or start a trial without explicit user authorization. No purchase authorized. Ask vendor for Street EPS daily consensus history and historical revision files, exact schema/timestamp semantics, coverage, stable identifiers/delistings, S&P historical membership compatibility, research-use and retention terms, and whether a small no-cost sample is available. Candidate models remain unchanged; preregistered test design remains unchanged until schema validation.


## 2026-12-16 — public aggregate earnings-revision data makes an in-principle test feasible

- Corrected the earlier conclusion that the absence of a free constituent-level point-in-time database blocks all testing. Public aggregate S&P 500 revision history exists through Yardeni Research's published NERI series, sourced to I/B/E/S by Refinitiv. Official Yardeni chart notes define NERI as the three-month moving average of forward EPS estimates raised minus lowered, expressed as a percentage of total forward EPS estimates. Coverage: monthly from Jan 1985; weekly from Jan 19, 2006. See https://archive.yardeni.com/premiumdata/ts85.pdf (series history table and NERI definition); current chart listing https://yardeni.com/charts/us-stock-market/stock-market-forward-metrics/sp-500-nrri-neri/; supporting recent NERI chart https://archive.yardeni.com/pub/mscinetearnrev.pdf.
- This is aggregate S&P 500 NERI, not constituent-level raw estimate/revision records. Public chart history is visible, but bulk Excel download appears member-gated (archive Excel link redirects to member login). Digitizing public chart observations is a possible exploratory workaround, but values will be approximate and should not be described as raw audited data. Prefer any downloadable public time series if discovered; if digitizing, retain chart image, axes calibration, pixel-to-value method, date alignment, and uncertainty flags.
- Yardeni's public description says NERI tends to be negative during recessions and positive during recoveries, but mixed during expansions; the three-month average is preferred because raw revisions are volatile around earnings seasons. Treat this as a hypothesis generator, not proof of leading value. Source: https://www.linkedin.com/pulse/yardeni-sp-500-earnings-valuation-pandemic-part-i-edward-yardeni.
- Independent research path: Federal Reserve FEDS 2024-049 uses LSEG I/B/E/S weekly aggregate reports from 1994–2023 to construct quarterly snapshots of current-quarter and quarter-ahead S&P 500 EPS forecasts. It reports forecast revisions have a strong positive relationship with subsequent 3- and 6-month S&P 500 returns (118 observations; R-squared 0.21–0.50 in return regressions), showing aggregate earnings news contains information but not necessarily that downward revisions provide an early warning. The study does not publish a freely downloadable full raw weekly series in the page reviewed. https://whenthefedspeaks.com/doc/feds_2024-049.
- A secondary public reconstruction of FactSet weekly Earnings Insight charts creates monthly S&P 500 annual EPS estimate observations Jan 2016–Nov 2026 (131 reports, chart-read values). It is a useful 2016+ cross-check on aggregate estimate-level deterioration, but it is not revision breadth and has a shorter sample. https://sensadvisor.com/market-notes/sp500-eps-forecasts/.
- Proposed exploratory test (separate from frozen Candidate A/B): use monthly NERI from 1985 onward as the primary aggregate revision feature; weekly NERI from 2006 onward for timing robustness if sufficiently recoverable. Test the published NERI measure without tuning first: level below zero, 3-month change, and persistence below zero as separately preregistered variants. Compare same-date price-only baseline vs NERI-only vs price+NERI for forward 1/3/6-month returns and fixed future drawdown labels; evaluate whether negative NERI occurs before, during, or after drawdowns. Only if incremental value survives chronological holdout and multiple regimes should it be considered as a challenger overlay to Candidate A/B. No changes to candidates.
- Data caveat: chart digitization may be adequate to falsify a broad hypothesis or screen obvious lack of value, but not to select a precise trading threshold or claim audited portfolio performance. For final promotion, require source data file/schema or a Zacks/IBES point-in-time data pack. No purchase authorized.
- Zacks direct no-cost inquiry was approved by user in chat, but cannot be sent yet because no email connector is currently connected. Known official contact: Adam Cohen, adamc@zacks.com (per Zacks FAQ). A Gmail connection was suggested; do not claim an email was sent until a connected mail action confirms it.


## 2026-12-16 — live Yardeni NERI chart verified; Federal Reserve evidence narrowed

- Located Yardeni's current public interactive S&P 500 NERI chart. It plots monthly NERI from 1985 through Dec 2026; current chart legend shows Dec 2026 -5.1. Source credit: LSEG Datastream and I/B/E/S. Public chart image: https://product.datastream.com/dscharting/gateway.aspx?action=REFRESH&chartname=2-S%26P+500+NET+EARNINGS+REVISIONS+INDEX&guid=7bbee147-64a2-43d0-8050-e7558b173ab2. Chart page: https://yardeni.com/charts/us-stock-market/stock-market-forward-metrics/sp-500-nrri-neri/.
- This current chart is materially better than the older static 2023 PDF: it spans 1985–2026 (roughly 42 years), not just 1995–2023. It remains an image/chart rather than a publicly exposed numeric CSV/XLS. Yardeni's downloadable Excel files redirect to member login. Chart digitization is feasible as a preliminary screen but must be labeled approximate.
- Current Dec 2026 chart value (-5.1) is partial-month and must not be treated as a completed monthly signal. Yardeni's Dec 2026 Morning Briefing says November NERI was +7.9%, positive for a 16th consecutive month, down 0.8 percentage point m/m from September's 58-month high of +10.0%. Latest completed reading found: November +7.9. Source: https://archive.yardeni.com/morning-briefing-2026/.
- Important correction to earlier broad reading of Fed FEDS 2024-049: its Table 1 regressions pair earnings forecast revisions over roughly the same 3-/6-month measurement period as stock returns. This is evidence of overlapping-horizon earnings-news association with subsequent endpoint returns, not a clean test that revisions warned before the return period began. The paper's distinct macro-model-vs-analyst forecast discrepancy has predictive power for 3-month-ahead returns, but is not equivalent to NERI or a simple negative-revision signal. Sources: https://www.federalreserve.gov/econres/feds/predicting-analysts-sp-500-earnings-forecast-errors-and-stock-market-returns-using-macroeconomic-data-and-nowcasts.htm ; https://www.federalreserve.gov/econres/feds/files/2024049pap.pdf.
- Fed paper sample: 118 quarterly observations, March 1994–September 2023. Accessible-materials ZIP is linked on official page but direct retrieval failed in this environment; no claim that it contains raw I/B/E/S data.
- Preliminary visual event read: deep negative NERI plunges appear around 2001–02, 2008–09, 2020 and 2022 weakness periods, but the chart alone cannot establish lead time. The core test is whether NERI deterioration precedes drawdowns early enough to be actionable, not whether it correlates with recession/drawdown periods.
- Decision: use live 1985–2026 chart as primary aggregate source for preliminary digitization/screen, completed monthly observations only. Distinguish NERI level, 3-month change and persistence. Evaluate temporal ordering and false alarms before incremental predictive performance. No threshold optimization, portfolio overlay or baseline changes. Zacks direct inquiry remains approved but unsent pending connected email action.


## 2026-12-16 — Cross-asset risk-appetite screen data snapshot

- Yahoo Finance adjusted daily closes downloaded in a single yfinance 1.8.0 run for SPY, IWM, RSP, XLI, XLP. All five series had 5,272 rows from 2006-01-03 through 2026-12-16; common session panel had 5,021 rows from 2007-01-03 through 2026-12-16. No forward filling; intersection of dates only.
- Raw panel SHA-256: 5897ae0ff7aa64bc6df74dcc8df8c7d67a4c1b94c8c1dd2c765b95a2c0b8b63e. Artifact 17038700982, run 49881249350, digest sha256:b2e9c15588c40ec9491aec4f203370e7cad6c68668dcd06c60fe584fc3f3de03.
- This is an adjusted-close predictive screening panel, not an issuer-ledger distribution audit or point-in-time vendor archive. Yahoo adjustments can be revised. Preserve the exact raw panel from the artifact for reproducibility; do not silently refresh it and compare as if identical.
- Results report: research/cross_asset/CROSS_ASSET_RISK_APPETITE_SCREEN_RESULTS_2026-12-16.md. No allocation model change and no portfolio test.


## 2026-12-16 — Matched RF2 50-day breadth rebuild planned

- Do not combine the Dec 8 breadth artifact (prices SHA 2804dfd6...) with the Dec 15 explicit-cashflow A/B prices snapshot (SHA 13a423db...). The price snapshots differ.
- RF2 workflow uses the exact prices.parquet stored inside explicit-cashflow audit run 49610733748 artifact 16914146538; it downloads that artifact with GitHub CLI and extracts research_input/prices.parquet. It separately downloads membership_intervals.parquet from the canonical data release and requires SHA-256 bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa. The prices file must match SHA-256 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba.
- Rebuild point-in-time 50-day breadth from these matched inputs using research/breadth_v21/build_sp500_breadth_v21.py. Validate exact 4,916 XNYS sessions 2007-06-01 through 2026-12-14, point-in-time membership, verified calendar, and >=95% price/50-day coverage on every session. No forward filling.
- RF2 screen is not run yet. Preserve the source hashes and output breadth file in the workflow artifact; no use of the unmatched older breadth snapshot for the A/B portfolio test.


## 2026-12-16 — RF2 corrected run artifact and validation record

- Corrected workflow run: 49885346558; artifact ID 17041181629; file rf2-recovery-failure-screen-49885346558.zip; 6,380,405 bytes; digest sha256:639c06442e008ee0968648591913ac056515dcc6f6905d468120956b888f088b. Downloaded to the active runtime and inspected all CSV/JSON outputs.
- Input price file SHA-256 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba; matched point-in-time membership SHA was pinned in workflow; rebuilt breadth SHA 89a26e08c49b3b916f218492a9488f5171716708ea018d583939faf98116736a. 4,916 sessions 2007-06-01–2026-12-14; minimum breadth coverage 98.8048%; no mismatched old breadth artifact used.
- First run 49884652637 was a false-success from an investment-logic perspective: missing state transition prevented EARLY_ENTRY_PENDING. Corrected in commit e0a23b91468ae35a64cb99784803c377b0f4a542 with the missing transition after the volatility gate. Never use the earlier output for performance claims.
- Corrected run bridge residual <3.5e-10 and independent NAV residual <2.4e-10. Includes daily ledger, event/trade ledger, distribution entitlement/payable records, breadth and signal flags. RF2 results rejected; see research/RF2_RECOVERY_FAILURE_RESULTS_2026-12-16.md.

## 2026-12-16 — Gemini correction-risk idea inventory

- User-provided hypotheses catalogued: breadth divergence; RSI/MACD negative divergence; defensive-sector rotation; moving-average failures/elevated volume; extreme bullishness/low cash; suppressed VIX; margin debt/leverage; stretched valuation; tighter financial conditions/real yields; widening credit spreads; yield-curve inversion/bear steepening; LEI/earnings revisions.
- Avoid duplicate testing of existing rejected definitions (NFCI, NFCI Credit, BAA10Y, VIX/VIX3M, NERI/earnings revisions, cross-asset risk-appetite composite, RF2-A/B/C). Treat other ideas as hypotheses only. Separate slow vulnerability indicators from actionable near-term triggers and use point-in-time/chronological testing. No change to frozen candidates.


## 2026-12-16 — cross-asset screen artifact and SPY volume-screen setup

- Cross-asset leadership screen: run 49871347098, artifact 17034930522, artifact ZIP SHA-256 30f3daf637184cc83fc2760e1db9a1522ae0d91f7b0f7dc9d81eb4c2aecb1f03. Raw Yahoo adjusted-close panel SHA-256 f853b7a608ae73163bff6c3d1536e39583683026ec04a2d86eaa51fe587d0f0e. All outputs downloaded and inspected. Decision: mixed / not promoted; see research/CROSS_ASSET_RISK_APPETITE_SCREEN_RESULTS_2026-12-16.md.
- New SPY downside-volume distribution-day screen is registered with a pinned canonical Parquet input SHA requirement (13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba), DuckDB hosted-runner workflow, raw/derived output hashes, and no-forward-fill rule. Distribution day: SPY adjusted-close return <= -0.20% with raw volume above prior session; features are 20- and 63-session counts plus 20-session distribution-volume share.
- Files: research/spy_downside_volume_distribution_screen.py; research/spy_downside_volume_distribution_screen_spec_2026-12-16.md; .github/workflows/spy-downside-volume-distribution-screen.yml. The workflow is active, but an Actions run was not returned for the app-authored workflow commit. Do not treat the script as executed or claim performance results until run status and artifact are independently inspected. The established hosted-runner Parquet workaround remains required; local download attempts were unsuccessful.


## 2026-12-16 — Downside-volume screen: verified price-source reuse

- Initial run: GitHub Actions run 49892089319 failed at the input-integrity step, before the analysis script ran. The release URL download completed (225.8 MB), but its SHA-256 did not match the workflow's pinned value. The workflow's configured expected hash did not match the verified hash already used for the audited panel in RF2. The most likely cause is a checksum transcription error in the new workflow; the downloaded file itself was not accepted or independently established as a different dataset. This is not a model result.
- Do not remove or relax the checksum check and do not silently accept the newly downloaded release file.
- Verified workaround: reuse the exact audited price panel from the successful December 15 client-ready A/B explicit-cashflow workflow artifact: run 49610733748, artifact client-ready-ab-bil-explicit-cashflow-v1-49610733748. The successful December 16 RF2 workflow already uses this route and verifies SHA-256 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba.
- Updated .github/workflows/spy-downside-volume-distribution-screen.yml to download that artifact using gh run download, verify the exact file, and copy it into the analysis input path. Workflow update commit: 48c99abb4775cef6b5c898926726dbf6d6be0eea.
- GitHub API-authored workflow update did not create a new Actions run as of 2026-12-16 15:19 CT. Manually dispatch the workflow from its Actions page. No volume-screen metrics exist yet.


### Final resolution — downside-volume screen (2026-12-16)

- User manually dispatched the repaired workflow. Run 49907738026 completed successfully, including the exact-artifact download, checksum verification, model execution, and output upload.
- Results artifact `spy-downside-volume-distribution-screen-49907738026`; SHA-256 `6be6f160b23d56e541b57dce44d60c05f85d7e7a4b46a117baffa7d1639c89a9`.
- The earlier direct release-download checksum mismatch remains a rejected source path for this pinned snapshot. Reuse the exact audited artifact and verify its checksum; do not disable integrity checks.
- Report: `research/SPY_DOWNSIDE_VOLUME_DISTRIBUTION_SCREEN_RESULTS_2026-12-16.md`. Screen disposition: NOT PROMOTED.


## 2026-12-16 — Treasury yield-curve screen inputs

- Uses the exact audited SPY price panel from A/B audit run 49610733748, artifact `client-ready-ab-bil-explicit-cashflow-v1-49610733748`, with pinned SHA-256 `13a423db743ec878d99a7babddee7dab3267ad151bfb83b836822fe12eee81ba`.
- FRED downloads: DGS10, DGS3MO, DGS2 as separate CSVs. Calculate same-date 10Y-3M and 10Y-2Y spreads; align each spread conservatively to the second XNYS session strictly after observation date. This mirrors the after-close FRED/H.15 convention already used in the BAA10Y screen.
- Important caveat: current FRED history is not a complete PIT vintage reconstruction. Daily Treasury yields are generally not revised, but occasional recording errors can be corrected. Keep this limitation in the results report.
- Workflow: `.github/workflows/treasury-yield-curve-screen.yml`. Runs 49908508599 and 49908529491 both failed before analysis because the workflow had a one-character checksum transcription error. The correct audited price SHA is 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba. Script month-end selection was corrected in commit 4aa4fea37c7960cadd501e7d8d15069645e94597; workflow checksum corrected in commit 441a41dfcf341f94c9981f5cdfe2edec07970c9c. Manual dispatch is still required. No results are available.


### Yield-curve workflow execution notes (2026-12-16)

- The correct audited price-panel SHA-256 is `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`; the initial curve workflow pin had a one-character transcription error and is now corrected.
- Run 49908818745 passed the price input verification and downloaded all three FRED rate files, but stopped before analysis due to a Python manifest dictionary syntax error. Script corrected in commit `cda0b14ed3887b84492edc41e94eff2237239394`.
- Latest run 49909156807 is pending/in progress after the syntax fix. Do not treat any earlier run as a result. No curve metrics/artifact have yet been confirmed.




## 2026-12-16 — Treasury yield-curve screen completed and reviewed

- Successful run 49909156807; artifact ID 17048533772; artifact ZIP SHA-256 `368d988127259dbcb1e9aaf954d76b153d48b1b6178b9144c344c842a81ac2de`.
- Report: `research/TREASURY_YIELD_CURVE_SCREEN_RESULTS_2026-12-16.md` (commit f3e033eedbdfcc0f808ee72d804124d52f02ccdf).
- Primary 10Y-3M model not promoted: adding the curve feature bundle worsened Brier and AUC for both the 5%/20-session and 8%/60-session targets.
- 10Y-2Y combined model showed a promising improvement for 8%/60 sessions: full-holdout Brier 0.14782 -> 0.14376, AUC 0.62055 -> 0.65369, top-decile event rate 24.23% -> 32.47%; improvements also appeared in 2019-2022, 2023+, and month-end diagnostics. Short-horizon evidence was mixed.
- Critical audit: 10Y-2Y inversion, recent-inversion, and steepening flags were all zero throughout the 2008-2018 training sample; their fitted coefficients were zero. Thus the promising 10Y-2Y result is from continuous spread level/change features, not learned inversion/re-steepening effects. The actual inversion hypothesis remains unvalidated.
- Disposition: no portfolio overlay, no promotion, and no Candidate A/B changes. Retain continuous 10Y-2Y as exploratory follow-up; a valid inversion test needs training data containing prior inversion episodes (e.g. pre-2007 price history).




## 2026-12-16 — Extended-history yield-curve inversion follow-up registered

- The completed 2007-start screen showed 10Y-2Y inversion/recent-inversion/steepening flags were all zero in its 2008-2018 training sample. Therefore the 10Y-2Y 60-session improvement came from continuous spread level/change features, not learned inversion effects.
- Registered a narrowly scoped follow-up that extends SPY adjusted-close history to its 1993 inception, preserving the same 10Y-3M/10Y-2Y feature definitions, 2018-09-28 training cutoff, 2019+ holdout, targets, price features, and logistic model. This is a training-coverage correction, not a threshold sweep.
- Script: `research/treasury_yield_curve_extended_history_screen.py`; spec: `research/TREASURY_YIELD_CURVE_EXTENDED_HISTORY_SPEC_2026-12-16.md`; workflow: `.github/workflows/treasury-yield-curve-extended-history-screen.yml`.
- Yahoo SPY adjusted-close data are downloaded and hashed per run; FRED DGS10/DGS3MO/DGS2 use the same conservative two-XNYS-session availability lag. Yahoo adjusted history is retrospectively adjusted and not a PIT raw-price feed; this is disclosed.
- Workflow run 49909820651 is in progress. No extended-history results yet. Candidates A/B remain frozen.




## 2026-12-16 — Extended-history yield-curve follow-up completed

- Successful run 49909820651; artifact ID 17049174763; artifact ZIP SHA-256 `343beb4359820cdc7a2e72929371306fb5ce4f99e9a0e5b7f0865cdecdbbb0c2`.
- Report: `research/TREASURY_YIELD_CURVE_EXTENDED_HISTORY_RESULTS_2026-12-16.md` (commit 666f8492b1f52bccf662e9482511f6a8f9a00ec2).
- Extended Yahoo SPY adjusted-close history from 1993-01-29; train 1994-01-26–2018-09-28 (6,214 observations), holdout 2019-01-02–2026-09-22 (1,941 observations). Input SHA-256 `b5f0aba038d7cb5f37b5b84af722672b4c696cf0b8ccdfcde2304a9567c97f74`.
- The extended training sample now contains 10Y-3M and 10Y-2Y inversion/recent-inversion/steepening observations, so the binary features are learnable.
- Result: NOT PROMOTED. 10Y-3M combined model worsens both targets. 10Y-2Y combined model has some full-holdout improvement, especially 8%/60 sessions, but reverses materially in 2023+ and is mixed at month-end. No stable incremental warning value.
- Close this yield-curve definition; no portfolio overlay, no allocation changes, no tuning on the same holdout. Leading Candidates A/B remain frozen.




## 2026-12-17 — U.S. LEI / OECD CLI data gate

- Completed a data-readiness review before attempting a model. OECD U.S. amplitude-adjusted CLI (FRED `USALOLITOAASTSAM`) has monthly observations from 1955, but ALFRED release/vintage history begins 2018-07-17. Current historical values are not a full point-in-time history.
- OECD publishes CLIs monthly; observation reference periods lag publication. A simple month-end lag cannot repair revised-history look-ahead.
- The Conference Board says its LEI press releases show only the latest six months and recommends the full BCI electronic dataset because historical revisions are common and irregular. It identifies the official online BCI files as the source of full history; we have not established a free, full point-in-time vintage archive. No paid data access is authorized.
- Decision: LEI is DATA-BLOCKED — NOT TESTED, not rejected. Do not backtest current revised OECD values as if they were known in earlier periods or splice press releases into a synthetic full history. If a legitimate vintage archive becomes available, audit it before preregistering a test.
- Assessment: `research/LEI_DATA_AVAILABILITY_ASSESSMENT_2026-12-17.md` (commit 8bc4c9d2adbfef83c1bd138bc8d374fd7f3d925a).
- Frozen Candidates A/B unchanged; no allocation or signal changes.


## 2026-12-17 — FINRA margin-debt leverage data gate

- Investigated the untested Gemini hypothesis that elevated investor leverage / margin debt may precede or amplify corrections.
- FINRA's official Margin Statistics page confirms month-end reporting under Rule 4521(d), typical publication in the third week of the following month, historical downloadable data from January 1997, and a warning that monthly variations may partly reflect firms changing calculation methods.
- FINRA explicitly says it does not provide the data outside its webpage and data feeds are unavailable. The downloadable historical spreadsheet is not a preserved point-in-time vintage archive; no authoritative full historical vintage/revision log was established.
- A publication lag alone does not solve missing historical vintages. Do not backtest current historical values as if they were contemporaneously known, and do not treat third-party redistributed current histories as vintage archives.
- Decision: **DATA-BLOCKED — NOT TESTED**, not rejected. A prospective archive can be captured from now forward, but it cannot validate a long historical strategy.
- Assessment: `research/FINRA_MARGIN_DEBT_DATA_AVAILABILITY_ASSESSMENT_2026-12-17.md` (commit 83a8ec832fbe45fbbc50b852eca005dc10f4979c).
- Frozen Candidates A/B unchanged; no model or allocation change.


## 2026-12-17 — CFTC TFF S&P 500 positioning screen registered

- Investigated CFTC Commitments of Traders as the next distinct leverage/positioning hypothesis after FINRA margin debt proved data-blocked.
- Official CFTC TFF Futures Only view confirms E-mini S&P 500 futures (contract code 13874A) and fields for open interest, Asset Manager positions, and Leveraged Money positions. Use the Futures Only filtered view (dataset gpe5-46if), not TFF_All, which combines futures-only and futures/options records.
- TFF was introduced in July 2010. CFTC's 2006–2010 historical TFF extension uses later trader classifications (backcasting), so the test excludes all report dates before 2010-07-22.
- CFTC states old weekly reports were generally Tuesday-position / Friday 3:30 p.m. ET publications, but no complete historical release-date list is retained. A fixed report-date + 7 calendar day knowledge lag, followed by next XNYS open, is preregistered. This is deliberately conservative and will not be shortened after results are seen.
- Important current regime change: CFTC began semiweekly publication on 2026-12-16 (Monday positions published Wednesday; Wednesday positions published Friday). Exclude report dates on/after 2026-12-14 from the historical weekly test; any future monitoring needs separate semiweekly timing logic.
- TFF categories are imperfect proxies: Leveraged Money typically includes hedge funds/CTAs/CPOs and other money managers; Asset Manager includes institutional investors. Classification is by predominant business purpose, not necessarily the intent of each futures position. CFTC also notes that classifications can change.
- Fixed four-feature specification: Leveraged Money net position / OI; Asset Manager net position / OI; and four-report changes in each. Compare only against the previously fixed price-only predictor, using existing 5%/20-session and 8%/60-session targets, chronological train through 2018-09-28 and holdout from 2019-01-02. No thresholds or feature sweeps.
- Assessment: `research/CFTC_TFF_POSITIONING_DATA_READINESS_2026-12-17.md` (commit 3caf42aa33e907b9302d8e2be639cec90fc89826).
- Preregistered spec: `research/CFTC_TFF_POSITIONING_SCREEN_SPEC_2026-12-17.md` (commit bb93b68bb04ae5fefc879bfedaf80d956722e1b9).
- Status: registered, not executed. Next step is raw data retrieval and validation; stop if the contract/report-date series, fields, or weekly completeness do not pass. Frozen Leading Candidates A/B unchanged.


## 2026-12-17 — CFTC TFF S&P 500 positioning screen completed: NOT PROMOTED

- Retrieved official CFTC TFF Futures Only dataset gpe5-46if for E-MINI S&P 500 contract 13874A. The resolved API fields were report_date_as_yyyy_mm_dd, contract_market_name, cftc_contract_market_code, open_interest_all, asset_mgr_positions_long/short, and lev_money_positions_long/short.
- Raw retrieval/validation run 50148082367 succeeded; artifact 17160476882; ZIP SHA-256 5aa2e0a6bf1171efa9a19e70f4271da9f98eb8faf1dd96c5b3ec7db794f0b67a. Retrieved 855 records / 855 unique dates from 2010-07-27 through 2026-12-08. No duplicate dates, identity mismatches, missing required values, nonpositive OI, or negative positions.
- Six report-date intervals were 8 calendar days; none exceeded 14 days: 2012-12-31→2013-01-08, 2017-07-03→2017-07-11, 2018-12-31→2019-01-08, 2020-12-21→2020-12-29, 2023-07-03→2023-07-11, and 2025-11-10→2025-11-18. No synthetic weekly observations were added. Daily as-of panel carries forward only the latest published report; maximum report age was 14 calendar days.
- Raw JSON SHA-256 cc0ac39ecc9bdb05be85e557ece02e05b26c83f19a81a63e032eafcd9166c1bf; normalized CSV SHA-256 16e345c42c7dc74f33e9cf97bf04ba784ad7ab00e4674bb5604891e7005715a0.
- Availability remained exactly as preregistered: report date + 7 calendar days, then next XNYS session on or after that date. First report 2010-07-27; first available session 2010-08-03. Weekly sample ends 2026-12-08 and excludes the semiweekly reporting regime.
- Incremental screen uses exactly four features: Leveraged Money net/OI; Asset Manager net/OI; four-report absolute change in each. No spreads, alternate horizons, thresholds, or category sweeps.
- Exact prior audited SPY input was reused (CSV SHA-256 7d3e87cdf7b94478e58737252c63c81740bed7a8792df8cd5a1f4a174c0537f6). Matched training sample 2010-08-31–2018-09-28 (2,035 observations); holdout 2019-01-02–2026-09-18 (1,939 observations). Price-only and price-plus-COT models use identical dates and rows, StandardScaler fitted on training only, L2 logistic regression C=1.0, and fixed top-decile alert budget.
- Full holdout 5%/20-session event: price-only Brier 0.1486, AUC 0.5309, top-decile precision 26.29%, recall 16.89%, FPR 8.74%; price+COT Brier 0.1578, AUC 0.5267, precision 13.40%, recall 8.61%, FPR 10.26%.
- Full holdout 8%/60-session event: price-only Brier 0.1530, AUC 0.5500, precision 22.68%, recall 13.06%, FPR 9.36%; price+COT Brier 0.1853, AUC 0.4131, precision 9.28%, recall 5.34%, FPR 10.99%.
- Brier worsened in every reported month-end and subperiod comparison. In the top predicted-risk decile, price+COT mean predicted probabilities were 57.0% vs 13.4% observed for the 5% event, and 58.3% vs 9.3% observed for the 8% event; the COT augmentation substantially worsened upper-tail overconfidence.
- Final reproducibility workflow run 50148674114 succeeded; artifact 17161150180; ZIP SHA-256 832e19686e9ebe29e972bca6ad3627ca53696399d941d09a19875a35f1b1dcb7. It includes raw CFTC JSON, metadata, normalized CSV, validation summary, per-report features, daily aligned panel, predictions, metrics, subperiod/month-end diagnostics, and calibration deciles.
- Result report: research/CFTC_TFF_POSITIONING_SCREEN_RESULTS_2026-12-17.md (commit 9ac64584d86202884865815f1348b047d5769620).
- Reproducible scripts/workflows: research/cftc_tff_retrieve_validate.py; research/cftc_tff_incremental_screen.py; .github/workflows/cftc-tff-retrieve-validate.yml; .github/workflows/cftc-tff-incremental-screen.yml.
- Decision: **NOT PROMOTED; close this feature definition.** No portfolio backtest is authorized or warranted. Do not tune variants against this holdout. Leading Candidates A and B remain frozen and unchanged.


## 2026-12-17 — AAII weekly sentiment incremental screen completed: NOT PROMOTED

- AAII historical XLS was successfully retrieved without credentials or paid membership from https://www.aaii.com/files/surveys/sentiment.xls. Workbook SHA-256 e96051b03a7d8b1b46eef6b01b18cfffdd61062c0ed098524025a09c28fff02c.
- Workbook audit: run 50149403433, artifact 17161440415, ZIP SHA-256 3272451bb3e8ca6b8c876ec66ab366b3139d189a87f6bbb0e93dcf335aa023fd. The SENTIMENT sheet has 2,057 dated rows across 1987-06-26 to 2026-12-17; main test uses 1,041 online-era weekly reports from 2007-01-04 to 2026-12-17. No missing sentiment percentages in the main sample.
- AAII's survey moved from mailed random sample to online member voting around 2000. Main test excludes pre-2000. AAII says survey results are published Thursday mornings; feature availability is conservatively delayed to the next XNYS session strictly after reported date.
- One 14-day gap, 2021-01-07 to 2021-01-21, corresponds to the AAII-documented software error preventing tabulation of the survey period ending 2021-01-13. No synthetic weekly observation was inserted; the last actually published value remains the as-of reading until the next report.
- Four fixed features: bullish share, bearish share, four-report change in bullish share, four-report change in bearish share. Workbook full-history averages, standard deviations, and other derived fields were ignored.
- Exact audited SPY panel reused (CSV SHA-256 7d3e87cdf7b94478e58737252c63c81740bed7a8792df8cd5a1f4a174c0537f6). Matched training sample 2008-01-02–2018-09-28 (2,706 observations); holdout 2019-01-02–2026-09-18 (1,939 observations).
- Full holdout 5%/20-session event: price-only Brier 0.13240, AUC 0.65755, top-decile precision 28.35%, recall 18.21%, FPR 8.49%; price+AAII Brier 0.13817, AUC 0.58151, precision 25.26%, recall 16.23%, FPR 8.86%.
- Full holdout 8%/60-session event: price-only Brier 0.14782, AUC 0.62055, precision 24.23%, recall 13.95%, FPR 9.18%; price+AAII Brier 0.14760, AUC 0.61723, precision 25.26%, recall 14.54%, FPR 9.05%.
- The tiny 8% target Brier improvement (0.00022) is offset by lower AUC and lack of stability: month-end and 2023+ diagnostics worsen; only 2019-2022 is modestly better. The 5% target deteriorates across all diagnostics.
- Final screen run 50150219844 succeeded; artifact 17160642387; ZIP SHA-256 55bbd7585c615fdc2d6e96204a783931f316d9de18e0db636989453a37359232.
- Reports: research/AAII_SENTIMENT_DATA_READINESS_2026-12-17.md (commit 6dd526190f6c43746c810d6b2afc2ebe7de32758); research/AAII_SENTIMENT_INCREMENTAL_SCREEN_RESULTS_2026-12-17.md (commit 44f7b260a8a1bef7cd8a789f03e354e268962b62).
- Reproducible scripts/workflows: research/aaii_historical_data_access_probe.py; research/aaii_historical_sentiment_audit.py; research/aaii_sentiment_incremental_screen.py; .github/workflows/aaii-historical-data-access-probe.yml; .github/workflows/aaii-historical-sentiment-audit.yml; .github/workflows/aaii-sentiment-incremental-screen.yml.
- Decision: **NOT PROMOTED / close this feature definition.** Do not sweep alternative AAII feature sets or run a portfolio backtest. Leading Candidates A and B remain frozen.


## 2026-12-17 — CBOE index put/call ratio screen completed: NOT PROMOTED

- Data gate passed. Official CBOE legacy indexpc.csv covered 2006-11-01 through 2019-10-04 (3,253 rows); official dated daily JSON covered 2019-10-07 through 2026-12-15 (1,808/1,808 expected XNYS sessions successful). Combined series has 5,061 XNYS sessions, no missing dates, no extra dates, no duplicates, and no zero/invalid ratios. Ratio range 0.35–3.50.
- Legacy CSV SHA-256 d619345a5ad883c5180ade2e04fd152b463991325bb2001851038b1ce5baa805; normalized combined CSV SHA-256 239179f6660c92c4a8674c6e70efb9334594dbb8020302538bf9d387e3953819; raw daily JSONL SHA-256 c3ea9f51efcabd0da0ac04d00569d47f1130f054883dfc56755e781b8f880219.
- Final data audit run 50151749354; artifact 17160698146; ZIP SHA-256 bd0a28d87c56cbe6b01234bc83ffae79425d68a69fc3fc8a6ae88140f91e261d. The artifact contains the legacy CSV, normalized combined series, validation summary, and 1,808 raw JSON responses.
- CBOE legacy source notes a volume-methodology break on 2012-06-01 (cleared OCC volume through 2012-05-31, preliminary reported volume thereafter). Pre-2012-06-01 data excluded from model. The 2019-10 source transition has no overlapping business day for reconciliation; CBOE data are exchange-specific and CBOE disclaims guaranteed accuracy.
- Frozen challenger used only CBOE INDEX PUT/CALL RATIO: five-session trailing mean and five-session absolute change. Availability is next XNYS session open after trade date.
- Matched training sample 2012-06-11–2018-09-28 (1,587 observations); holdout 2019-01-02–2026-09-18 (1,939 observations). Price-only and price-plus-CBOE use identical rows; StandardScaler fit on training only; L2 logistic regression C=1.0; top-decile alert budget fixed.
- Full holdout 5%/20-session event: price-only Brier 0.13964, AUC 0.49622, top-decile precision 16.49%, recall 10.60%, FPR 9.90%; price+CBOE Brier 0.14024, AUC 0.49780, precision 19.07%, recall 12.25%, FPR 9.59%.
- Full holdout 8%/60-session event: price-only Brier 0.15466, AUC 0.50105, precision 22.68%, recall 13.06%, FPR 9.36%; price+CBOE Brier 0.15707, AUC 0.44997, precision 9.28%, recall 5.34%, FPR 10.99%.
- The 5% target's top-decile precision/recall rose modestly but Brier worsened and AUC was essentially flat; the 8% target deteriorated materially. Month-end and subperiod results are not robust.
- Final screen run 50152848164; artifact 17162556737; ZIP SHA-256 3c4c64f97523e3838cb9f92c61fe9f853dba51039c31e3be0789bdbe2cdabadd.
- Reports: research/CBOE_INDEX_PUT_CALL_DATA_READINESS_2026-12-17.md (commit c46c4c1282db68776827f104038109c57ef447bd); research/CBOE_INDEX_PUT_CALL_SCREEN_RESULTS_2026-12-17.md (commit ddf2052a71f581b52f24c390ead229502c5f0e33); preregistration research/CBOE_INDEX_PUT_CALL_SCREEN_SPEC_2026-12-17.md.
- Scripts/workflows: research/cboe_index_put_call_retrieve_audit.py; research/cboe_index_put_call_incremental_screen.py; .github/workflows/cboe-index-put-call-audit.yml; .github/workflows/cboe-index-put-call-incremental-screen.yml.
- Decision: **NOT PROMOTED / close this feature definition.** Do not tune alternate ratios, windows, or thresholds; no portfolio backtest. Leading Candidates A and B remain frozen.


## 2026-12-17 — NAAIM Exposure Index: DATA-BLOCKED / NOT TESTED

- NAAIM is a relevant professional-manager equity exposure survey, with weekly Wednesday reports on a -200% to +200% scale.
- NAAIM's official page now provides only three-month-delayed public data; current values and more than 20 years of history are subscription-only for non-members. The FAQ confirms non-member subscriptions and API access are paid. Current NAAIM members retain complimentary access.
- The public embedded table exposes only a limited delayed recent history (approximately 2.5 years), insufficient for the frozen training/holdout test. The chart iframe did not expose a downloadable full-history dataset.
- No paid subscription or third-party paid API was used. Do not infer missing history from charts or third-party snippets.
- Assessment: research/NAAIM_EXPOSURE_INDEX_DATA_AVAILABILITY_2026-12-17.md (commit 1f23d9e6a5).
- Official sources: https://naaim.org/programs/naaim-exposure-index/ and https://naaim.org/programs/naaim-exposure-index/faqs/.
- Status: **DATA-BLOCKED / NOT TESTED**. Reassess only if a lawful full-history export is supplied or paid access is explicitly authorized. Leading Candidates A and B remain frozen.


## 2026-12-17 — CBOE SKEW Index screen completed: NOT PROMOTED

- Official CBOE SKEW history file downloaded and audited. 9,292 rows, 1990-01-02–2026-12-16; normalized source SHA-256 a918b97b1786f7416c23351a71b98fa424d2ae30f4d127265e9b8a32d5cd059e; original source SHA-256 1ec2fb82681a3281fc7bc18ab97e47ffadfa43f1b25940d7e482ffde65e10746.
- Post-2007 series: 5,016 rows, 2007-01-03–2026-12-16. Five isolated missing XNYS sessions: 2011-02-09, 2017-09-14, 2018-12-03, 2019-07-05, 2024-11-29. Raw source left unchanged; daily as-of panel carries the last published close for one session only and marks stale. One 13-calendar-day gap in 2000 is before the model sample. Audit status PASS_WITH_REVIEW.
- Audit run 50154198949; artifact 17161958111; ZIP SHA-256 43ac28247284e813f4caa264f4d4f6ed0c85f613b1ca6e2c2b4c6ad67c150154.
- Frozen features: 5-session mean of latest available SKEW close and 5-session absolute change. Daily close available next XNYS session open.
- Matched training 2008-01-02–2018-09-28 (2,706 observations); holdout 2019-01-02–2026-09-18 (1,939 observations). Same price-only baseline, same dates, same targets; StandardScaler training only; L2 logistic C=1; fixed top-decile alert budget.
- Full holdout 5%/20-session: price-only Brier 0.13240, AUC 0.65755, precision 28.35%, recall 18.21%, FPR 8.49%; price+SKEW Brier 0.13245, AUC 0.64103, precision 27.84%, recall 17.88%, FPR 8.55%.
- Full holdout 8%/60-session: price-only Brier 0.14782, AUC 0.62055, precision 24.23%, recall 13.95%, FPR 9.18%; price+SKEW Brier 0.15392, AUC 0.54512, precision 18.56%, recall 10.68%, FPR 9.86%.
- Both targets and all subperiod/month-end diagnostics worsened; 8% target materially worsened. No portfolio backtest.
- Important methodology caveat: CBOE's 2025 consultation results stated that SKEW methodology modification was appropriate and further work would follow. Its Oct 5, 2026 second consultation proposed a new method and restatement from 2013-01-22. No final implementation/effective-date notice was found in official sources checked as of 2026-12-17. Future restatement may create a structural break. Official docs: https://cdn.cboe.com/resources/release_notes/2025/Consultation-Results-Regarding-Proposed-Changes-to-the-Cboe-SKEW-Index-SKEW-.pdf and https://cdn.cboe.com/resources/release_notes/2026/Consultation-Regarding-Proposed-Changes-to-the-Cboe-SKEW-Index-Part-2.pdf.
- Screen run 50154712844; artifact 17162529230; ZIP SHA-256 eac5760212f63491a4b14d497fe447036495ef882997cf86e9429fd6a2bccfa6.
- Reports: research/CBOE_SKEW_DATA_READINESS_2026-12-17.md (commit 2a6d36dcf83f39a3b4d2e99535ce065ba9d79d74); research/CBOE_SKEW_SCREEN_RESULTS_2026-12-17.md (commit 5f7b41787d8244fd85e710994e4780cee2a89f7c); preregistration research/CBOE_SKEW_SCREEN_SPEC_2026-12-17.md.
- Scripts/workflows: research/cboe_skew_retrieve_audit.py; research/cboe_skew_incremental_screen.py; .github/workflows/cboe-skew-audit.yml; .github/workflows/cboe-skew-incremental-screen.yml.
- Decision: **NOT PROMOTED / close this feature definition.** No thresholds or feature sweeps, no portfolio backtest. Leading Candidates A and B remain frozen.


## 2026-12-17 — CBOE VVIX incremental screen completed: NOT PROMOTED

- Official CBOE VVIX history file: 5,169 rows, 2006-03-06–2026-12-16. Original source SHA-256 7ad47959e57548c4f1241c16b8c954df3da35dbf2b5aada061626e86f359d011; normalized CSV SHA-256 5c39fca761cf4f525247b91f388e82d66714b100c5a1d16c1fb69195348bb67a.
- Post-2007: 5,019 rows, 2007-01-03–2026-12-16. Two isolated missing XNYS sessions: 2010-11-11 and 2013-05-13. Raw source unchanged; last published close carried forward for one session only in as-of panel, with stale flag. Audit status PASS_WITH_REVIEW.
- Data audit run 50155429680; artifact 17161559328; ZIP SHA-256 e405c821403486017c27187816db399101f2ce282073940af3ba15d1930a35b4.
- Frozen features: five-session mean of latest available VVIX close and five-session absolute change. Daily close available next XNYS session open.
- Matched training 2008-01-02–2018-09-28 (2,706 observations); holdout 2019-01-02–2026-09-18 (1,939 observations). Same price-only baseline, same rows/targets; StandardScaler training only; L2 logistic C=1; fixed top-decile alert budget.
- Full holdout 5%/20-session: price-only Brier 0.13240, AUC 0.65755, precision 28.35%, recall 18.21%, FPR 8.49%; price+VVIX Brier 0.13274, AUC 0.65934, precision 26.29%, recall 16.89%, FPR 8.74%.
- Full holdout 8%/60-session: price-only Brier 0.14782, AUC 0.62055, precision 24.23%, recall 13.95%, FPR 9.18%; price+VVIX Brier 0.14875, AUC 0.59705, precision 19.59%, recall 11.28%, FPR 9.74%.
- 5% target shows a negligible AUC lift offset by worse Brier and top-decile precision/recall; 8% target deteriorates on every principal metric. Subperiod diagnostics are not robust.
- Screen run 50155677780; artifact 17164105195; ZIP SHA-256 0301188ca1c85ad4567378e8a5a7b378c889b4b6452f62583883b5c30778501e.
- Reports: research/CBOE_VVIX_DATA_READINESS_2026-12-17.md (commit 39d62d9567720f7210d80de9094788bcba120b6d); research/CBOE_VVIX_SCREEN_RESULTS_2026-12-17.md (commit 17bbdb8dcbfe4d0e0844318f569b0519d4f665d0); preregistration research/CBOE_VVIX_SCREEN_SPEC_2026-12-17.md.
- Scripts/workflows: research/cboe_vvix_retrieve_audit.py; research/cboe_vvix_incremental_screen.py; .github/workflows/cboe-vvix-audit.yml; .github/workflows/cboe-vvix-incremental-screen.yml.
- Decision: **NOT PROMOTED / close this feature definition.** No alternative windows or VVIX/VIX ratios tested; no portfolio backtest. Leading Candidates A and B remain frozen.


## 2026-12-17 — VIX-implied minus realized-variance screen completed: NOT PROMOTED

- Official CBOE VIX history retrieved: 9,339 rows, 1990-01-02–2026-12-16; source SHA-256 402538483cd50855371517550f0af31fdc036a1ee2659d251b4fbe5bc20ece35. The file contains 34 non-XNYS dates (mostly U.S. market holidays); these were preserved in raw history but excluded from the SPY-aligned panel.
- Post-2007 CBOE history has 5,021 XNYS sessions, 2007-01-03–2026-12-16, with no missing XNYS dates. XNYS-only model CSV SHA-256 60a26903e3a6a8a523d1323c05df862f041c0dba1d413ca35c1d7084edb3ac65.
- Data audit run 50156795416; artifact 17163648041; ZIP SHA-256 d9537de3f5a66bb085f9430f58de888a0c5db77bfee0313cafdf686854551633.
- FRED VIXCLS cross-check was attempted but timed out at the public FRED host; no FRED values used. CBOE remains the primary source.
- Frozen features: VIX-implied annualized variance (VIX/100)^2 minus 21-session annualized SPY realized variance (rolling sample variance of adjusted-close log returns * 252); five-session mean and five-session absolute change. Both features shifted to next XNYS session.
- Matched training 2008-01-02–2018-09-28 (2,706 observations); holdout 2019-01-02–2026-09-18 (1,939 observations). Same price-only baseline and rows; StandardScaler training only; L2 logistic C=1; fixed top-decile alert budget.
- Full holdout 5%/20-session: price-only Brier 0.13240, AUC 0.65755, precision 28.35%, recall 18.21%, FPR 8.49%; price+VRP Brier 0.13183, AUC 0.65802, precision 26.29%, recall 16.89%, FPR 8.74%.
- Full holdout 8%/60-session: price-only Brier 0.14782, AUC 0.62055, precision 24.23%, recall 13.95%, FPR 9.18%; price+VRP Brier 0.15338, AUC 0.63913, precision 19.59%, recall 11.28%, FPR 9.74%.
- The 5% target shows negligible Brier/AUC improvement offset by worse top-decile performance. The 8% target's AUC improves but Brier and top-decile metrics worsen materially. Not robust; no portfolio backtest.
- Screen run 50157056846; artifact 17164720612; ZIP SHA-256 4653fc1c1a00c0eff4bcf09dba0ed231f0274dec259769e43e5f1d6ce54b108e.
- Reports: research/CBOE_VIX_VRP_DATA_READINESS_2026-12-17.md (commit 8abbdd7e5ad7a24e3398b41d336335c5448346f8); research/CBOE_VIX_VRP_SCREEN_RESULTS_2026-12-17.md (commit d3cb9b77a4875f6f1ad460e6a8dddc32deeb62d2); preregistration research/CBOE_VIX_REALIZED_VARIANCE_SCREEN_SPEC_2026-12-17.md.
- Scripts/workflows: research/cboe_vix_retrieve_audit.py; research/cboe_vix_fred_crosscheck.py; research/cboe_vix_vrp_incremental_screen.py; .github/workflows/cboe-vix-audit.yml; .github/workflows/cboe-vix-fred-crosscheck.yml; .github/workflows/cboe-vix-vrp-incremental-screen.yml.
- Decision: **NOT PROMOTED / close this feature definition.** Do not tune alternative realized-volatility windows or VRP thresholds; no portfolio backtest. Leading Candidates A and B remain frozen.


## 2026-12-17 — NYSE advance/decline and new-high/new-low breadth: DATA-BLOCKED

- A daily NYSE breadth challenger (A/D line, new-high/new-low measures) was considered because it directly addresses breadth divergence.
- Free Unicorn archive states historical data are available only through 2020-02-10 and that updates stopped because upstream data sources ceased providing the data or accepting server-side requests. Its own documentation warns that vendors disagree on advancing/declining definitions, issue universes, and unchanged thresholds; 52-week highs/lows began only 2005-11-27; volume history has a scale break from 2002-06-21.
- McClellan Financial and Pinnacle Data provide historical breadth archives only as paid products. No paid data authorized.
- A partial pre-2020 test would not cover the required 2023+ holdout and cannot be repaired with current snapshots. No model test run.
- Assessment: research/NYSE_BREADTH_DATA_AVAILABILITY_2026-12-17.md (commit 1d74a0).
- Status: **DATA-BLOCKED / NOT TESTED**. Reopen only with a complete consistent historical export or explicit paid-data authorization. Leading Candidates A and B remain frozen.


## 2026-12-17 — NY Fed ACM 10-year term premium screen completed: NOT PROMOTED

- Official NY Fed ACM workbook downloaded. Workbook SHA-256 726f633a54664b4aa4e46961420ff209c69d4a0cadda68fa174ac735cb3f6464; normalized ACM Daily CSV SHA-256 61d03722eebd5af018d681c207ef8022e63b951f57d36906864da93410182b27. 16,341 daily rows, 1961-06-14–2026-12-16; ACMTP10 range -1.6658 to +5.2802 percentage points.
- Post-2007: 4,994 source rows, 2007-01-02–2026-12-16. Treasury-data calendar differs from XNYS: 38 XNYS sessions have no same-day ACM observation and 11 ACM source dates fall outside XNYS. Preserve all source rows; map each source observation to the next XNYS open; if multiple source dates map to one XNYS session, use the latest source date; carry forward last estimate on XNYS sessions with no new observation, stale flag retained. Max as-of age four calendar days.
- Data audit run 50158018132; artifact 17164563426; ZIP SHA-256 ec210d2ac4cab430e850e91ee5a75317cc1354406ee9299f6b40de741e6eb1db.
- Frozen features: five-session mean of latest available ACMTP10 and 21-session change. Training 2008-01-02–2018-09-28 (2,706 obs); holdout 2019-01-02–2026-09-18 (1,939 obs). Matched price-only comparator; StandardScaler training only; L2 logistic C=1; fixed top-decile alert budget.
- Full holdout 5%/20-session: price-only Brier 0.13240, AUC 0.65755, precision 28.35%, recall 18.21%, FPR 8.49%; price+ACM Brier 0.13607, AUC 0.56868, precision 32.47%, recall 20.86%, FPR 8.00%. Top-decile alert set improved but overall AUC/Brier deteriorated sharply.
- Full holdout 8%/60-session: price-only Brier 0.14782, AUC 0.62055, precision 24.23%, recall 13.95%, FPR 9.18%; price+ACM Brier 0.14863, AUC 0.59356, precision 24.74%, recall 14.24%, FPR 9.11%. Negligible top-decile improvement with worse overall metrics.
- Stability diagnostics inconsistent; 5% AUC worsens in month-end, 2019-2022 and 2023+; 8% 2023+ AUC improves but month-end and 2019-2022 worsen. No portfolio test.
- Critical caveat: ACMTP10 is a model estimate and the workbook is a current historical snapshot, not a point-in-time vintage archive. The NY Fed says these are not official estimates of the Bank, its President, the Federal Reserve System, or the FOMC.
- Screen run 50158387648; artifact 17163054859; ZIP SHA-256 cfd32441d51a6428186502548e76824134eb883efeb0c1fcc7c8d341ca85182e.
- Reports: research/ACM_TERM_PREMIUM_DATA_READINESS_2026-12-17.md (commit d657d5e46bf884f65c1f65b71327ddb43d0b48ef); research/ACM_TERM_PREMIUM_SCREEN_RESULTS_2026-12-17.md (commit 26dcf206b3c756729c9b64876a712136d0e07163); preregistration research/ACM_TERM_PREMIUM_SCREEN_SPEC_2026-12-17.md.
- Scripts/workflows: research/acm_term_premium_retrieve_audit.py; research/acm_term_premium_incremental_screen.py; .github/workflows/acm-term-premium-audit.yml; .github/workflows/acm-term-premium-incremental-screen.yml.
- Decision: **NOT PROMOTED / close this feature definition.** No maturity or threshold sweeps; no portfolio backtest. Leading Candidates A and B remain frozen.


## 2026-12-17 — CBOE SKEW incremental screen completed: NOT PROMOTED

- Official CBOE SKEW history retrieved: 9,292 observations, 1990-01-02 through 2026-12-16; normalized CSV SHA-256 a918b97b1786f7416c23351a71b98fa424d2ae30f4d127265e9b8a32d5cd059e.
- Five isolated post-2007 single-session omissions (2011-02-09, 2017-09-14, 2018-12-03, 2019-07-05, 2024-11-29) are carried forward for one session only in the as-of panel with stale flags. Raw source unchanged. A 13-day gap in 2000 precedes model sample.
- CBOE closes available next XNYS session open. Source is current snapshot; no historical vintage archive.
- Frozen features: five-session trailing mean of available SKEW and five-session absolute change. No alternate windows or thresholds.
- Matched train 2008-01-02–2018-09-28 (2,706 rows); holdout 2019-01-02–2026-09-18 (1,939 rows). Same fixed price-only features, matched rows, scaler fit on train only, L2 logistic C=1.0, top-decile alert budget.
- 5%/20-session target: price-only Brier/AUC 0.13240/0.65755; price+SKEW 0.13245/0.64103. Precision/recall fall from 28.35%/18.21% to 27.84%/17.88%.
- 8%/60-session target: price-only Brier/AUC 0.14782/0.62055; price+SKEW 0.15392/0.54512. Precision/recall fall from 24.23%/13.95% to 18.56%/10.68%.
- Both targets worsen on Brier and AUC in all reported month-end, 2019-2022 and 2023+ stability samples.
- Report: research/CBOE_SKEW_SCREEN_RESULTS_2026-12-17.md (commit 3c9711543ac1597909076b33661dcaaf70750b76); preregistration research/CBOE_SKEW_SCREEN_SPEC_2026-12-17.md.
- Audit run 50154198949; artifact 17161958111. Screen run 50154712844; artifact 17162529230; ZIP SHA-256 eac5760212f63491a4b14d497fe447036495ef882997cf86e9429fd6a2bccfa6.
- Scripts/workflows: research/cboe_skew_retrieve_audit.py; research/cboe_skew_incremental_screen.py; .github/workflows/cboe-skew-audit.yml; .github/workflows/cboe-skew-incremental-screen.yml.
- Decision: **NOT PROMOTED / close feature definition**. No portfolio backtest; do not tune against holdout. Leading Candidates A and B unchanged.


## 2026-12-18 — Independent CFTC TFF source re-audit

- A separate retrieval of official TFF Futures Only dataset gpe5-46if independently confirmed the canonical screen input: 855 E-mini S&P 500 reports, 2010-07-27 through 2026-12-08; 855 unique dates; no null required position values, nonpositive OI, negative position counts, contract identity mismatches, or gaps longer than 8 calendar days.
- Independent audit run 50317691461; artifact 17235971045; ZIP SHA-256 17a03b1a5eede7897ac5a4c018100e41b34dc99919410a565e741e42adcea82b.
- This was a source-integrity cross-check only. It did not rerun or alter the already completed CFTC predictive screen. The original model input hash remains 16e345c42c7dc74f33e9cf97bf04ba784ad7ab00e4674bb5604891e7005715a0.
- Updated result report: research/CFTC_TFF_POSITIONING_SCREEN_RESULTS_2026-12-17.md (commit a66a88ebbddcc1c906d78aa75e3cb02a0586b985).


## 2026-12-18 — CBOE Equity put/call exploratory screen completed: NOT PROMOTED

- Official CBOE legacy Equity Volume and Put/Call Ratio CSV plus the existing audited daily-options JSON archive form a continuous 5,061-XNYS-session series, 2006-11-01–2026-12-15. No duplicate, missing or extra XNYS dates. Combined equity ratio CSV SHA-256 95dd869cf3fcddcecc3746a35cf63d5f298a5ac82a84e719d8b37c051ace3b70.
- The CBOE legacy source documents an equity-volume definition change effective 2012-06-11; all pre-break data excluded. Daily ratios are available at the next XNYS session open. Legacy and current API sources have no overlap date; CBOE disclaims guaranteed accuracy.
- Important disclosure: exploratory pilot, not preregistered before initial calculation. No feature/threshold tuning was performed; results are not confirmatory.
- Features: five-session mean of CBOE EQUITY PUT/CALL RATIO and five-session absolute change. Same price-only comparator, matched rows, scaler/training-only, L2 logistic C=1.0 and fixed top-decile alert budget.
- Training 2012-06-19–2018-09-28 (1,581 rows); holdout 2019-01-02–2026-09-18 (1,939 rows).
- 5%/20-session target: price-only Brier/AUC 0.13949/0.49893; price+equity-PCR 0.13884/0.50329. Full holdout top-decile precision/recall improve 16.49%/10.60% to 21.13%/13.58%, but absolute AUC remains near random; month-end and 2023+ stability diagnostics worsen.
- 8%/60-session target: price-only Brier/AUC 0.15453/0.50184; price+equity-PCR 0.16392/0.40943. Precision/recall fall 22.68%/13.06% to 6.19%/3.56%, FPR rises 9.36% to 11.36%.
- Decision: **NOT PROMOTED / close this exploratory feature definition**. No portfolio backtest; no tuning against holdout; Leading Candidates A and B unchanged.
- Spec: research/CBOE_EQUITY_PUT_CALL_EXPLORATORY_SPEC_2026-12-18.md; data readiness: research/CBOE_EQUITY_PUT_CALL_DATA_READINESS_2026-12-18.md; results: research/CBOE_EQUITY_PUT_CALL_SCREEN_RESULTS_2026-12-18.md.
- Audit run 50318501328; artifact 17234334805; ZIP SHA-256 bb232c391e6d4b0b3083280697622ca52b761242460c07afd1784eabdc6af5eb. Screen run 50318569586; artifact 17235866927; ZIP SHA-256 4c673fb6d272d4df1eb8a46de1835bf417d6b1009a05f6a5f63661e4b4cd0b4a.
- Scripts/workflows: research/cboe_equity_put_call_retrieve_audit.py; research/cboe_equity_put_call_incremental_screen.py; .github/workflows/cboe-equity-put-call-audit.yml; .github/workflows/cboe-equity-put-call-incremental-screen.yml.


## 2026-12-18 — Consolidated challenger research synthesis

- Created research/CHALLENGER_RESEARCH_SYNTHESIS_2026-12-18.md (commit 82acc35009fa58cb823145855979859f03ed3970) to consolidate the recent completed predictive-warning screens and selected portfolio-variant results.
- No new indicator or overlay has demonstrated robust incremental value sufficient to justify a portfolio test against Leading Candidate A. The synthesis separates predictive-screen metrics from actual portfolio performance and records the main failure modes.
- Completed negative/mixed challengers include AAII, CFTC TFF, CBOE index/equity put-call, CBOE SKEW, VVIX, VIX-implied minus realized variance, ACM term premium, cross-asset risk appetite, SPY downside-volume distribution, Treasury yield curve, and RF2 recovery-failure variants.
- Data-blocked without a complete free point-in-time history: NYSE breadth, NAAIM full history, FINRA margin-debt vintages, LEI/OECD CLI vintages, and broad point-in-time earnings revisions.
- No rejected feature is to be tuned on its existing holdout. Leading Candidates A and B remain frozen and unchanged.
