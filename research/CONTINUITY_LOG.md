# Continuity Log — Leading Candidate A

## 2026-12-07 — Project reset and continuity recovery

- User instructed that the GDELT/ChatGPT Sentiment Indicator research arm be disregarded because it is lagging rather than leading. Status changed to ARCHIVED; do not poll or extend GDELT workflows. Preserve scripts, artifacts, and the corrected GDELT 2.1 archive-format workaround for audit history only.
- User directed a lookback to Dec 2 and requested removal of unnecessary tests from the active work queue, while preserving prior evidence and all resolved data workarounds.
- Recovered the model-name collision from the Dec 7 handoff: active Leading Candidate A is monthly SPY/XLU adjusted-close ratio momentum, 10 completed-month lookback; 100% SPY when the ratio rises; 75% IEF / 25% XLP otherwise; next common-session open; 5 bps per traded side; $100,000 standard start.
- Explicitly separated older SPY/BIL and SPY/IEF timing Candidate A labels, SPY/XLU/BIL A-E experiments, weekly staged exit/reentry models, and CNN/GDELT diagnostics from the active Leading Candidate A.
- Inspected the original ratio-momentum package directly (`xlu-ratio-momentum-results_2026-12-06.zip`, SHA-256 `c17ba0ba537facd9bd73d2e6c98dd9fddaf7ffa2669252b10df1ee1e270eba37`, run `47709090615`, artifact `16012188418`). The active 75/25 IEF/XLP row over 2007-01-03–2026-12-03 (5,012 observations) reports at 5 bps: $886,913.76 ending, 11.5825% CAGR, -17.3093% max DD; at 10 bps: $860,662.70 ending, 11.4143% CAGR, -17.3093% max DD. The SPY B&H row in that artifact is 0 bps ($749,938.50, 10.6465% CAGR, -55.2014% max DD), so benchmark cost parity must be disclosed. This remains a reported exploratory result using adjusted-open approximation, not a fully reconciled explicit-cashflow backtest.
- CNN filter diagnostic retained as completed/no adoption. CNN A matched baseline; B/C reduced ending value without improving max drawdown. Its separate buy-and-hold benchmark compounding error remains withdrawn pending a verified corrected artifact.
- Consolidated data-source, input, distribution, adjustment, engine, and artifact workarounds into `DATA_WORKAROUND_REGISTER.md`.
- Repository inventory verified: one connected user fork `kschuyler64-web/sp500-data`, parent `Johnbrick123/sp500-data`; branches observed: `main`, `cnn-leading-candidate-one`, `research/frozen-ae-input-validation`, `research/isolated-breadth-v21`, `research/public-sentiment-prototype`, `xlu-research-test`. Branch heads recorded in project handoff.
- Permanent continuity architecture: GitHub fork for versioned code/spec/manifests/workflow identifiers; ChatGPT Library for canonical handoff/log/register and raw/shared data/artifacts. Update both every working session.
- No new investment backtest was run in this reset. No model rule or allocation was changed. Next work waits for the user's next specific request and must be applied to frozen Leading Candidate A.

## 2026-12-07 — Leading Candidate A drawdown event review

- Retrieved and SHA-256 verified the original frozen active-model artifact `xlu-ratio-momentum-results_2026-12-06.zip` (run `47709090615`, artifact `16012188418`, hash `c17ba0ba537facd9bd73d2e6c98dd9fddaf7ffa2669252b10df1ee1e270eba37`). Used the exact active row `SPY_XLU10m_IEF75_XLP25` at 5 bps, not the separate SPY 10-month-SMA/BIL Candidate A from the Dec 7 A/E report.
- Reconstructed a dividend-reinvested SPY benchmark from the shared `SPY_XLU_BIL_explicit_cashflow_inputs_2007-05-30_2026-12-03.csv` file. The full-period Jan 3, 2007–Dec 3, 2026 benchmark reproduces the original package's SPY B&H result: $749,938.50 ending value, 10.6465% CAGR, -55.2014% max DD.
- Evaluated the frozen ten 9%+ closing-price decline episodes from Dec 2 notes, plus a separately reported Oct 2007–Mar 2009 GFC episode. Event-level results and allocation states are in `LEADING_CANDIDATE_A_DRAWDOWN_EVENT_REVIEW_2026-12-07.md`.
- Main conclusion: full-sample Candidate A reports $886,913.76 ending value and 11.5825% CAGR versus SPY's $749,938.50 and 10.6465%. However, from the Mar 9, 2009 trough to Dec 3, 2026, Candidate A returned +726.60% / 12.6471% CAGR versus SPY +1,392.89% / 16.4650% CAGR. The model's relative wealth advantage was principally created by avoiding the GFC collapse; its post-GFC compounding materially lagged.
- On equal $100,000 capital at the Mar 9, 2009 trough, the post-GFC growth multiples imply about $826,602 for Candidate A versus $1,492,893 for SPY by Dec 3, 2026. Candidate A's relative wealth advantage over SPY narrowed from 2.136x at the GFC trough to 1.183x by the end.
- Candidate A materially reduced losses in five of the frozen ten episodes (2015–16, 2018 Q4, COVID, 2022, 2025), but remained 100% SPY in the other five. Its maximum drawdown (-17.3093%) occurred in 2011, not during the GFC.
- Method caveat preserved: the active Candidate A artifact uses adjusted-open approximation, not the separate explicit-cashflow engine built for the historical SPY 10-month-SMA/BIL A/E study. This is a diagnostic event review, not a new validated active-model cashflow backtest. No signal, allocation, or execution rule changed.
- Repository report committed at `370c4daa6e3726191fadb6e78c9c90f4f195400a`.


## 2026-12-07 — QQQ monthly RSI leadership / SPY Restore Point challenger

- User authorized a simple month-end Restore Point: when the frozen Candidate A model is risk-on, hold QQQ only while QQQ's 14-month monthly Wilder RSI is strictly greater than SPY's; when QQQ RSI is equal to or below SPY, revert to SPY. The baseline's defensive 75% IEF / 25% XLP allocation overrides the overlay. Execute at next common-session open.
- Created isolated script research/qqq_monthly_rsi_restore_point.py, specification research/QQQ_RSI_RESTORE_POINT_TEST_SPEC_2026-12-07.md, and report research/QQQ_RSI_RESTORE_POINT_REPORT_2026-12-07.md.
- First run (47927170222 / artifact 16106773201) was discarded before reporting because it used pre-2007 SPY/XLU ratio history to initialize the baseline signal, unlike the frozen Candidate A in-sample warm-up. Corrected script uses pre-start history only for RSI initialization; Candidate A's 10-month signal lookback begins 2007-01-01, so first valid signal is 2007-11-30 and is executed 2007-12-03.
- Corrected workflow run 47927686642; artifact 16108861549; SHA-256 74f8b4149e0fd8d219b4404f19042b481cf94e478f82268aa492e81633844ee5; 5,012 common sessions from 2007-01-03 through 2026-12-03; 5 bps per traded side; $100,000 initial capital. Paired baseline exactly reproduces Candidate A.
- Candidate A: $886,913.76 ending, 11.5825% CAGR, -17.3093% max DD, 12.2825% volatility, Sharpe 0.9552, turnover 60, 30 allocation changes.
- QQQ Restore Point challenger: $1,024,723.30 ending, 12.3947% CAGR, -19.0680% max DD, 14.1864% volatility, Sharpe 0.8960, turnover 86, 43 allocation changes. Ending wealth +$137,809.54 (+15.54%), CAGR +0.8122 pp, max DD worsened by 1.7587 pp, volatility +1.9039 pp, Sharpe down 0.0592.
- Defensive exposure unchanged (37.51% of sessions). QQQ held 41.18%, SPY 21.31%. QQQ RSI led in 98 of 140 valid risk-on month-end observations. Seven QQQ-to-SPY Restore Point executions: 2012-11-01, 2014-04-01, 2017-07-03, 2022-02-01, 2023-05-01, 2024-08-01, 2026-08-03.
- Great Recession result identical to Candidate A: -4.31% portfolio return, -9.92% worst interval DD; base model was defensive from 2007-12-03 through trough.
- Ten 9%+ declines: QQQ return better in two, worse in three, same in five; notably worse in 2018 Q4 and 2022. The simple Restore Point raised growth but did not improve risk-adjusted performance or drawdown protection. Do not promote automatically; active Leading Candidate A remains frozen.
- Engine caveat: adjusted-open approximation, not explicit distribution cashflow ledger. Full report records event-level returns, DD, allocations, and source limitations.

## 2026-12-08 — QQQ RSI sizing diagnostic completed

- First manual run 48072566012 failed only during JSON serialization of tuple-keyed `source_counts` in `methodology.json`. Data retrieval, validation, and portfolio calculations had completed, but no artifact was uploaded. Fixed by stringifying composite source-count keys. Fix commit `6600442d56bb140f41e6b9bdfa26bfe96a858815`; script blob SHA `3d48c10e3e737a83e15dff3f7e93d69b2c36eedc`.
- Corrected workflow run `48073029405` succeeded; artifact `16173965560`, name `qqq-rsi-sizing-diagnostic`, 479,083 bytes, ZIP SHA-256 `c116d5b11ad01f18412288dd22c02b37d38bdd62709a0c602371d9ca1a303fb2`. All five output-file hashes independently matched `output_hashes.json`.
- The paired Candidate A control reproduced its established result: $886,913.76 ending value, 11.5825% CAGR, -17.3093% max DD, across 5,012 sessions 2007-01-03–2026-12-03 at $100k and 5 bps per traded side. Five tickers each had 5,012 expected XNYS sessions in the portfolio window; duplicate, null/nonpositive price, missing-session, and extra-session checks passed.
- Results: Candidate A $886,913.76 / 11.5825% CAGR / -17.3093% max DD / 12.2837% vol / Sharpe 0.9553 / turnover 60 / 30 changes. 100% QQQ $1,024,723.30 / 12.3947% / -19.0680% / 14.1878% / 0.8961 / 86 / 43. 50% QQQ + 50% SPY $960,378.61 / 12.0293% / -17.1934% / 13.0086% / 0.9399 / 73 / 43. 25% QQQ + 75% SPY $924,614.77 / 11.8160% / -16.5447% / 12.5833% / 0.9522 / 66.5 / 43.
- Versus A: 100% QQQ added $137,809.54 (+15.54%) and +0.8122 pp CAGR but worsened max DD by 1.7587 pp, volatility by 1.9041 pp, Sharpe by 0.0592. 50% QQQ added $73,464.85 (+8.28%) and +0.4468 pp CAGR; max DD was only 0.1159 pp shallower, volatility +0.7249 pp, Sharpe -0.0154. 25% QQQ added $37,701.01 (+4.25%) and +0.2335 pp CAGR; max DD was 0.7646 pp shallower, volatility +0.2996 pp, Sharpe -0.0031.
- Of 140 valid risk-on month-end observations, QQQ RSI led SPY in 98 (70%). Defensive exposure remained 37.51%. Partial-size variants each did better than A in two of 11 reviewed correction windows, worse in three, and the same in six; both were worse in 2018 Q4 and 2022, but losses were smaller than the 100% QQQ variant.
- Interpretation: 100% QQQ is not risk-adjusted improvement. 50% QQQ adds growth but offers essentially no max-DD improvement. 25% QQQ is the most balanced challenger in this fixed comparison: modestly higher CAGR/wealth, 0.76 pp shallower max DD, modest volatility increase, and nearly unchanged Sharpe. Advantage is small and historical only.
- Caveat: same adjusted-open approximation (adjusted_open = raw_open × adjusted_close / raw_close), not a fully reconciled explicit distribution cashflow ledger. Monthly signal export labels final incomplete December 2026 partial month; no trade from it occurs in the tested window ending Dec 3, but subsequent exports should mark/drop it.
- No QQQ sizing is adopted. Leading Candidate A remains frozen. No additional weights are to be optimized on this same sample. Report: `research/QQQ_RSI_SIZING_DIAGNOSTIC_REPORT_2026-12-08.md`. Artifact and report are linked in that report.


## 2026-12-08 — QQQ issuer distribution-source work

- Located Invesco's official QQQ product page, which publishes ex-date, record date, pay date, per-share distribution amount, and distribution character (ordinary income, capital gains, return of capital).
- Identified a public, keyless Invesco JSON API used by an independently maintained open-source connector. Its documented route resolves the ETF ticker to CUSIP through Invesco's product catalog, then retrieves `/cache/v1/accounts/en_US/shareclasses/{CUSIP}/distribution?idType=cusip&productType=ETF&loadType=initial`.
- Added `research/qqq_invesco_distribution_audit.py` and manual workflow `.github/workflows/qqq_invesco_distribution_audit.yml`. Commits: `85f0ad756179bc2663c184a140b019850dd016b6` (script), `29c8c85fb182b924e701fc2bfbc0a4af83d192db` (workflow).
- Workflow is prepared but has NOT been run. It preserves the raw issuer API response and emits a normalized CSV and SHA-256 manifest. User must manually dispatch the workflow from GitHub Actions; do not claim the ledger is retrieved or validated until its artifact is inspected.
- Official product-page source: https://www.invesco.com/us/en/financial-products/etfs/invesco-qqq-trust-series-1.html. API implementation reference: https://github.com/Query-farm/vgi-etf-invesco (third-party connector documentation; the data endpoint itself is Invesco's public API).
- Next: dispatch and inspect the QQQ audit artifact; reconcile its full date/amount series with the Invesco page and secondary histories; separately finish SPY official-source reconciliation; then construct and run the paired explicit-cashflow engine. Candidate A remains frozen; 25% QQQ remains a challenger only.


## 2026-12-08 — QQQ Invesco audit first dispatch failure and fix

- Manual workflow runs `48075758477` and `48075798753` both failed at the initial `/product/search` catalog request with HTTP 406; dependency setup succeeded, the distribution endpoint was never reached, and no artifact was uploaded.
- Root cause identified from the independent connector's live client implementation: Invesco's edge WAF rejects spoofed browser User-Agents (since Nov 2026), requires an identifying non-browser User-Agent plus `Referer: https://www.invesco.com/`, and may cache 406 responses by exact URL. The first version sent a Chrome-like UA and omitted Referer.
- Corrected `research/qqq_invesco_distribution_audit.py` to send the required identifying UA, Accept header and Referer, rotate query parameter order on 406 to bypass a poisoned CDN cache key, and retry transient 5xx responses. Fix commit `74acd55b2cf3040c857dcc138a63d234bae6f917`.
- The corrected workflow has NOT yet been rerun. Next action: manually rerun workflow and inspect artifact; do not infer API access success from the code fix alone.


## 2026-12-08 — QQQ issuer ledger succeeded; SPY issuer probe queued

- Corrected QQQ Invesco workflow completed successfully twice (runs 48076265340 and 48076306870). Inspected run #4 job logs and artifact 16173488564. The identifying User-Agent/Referer/query-rotation correction worked; catalog and distribution endpoint returned successfully.
- Retrieved Invesco QQQ official ledger: 89 unique distributions, 2003-12-24 to 2026-09-21; no missing ex-dates, amounts, record dates or pay dates. CSV SHA c10b971789727aba9001831e3c053b16d6b6b7d4811574226914a6cad69cfd05; raw JSON SHA 25807607a7def041ee754a1ba9bce47cad78197213ad115095226712cd9a9ea7. Artifact SHA 069c6f0e91068810da42e14b862b8e0d2da684f12af34d24f2ee6104348900bc.
- Anomaly flagged, not reclassified: 2023-12-27 total distribution $0.21584; ordinary income field zero, other tax-character fields blank. Issuer total amount retained.
- Ledger CSV, raw response, manifest and ZIP uploaded to Library /Investment_Research/.
- Next cashflow-data task: retrieve and inspect SPY issuer distribution history. State Street's public SSGA endpoint is documented in the independent SPDR updater. Added probe script and workflow (script commit 345bb9398f0f84712b13eef070e29d9422452004, workflow commit 1897cd8e6d8584b7b343ad09c6d0b85f970950ea). User must manually run https://github.com/kschuyler64-web/sp500-data/actions/workflows/spy_ssga_distribution_probe.yml; then inspect its raw response/schema artifact before writing a normalizer.
- Active Leading Candidate A remains unchanged. The QQQ 25% variant remains only a challenger. No backtest or allocation conclusion has changed; explicit distribution cashflow engine has not yet been run.


## 2026-12-08 — SPY State Street issuer ledger retrieved

- User confirmed the SPY schema-probe workflow was complete. Found run 48077013864 (success), artifact 16174812522. The State Street endpoint returned HTTP 200 with 136 records, covering 1993-03-19 through 2026-09-18.
- Inspected raw response and manifest; fields are exDate, recordDate, dividend, payableDate, shortTeamCapital, longTeamCapital. 136 unique dates; no missing dates/amounts, duplicates, or nonpositive amounts. Normalized oldest-first to CSV. Amounts retained at six decimal places as issuer USD/share. Capital-gain fields remain metadata and are not added to dividend.
- Raw SHA 885ef8f37a93f79e21f1c752126981787ceb62c9c161bfff2bbdb45d34323051; normalized CSV SHA 4f273344ea5f183ce460f934e1a3afa6c072a02dfb7f61e2d4e219e8509e4c94; artifact ZIP SHA 0e9f6d8e4688ceb9cab7f22e97f7a159348e8b6467390eaebcf2e2dc5d18ef63.
- CSV, raw JSON, manifest, and probe ZIP uploaded to Library /Investment_Research/.
- Added reproducible full-ledger SPY retrieval/normalization script and workflow: script commit 93df8627800ff78c364f833a4095b3bb816b7d29; workflow commit 4ff0337053c633632a1e45921212c5edba69c708. This new full-ledger workflow has not been dispatched; normalized ledger was built from the preserved raw probe response.
- Next: compare SPY issuer distributions to canonical Parquet corporate-action rows and validate SPY/QQQ ledgers together against dividend-excluded OHLC. No explicit-cashflow backtest until date/amount/split-basis reconciliation is complete. Leading Candidate A remains frozen; 25% QQQ remains challenger only.


## 2026-12-08 — Next paired issuer/Parquet validation queued

- Added combined manual workflow .github/workflows/spy_qqq_issuer_parquet_reconciliation.yml and script research/spy_qqq_issuer_parquet_reconciliation.py. It reruns both official issuer API downloads, downloads the canonical Parquet on GitHub Actions, extracts SPY/QQQ dividend/split corporate actions using DuckDB, and emits exact date/amount comparisons, split events, and input hashes. It does not backtest.
- Script commit ec0bb4bd34a9d0c809443097ba1193cc5171d56a; workflow commit 9fee9013c9827e39396f147655f8111ac86c92ce.
- User must manually dispatch https://github.com/kschuyler64-web/sp500-data/actions/workflows/spy_qqq_issuer_parquet_reconciliation.yml. Next step after completion: inspect matched/missing/mismatched dates and split basis. Do not proceed to explicit cashflow engine until this audit is reconciled.


## 2026-12-08 — Challenger 4 absolute trend filter test completed

- User authorized the proposed 10-month absolute trend filter experiment. Created isolated script `research/absolute_trend_filter_challenger.py` (commit `8fc21bef8ccf0971ef397ae1e1bd1834634adcaa`) and workflow `.github/workflows/absolute_trend_filter_challenger.yml` (commit `71d20c7192fa06c07406f8c34a944d763e59ec40`).
- Exact Challenger 4 definition: at completed month-end, SPY and QQQ are each eligible only if adjusted close is strictly above their own 10-month SMA. Neither eligible -> 75% IEF / 25% XLP; only one eligible -> 100% of that ETF; both eligible -> compare 14-month monthly Wilder RSI, allocate 50% QQQ / 50% SPY if QQQ RSI leads, otherwise 100% SPY. Execute next common XNYS session open. This is a replacement for Candidate A's SPY/XLU gate in Challenger 4, not a filter layered on Candidate A. It permits reentry independently of Candidate A.
- Workflow run `48083613241` succeeded; artifact `16178845638`, ZIP SHA-256 `c367888683616cf0cfa85d26041ba2dbee1fc9f1c316f414d422a9971a23bb14`. Five output files were hash-verified against the manifest.
- Data validation passed for SPY, XLU, QQQ, IEF, XLP across 5,012 common XNYS sessions from 2007-01-03 through 2026-12-03. Duplicate, null/nonpositive-price, and ticker checks passed. Candidate A control reproduced $886,913.76, 11.5825% CAGR, -17.3093% max DD.
- Full results: Candidate A $886,913.76 / 11.5825% CAGR / -17.3093% max DD / 12.2837% vol / Sharpe 0.9553 / turnover 60 / 30 changes. Challenger 1 100% QQQ: $1,024,723.30 / 12.3947% / -19.0680% / 14.1878% / 0.8961 / 86 / 43. Challenger 2 25% QQQ: $924,614.77 / 11.8160% / -16.5447% / 12.5833% / 0.9522 / 66.5 / 43. Challenger 3 50% QQQ: $960,378.61 / 12.0293% / -17.1934% / 13.0086% / 0.9399 / 73 / 43. Challenger 4: $484,391.55 / 8.2445% / -30.7095% / 15.7734% / 0.5823 / 97 / 63.
- Challenger 4 average weights: SPY 53.12%, QQQ 29.74%, IEF 12.85%, XLP 4.28%; defensive exposure only 17.14% versus Candidate A's 37.51%. It was better than Candidate A in only 2 of 11 reviewed correction windows, worse in 6, and unchanged in 3. Particularly poor windows: Great Recession -23.17% vs -4.31%; 2018 Q4 -21.04% vs -7.35%; COVID -27.95% vs -1.65%; 2022 -27.80% vs -13.91%.
- Conclusion: reject this exact replacement-gate implementation. It was too slow/too permissive in several declines, kept substantially more equity exposure, increased turnover, and materially worsened wealth, drawdown, volatility, and Sharpe. This does not test a version layered on Candidate A; do not silently reinterpret or run that as part of this authorization.
- Accounting caveat: adjusted-open proxy (raw open × adjusted close / raw close), not fully reconciled explicit distribution cashflow accounting. No baseline or prior challenger changed. Full report: `research/CHALLENGER_4_ABSOLUTE_TREND_FILTER_REPORT_2026-12-08.md`.


## 2026-12-08 — Theory 1 event study: short-term SPY/XLU relative momentum

- User authorized testing the indicator theories one at a time against frozen Leading Candidate A and its three QQQ sizing challengers, with an include/exclude decision after each theory. First theory tested: whether short-horizon SPY/XLU ratio deterioration appears before Candidate A's defensive exits and whether relative strength confirms reentry.
- Reused the existing audited QQQ sizing diagnostic artifact rather than redownloading market data: run 48073029405, artifact 16173965560, ZIP SHA-256 c116d5b11ad01f18412288dd22c02b37d38bdd62709a0c602371d9ca1a303fb2. Artifact downloaded and inspected; its source workflow validated 5,012 common XNYS sessions for SPY, XLU, QQQ, IEF, XLP, ending 2026-12-03. Excluded incomplete December 2026 month label; latest completed signal month used was 2026-11-30.
- Tested 1-, 2-, and 3-month SPY/XLU ratio returns known at the prior completed month-end before each Candidate A allocation signal. Events: 14 risk-on-to-defensive exits and 15 defensive-to-risk-on entries after a prior valid state. Initial 2007-11-30 assignment was kept separate. Controls: 124 continuing-risk-on observations and 75 continuing-defensive observations.
- Exit-side results: 1m median -1.00% vs +1.06% controls; negative in 71.4% vs 37.1%; AUC 0.669; precision 17.9%; false-positive rate 37.1%; unadjusted Mann-Whitney p=.0196. 2m: median -1.33% vs +3.23%; negative 57.1% vs 29.0%; AUC .647; precision 18.2%; FPR 29.0%; p=.0358. 3m: median +0.32% vs +4.06%; negative 42.9% vs 24.2%; AUC .671; precision 16.7%; FPR 24.2%; p=.0183.
- Entry-side results were weak: AUC .591, .549, .484 for 1m/2m/3m; no directional rank test p-value below .13. Do not treat this feature as a reentry signal.
- Six directional comparisons were examined; none passed a conservative Bonferroni threshold of .0083. Small event counts and serial dependence make p-values descriptive only. Since features are derived from the same SPY/XLU ratio, incremental information beyond the existing 10-month signal remains unproven.
- The same base-gate events apply to Candidate A and all three QQQ challengers. QQQ challengers had 13 additional QQQ/SPY RSI Restore Point transitions beyond Candidate A's 30 allocation changes (43 total each); those are not SPY/XLU regime transitions and were excluded from this theory's target events.
- Initial disposition: provisionally retain as a candidate exit-warning feature for later incremental-value testing; exclude as a standalone allocation trigger and as a reentry signal. No strategy overlay or portfolio backtest was run; Candidate A and challengers remain unchanged.
- Added reproducible script `research/short_term_relative_momentum_event_study.py`, report `research/SHORT_TERM_RELATIVE_MOMENTUM_EVENT_STUDY_2026-12-08.md`, event data CSV, and metrics CSV. Commits: a05d4d83b4c8c8171d68d773cb929f148de024f1 (script), 84af63378d3f684138954ac35c8dd8e67aa91a4d (report), 7432cc934c96de2ef6a1d8202e2146cf316148ba (events), 94a6144daba726b067417cd90648b8178fcde7fa (metrics).
- Next: present this initial finding for the user's include/exclude decision. Do not begin Theory 2 until that decision is received.


## 2026-12-08 — Theory 1 portfolio test: one-month relative-momentum exit overlay

- User approved a standardized exit-overlay testing framework: a supplemental signal may force a defensive allocation when Candidate A is risk-on; it cannot reenter; remain defensive until Candidate A itself produces a defensive signal; a later Candidate A risk-on signal reenters. Test one theory at a time. This is a research framework, not a live model change.
- Implemented Theory 1 as a negative one-month SPY/XLU adjusted-close ratio return at completed month-end, executed next common XNYS open. Defensive allocation is the frozen Candidate A sleeve: 75% IEF / 25% XLP.
- Matched sample 2007-01-03–2026-12-03, 5,012 sessions, $100,000 start, 5 bps per traded side. Five-ticker common calendar SPY/XLU/QQQ/IEF/XLP retained to match prior Candidate A diagnostic; QQQ is calendar-only. Exact per-ticker XNYS calendars and data quality checks passed.
- Baseline reproduction gate passed: control ending value $886,913.7566, within one cent of prior $886,913.76.
- Results: Candidate A control $886,913.76, CAGR 11.5825%, max DD -17.3093%, vol 12.2837%, Sharpe 0.9553, turnover 60, 30 changes, 1,880 defensive sessions. Overlay $370,002.36, CAGR 6.7902%, max DD -17.1244%, vol 8.2001%, Sharpe 0.8435, turnover 54, 27 changes, 4,233 defensive sessions.
- Overlay fired 13 times and remained latched for 100 monthly decisions while Candidate A still signaled risk-on. It reduced max drawdown by only 0.18 percentage points, but lowered CAGR by 4.79 pp and ending wealth by $516,911 (58.28% versus control). Better in 6/11 selected correction windows, worse in 1, unchanged in 4; event-level protection did not improve full-sample compounding.
- Decision: EXCLUDE this one-month exit-only overlay as currently defined. Do not change Candidate A; do not optimize alternate thresholds or reentry rules under Theory 1. The event study's provisional retain recommendation is superseded by this actual portfolio test.
- Caveat: matched adjusted-open proxy accounting, not explicit issuer-distribution cashflow accounting. This is an internally matched comparison; preserve the caveat.
- Script: research/short_term_relative_momentum_exit_overlay.py (commit 6e08bb7fa2e4f17027019a143d50b7ab260f939e); workflow: .github/workflows/short-term-relative-momentum-exit-overlay.yml (commit 1de5d8bd7c93debc586304ca28d7194d8f826f9c); report: research/SHORT_TERM_RELATIVE_MOMENTUM_EXIT_OVERLAY_REPORT_2026-12-08.md (commit 1082f9c20cbb019054ee08572dd5a1dfca4a0263).
- Successful GitHub Actions run 48103612368; artifact 16188195515; ZIP SHA-256 30022de26c91ffe773aaf1eed9afa71f82be8cc8d12c7042aaf32fe0b8e3bb3e; 238,784 bytes; expiry 2027-03-08. Artifact contains summary, daily equity, monthly decisions, event windows, methodology, and output hashes.
- Full report, artifact ZIP, summary CSV, daily equity CSV, event-window CSV, and monthly-decision CSV uploaded to Library under /Investment_Research/.
- Next: await user decision to mark Theory 1 excluded and proceed to Theory 2 (market-breadth deterioration) using the standardized exit-overlay framework. Do not start Theory 2 until user confirms.


## 2026-12-08 — Theory 2 portfolio test: point-in-time 200-day breadth

- Theory 1 short-term relative momentum is archived as excluded; no longer active. Preserve its report/artifact for audit, do not revisit unless explicitly requested.
- Rebuilt S&P 500 breadth from the current published canonical price and point-in-time membership releases because the earlier 2026-12-05 breadth snapshot used an older prices hash.
- Current inputs: prices SHA-256 2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d; membership SHA-256 bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa. Rebuilt breadth CSV SHA-256 fb451988f0b1784f2ff5f1741d31c02903ec600b8fe2f8cd930fda7af5930d1e.
- Quality: 5,012 XNYS sessions 2007-01-03–2026-12-03; point-in-time membership; active universe 498–508; min price coverage 99.60%, 50d 98.80%, 200d 98.41%; 50d/200d coverage flags passed all sessions. Volume coverage only 84.14%, so volume metrics excluded. 1,898 ticker primary source choices, one primary source per ticker; supplemental patches/splices retained with duplicate checks.
- Event study reused Candidate A's 14 exit events, 15 entries, 124 continuing-risk-on controls, 75 continuing-defensive controls. 200d breadth level had exit AUC 0.671, unadjusted p=0.018; 50d level and four-week changes were weak. Below 50% of constituents above 200d was present before 5/14 exits and 10/124 controls (33.3% precision, 35.7% recall, 8.1% FPR, OR 6.33, unadjusted Fisher p=0.00857). Washout/rebound diagnostics were weak. Multiple-comparison caution applies.
- Portfolio trigger tested: prior completed month-end % above 200d <50%, only if Candidate A is risk-on; exit to 75% IEF / 25% XLP at next common XNYS open; no overlay reentry authority; latch until Candidate A itself signals defensive. $100k, 5 bps per traded side, adjusted-open proxy, 5-ticker common XNYS calendar.
- Baseline reproduced: $886,913.7566, within $0.0034 of prior reference. Overlay: $416,527.90; CAGR 7.4272%; max DD -17.3093% (no improvement); vol 10.1216%; Sharpe 0.7597; turnover 42; 21 changes; 3,041 defensive sessions; 7 trigger exits; 49 latched months. Versus control: -$470,385.86 ending wealth (-53.04%), CAGR -4.16 pp. Improved 4/11 correction windows, worsened 1, unchanged 6.
- Decision: EXCLUDE this 200-day breadth exit overlay as tested. Do not sweep 45/50/55 thresholds or invent a new reentry rule. Candidate A unchanged.
- Report: research/BREADTH_200D_EXIT_OVERLAY_REPORT_2026-12-08.md (commit c7c6bdcebf44edea0b08e7e37f4f3f6eca974f1b).
- Script: research/breadth_200d_exit_overlay.py (commit 3d13e02c24a260aa887b031b0574b5f24db58d97).
- Workflow: .github/workflows/rebuild-pit-breadth.yml (commit cbb5ac5754170532fcd5219e44639d4eb2207e40).
- Successful run 48106082874; artifact 16189120206; ZIP SHA-256 06d8c94e6759b1b06dbd16338fcc7e4c26b2b0e4d6a1b5057a5c31b7fc77daf9; 713,296 bytes; expires 2027-03-08.
- Full artifact and key CSVs to be stored in Library /Investment_Research/.
- Next theory per the user's previously established sequence: volatility expansion. Use the previously stated VIX 3-week increase >25% only when weekly VIX close >=18 as the primary predeclared portfolio trigger; evaluate weekly VIX level, 20-week SMA expansion, and acute spike (weekly close >=30 within prior 8 weeks or >=50% above its 20-week SMA) as diagnostics. Do not optimize thresholds. Cross-check CBOE daily VIX with FRED VIXCLS.


## 2026-12-08 — Theory 3 portfolio test: weekly VIX expansion

- Theory 3 in the approved order was volatility expansion. Primary predeclared trigger: weekly VIX 3-week percent increase >25%, only when weekly VIX close >=18. Diagnostics: weekly VIX level, percent above 20-week SMA, acute spike within prior 8 weeks (weekly close >=30 or >=50% above 20-week SMA), and two consecutive weekly declines.
- VIX source validation: CBOE daily history primary, FRED VIXCLS secondary. 9,332 overlapping observations matched exactly (max and median absolute difference 0.0; no differences >0.01). No missing VIX observations on the 5,012 XNYS sessions 2007-01-03–2026-12-03. CBOE had 34 non-SPY dates after warmup (mostly holidays); dropped using actual SPY session dates. XNYS warmup calendar uses SPY dates from Parquet because exchange_calendars bundled XNYS schedule begins 2006-12-08.
- Input hashes: prices 2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d; CBOE ed206c6bbe61fbb2fb21c634110d6da2914536db1855611ca3ffb1f08f44402a; FRED 03fa53d5fd67a71b5da09d9d00ad3168bbdb7c3cf75ca0ab7c02d1a2a96db3f4.
- Event study used same 14 exit events, 15 entry events, 124 continuing-risk-on controls, 75 continuing-defensive controls. Exit AUCs: weekly VIX close .510 (p=.455), VIX 3-week change .470 (p=.644), VIX % above 20w SMA .590 (p=.136). Primary trigger before 2/14 exits and 13/124 controls (precision 13.3%, recall 14.3%, FPR 10.5%, Fisher p=.467). Acute spike 4/14 vs20/124 (p=.207). VIX down two weeks before 2/15 entries vs20/75 controls. Weak.
- Portfolio overlay: use prior completed month-end's latest weekly VIX; trigger 3-week rise >25% and VIX >=18; exit-only latch until Candidate A itself defensive; next common XNYS open. $100k, 5 bps per side, adjusted-open proxy. Candidate A control $886,913.7566 reproduced within $0.0034. Overlay $429,659.47; CAGR 7.5948%; max DD -17.3093% (unchanged); vol 10.2671%; Sharpe .7656; turnover 58; 29 allocation changes; 3,018 defensive sessions; 5 trigger exits; 50 latched monthly decisions. Lost $457,254.28 (51.56%) ending wealth and 3.99 pp CAGR; improved 1/11 correction windows, worsened 1, unchanged 9.
- Decision: EXCLUDE weekly VIX expansion overlay in tested form. No threshold optimization, VIX-floor changes, or new reentry rule. Candidate A unchanged.
- Report: research/VIX_EXPANSION_EXIT_OVERLAY_REPORT_2026-12-08.md (commit 44f3a84b9948e6a67fe3f340759b46bd4dac958d).
- Script: research/volatility_expansion_exit_overlay.py (final commit 0cf59c8da7761371f2b00b7028dfaed9fa2fa82d).
- Workflow: .github/workflows/volatility-expansion-exit-overlay.yml (direct release URL update commit 75e3f17285ce8d659384b900d5a1c70aace4ea1f).
- Successful run 48108330552; artifact 16189036801; ZIP SHA-256 631a0f7cbe9641fe5b88c213b266097fcb4fd21f715bb8f882a17a6ccf1a517a; 515,991 bytes; expires 2027-03-08.
- Next theory in approved order: relative-strength slope using RSP/SPY adjusted-close ratio; measure 20- and 60-trading-session changes. Rising = broadening equal-weight leadership; falling = narrowing/concentration; stabilizing = deterioration stopping but not yet broadening. No exact threshold/trading rule was specified; perform event study only first. Also compare descriptively with 50d/200d breadth to assess redundancy. Do not invent an automatic portfolio trigger without further authorization.


## 2026-12-08 — Theory 4 event study: RSP/SPY relative-strength slope

- Tested the previously discussed RSP adjusted-close / SPY adjusted-close ratio using 20- and 60-XNYS-session percentage changes. Rising = equal-weight leadership broadening; falling = narrowing/concentration; stabilizing = 60-session change negative while 20-session change is nonnegative.
- For Candidate A signal month M, all features were measured at prior completed month-end M-1. No threshold/trading rule had been specified, so this was an event study only; no portfolio overlay was run.
- Reused the same 14 exit events, 15 entry events, 124 continuing-risk-on controls, and 75 continuing-defensive controls. 20d ratio return exit AUC .537 (p=.325), entry .557 (p=.244). 60d exit AUC .516 (p=.426), entry .478 (p=.607).
- Persistent deterioration (both 20d and 60d negative) occurred before 8/14 exits vs42/124 controls (57.1% vs33.9%; precision16.0%, recall57.1%, FPR33.9%, OR2.60, Fisher p=.0793). Persistent improvement 5/15 entries vs21/75 controls (p=.447); stabilizing 3/15 entries vs14/75 controls (p=.575).
- Seven comparisons; none met Bonferroni .00714. AUCs near .5.
- Breadth redundancy on 260 monthly observations: Spearman rho 20d RSP/SPY vs50d breadth .344 (p=1.19e-8); vs200d breadth .211 (p=.000629); 60d vs50d .214 (p=.000525); 60d vs200d .287 (p=.00000254). Moderate positive overlap; not independent of breadth.
- Decision: EXCLUDE as an automatic exit/reentry signal. No portfolio overlay, no threshold optimization, no automatic rule. Candidate A unchanged.
- Inputs: prices SHA-256 2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d; membership SHA-256 bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa; monthly breadth sidecar SHA-256 c1d2b3d28900e350522acec0e5b7cf99aa845d072a62d790817af48ecdf6d7ed.
- Report research/RSP_SPY_RELATIVE_STRENGTH_SLOPE_EVENT_STUDY_2026-12-08.md (commit 9444b3b2c887ab41e95b186911c3f8c1362a6aab).
- Script research/relative_strength_slope_event_study.py (commit 168e64b497c35333f18e2944f46c235bce99f75e); workflow .github/workflows/relative-strength-slope-event-study.yml (commit 71918b6ee42e7683827a2b52251d86d8b57f98f7).
- Successful run 48109432941; artifact 16190955065; ZIP SHA-256 c1c322e56a49d57d2eff50ea6d88bdac54f957a8a78cdace7bead726f5f83abe; 493,839 bytes; expires 2027-03-08.
- Next theory in the approved sequence: weekly 14-period SPY RSI persistence/rollover. Test previously discussed patterns without threshold optimization: (A) RSI >65 for 3 consecutive weeks then 2 consecutive weekly declines; (B) RSI reaches 65 then falls >=10 points from preceding 8-week high; (C) RSI >60 for 3 weeks then crosses below 50. Reentry diagnostic only: RSI crosses above 40 from below and is rising. These are exploratory patterns, not approved rules; use event study first, no portfolio overlay unless evidence is compelling and user authorizes.


## 2026-12-08 — Theory 5 event study: weekly SPY RSI persistence and rollover

- Tested 14-week Wilder RSI on weekly SPY adjusted closes. Weekly bars use the actual last SPY session of each W-FRI week; features for Candidate A signal month M measured at latest completed weekly observation on/before prior completed month-end M-1.
- Same Candidate A event sample: 14 exits, 15 entries, 124 continuing-risk-on controls, 75 continuing-defensive controls.
- Continuous RSI level: exit median 61.25 vs63.99 controls, AUC .416, p=.849; entry median55.54 vs50.84, AUC .441, p=.766. RSI 2-week change exit AUC .577 p=.827; entry AUC .506 p=.530.
- Previously proposed exploratory patterns tested without tuning: A (>65 for 3 prior weeks then 2 weekly declines) 0/14 exits vs7/124 controls; B (>=10-point drop from prior 8-week high after >=65) 2/14 vs24/124 controls, precision7.7%, recall14.3%, FPR19.35%, p=.787; C (>60 for 3 prior weeks then below50) 0/14 exits vs0/124 controls. Reentry diagnostic (cross above40 from below and rising) 1/15 entries vs5/75 controls, same 6.7% rate.
- Eight comparisons; none near Bonferroni .00625. Decision: EXCLUDE weekly RSI patterns as automatic exit/reentry signals. No portfolio overlay, no threshold tuning. Candidate A unchanged. The older daily RSI + A/D challenger is a separate archived arm and was not tested here.
- Report research/WEEKLY_SPY_RSI_PERSISTENCE_ROLLOVER_EVENT_STUDY_2026-12-08.md (commit 320555deabb37a4e8b52ab5c9339fe6ede4216b1).
- Script research/weekly_rsi_persistence_rollover_event_study.py (commit 2958f979fc20c28331242d1526cfe7a1b6e9c76f); workflow .github/workflows/weekly-rsi-persistence-rollover.yml (commit 5fd20fd302c3bda0606839d24ee586846f1da892).
- Successful run 48110235642; artifact 16188533702; ZIP SHA-256 565ef147cd176718fc577bd44bc46195c9fda0459638fd4eb12421eb24d59388; 51,570 bytes; expires 2027-03-08.
- Next theory: weekly SPY MACD histogram. Use completed weekly observations from actual last SPY session of week. Histogram = MACD line minus signal line; bearish zero-cross from >=0 to <0, bullish zero-cross from <=0 to >0. 12,26,9 is a prior backtester default/reference, not an explicitly adopted user rule; label this assumption clearly. Event study first, no portfolio overlay unless compelling.


## 2026-12-08 — Theory 6 event study: weekly SPY MACD histogram

- Tested weekly SPY adjusted-close MACD with EMA(12)-EMA(26) as MACD line, EMA(9) of MACD as signal, histogram = line-signal. Weekly bars use actual last SPY session of W-FRI week. 12,26,9 was a prior backtester default/reference, not an explicitly adopted user rule; documented as diagnostic assumption.
- Bearish zero-cross: prior completed weekly histogram >=0 and current <0. Bullish zero-cross: prior <=0 and current >0. Candidate A signal month M features measured at latest completed weekly observation on/before prior completed month-end M-1.
- Same 14 exit events, 15 entries, 124 continuing-risk-on controls, 75 continuing-defensive controls. Histogram level exit AUC .584 p=.154; entry AUC .479 p=.603. Histogram 2-week change exit AUC .468 p=.655; entry .504 p=.483.
- Bearish zero-cross at prior month-end 0/14 exits vs5/124 controls. Bullish zero-cross before 1/15 entries vs2/75 controls. Histogram below zero before 8/14 exits vs51/124 controls (precision13.6%, recall57.1%, FPR41.1%, p=.194). Histogram above zero before 7/15 entries vs36/75 controls (p=.646).
- Eight comparisons; none near Bonferroni .00625. Decision: EXCLUDE as automatic exit/reentry signal. No portfolio overlay, no parameter variants, no threshold/persistence optimization. Candidate A unchanged.
- Report research/WEEKLY_SPY_MACD_HISTOGRAM_EVENT_STUDY_2026-12-08.md (commit 755916bd84fb6b121093cf9ddabe3e7c63cf46f2).
- Script research/weekly_macd_histogram_event_study.py (commit bac767cf4a99a8ad728dc181aded4c04bb202af9); workflow .github/workflows/weekly-macd-histogram-event-study.yml (commit a72c9eca9096ccf1dc6bb55b8977f2b734fb0b70).
- Successful run 48110827617; artifact 16191420223; ZIP SHA-256 512cbeee3a457890bcb053bf1d65e7949a94eeef2e7949be6b0a91afc2131ea9; 79,187 bytes; expires 2027-03-08.
- The current pre-agreed six-theory indicator sequence is complete: short-term relative momentum, market breadth, VIX expansion, RSP/SPY relative-strength slope, weekly RSI persistence/rollover, weekly MACD histogram. All six were excluded in the tested forms. Do not add new indicator theories or expand scope without the user's direction.


## 2026-12-08 — Master handoff refreshed; Challenger 1 preference recorded

- Created a self-contained master handoff at `research/MASTER_HANDOFF_PROMPT_2026-12-08.md`, including frozen Leading Candidate A, QQQ RSI sizing results, all six completed/excluded theory tests, rejected Challenger 4, data-source discrepancies and workarounds, known user-shared/downloaded Library inventory, GitHub fork/branch inventory, unresolved cashflow/out-of-sample items, and mandatory GitHub + ChatGPT Library maintenance.
- User stated that Challenger 1's additional growth makes its slightly higher drawdown palatable. Record this as a preference for a higher-growth risk tradeoff, not as adoption or permission to modify Candidate A. Candidate A remains frozen; Challenger 1 remains a challenger.
- QQQ sizing diagnostic remains the comparison authority for the four-row table: Candidate A $886,913.76; 100% QQQ $1,024,723.30; 50% QQQ/50% SPY $960,378.61; 25% QQQ/75% SPY $924,614.77. All exceeded reported SPY buy-and-hold $749,938.50 ending wealth, but the benchmark is 0-bps while strategies use 5 bps per traded side. All use adjusted-open proxy accounting, not fully reconciled explicit distribution cashflows.
- No new backtest was run and no allocation/model rule changed. The six approved indicator tests remain complete and excluded; Challenger 4 remains abandoned.
- Permanent repository reminder: GitHub fork `kschuyler64-web/sp500-data` and ChatGPT Library `/Investment_Research/` are both required durable stores. Update and independently verify both after every substantive session.
- Handoff Library upload: `/Investment_Research/MASTER_HANDOFF_PROMPT_2026-12-08.md` (upload succeeded in this session). GitHub handoff commit: `70d682a195f71721dcbdeb3efbfce481334687e3`.
