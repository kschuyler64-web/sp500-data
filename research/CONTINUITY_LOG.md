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



## 2026-12-08 — CNN Extreme Greed 10% BIL overlay on all four candidates (completed; excluded)

- User authorized an independent 10% BIL overlay on all four current candidates, with no changes to their underlying rules. Confirmed CNN trigger: score >=75 (Extreme Greed); re-entry: score 45–55 inclusive (Neutral). Signal after published daily close; execute next common XNYS open. One 10% sleeve only; no repeated trims while active; remain in BIL until Neutral.
- Operational interpretation: move 10% of portfolio NAV pro-rata from the candidate's then-current target allocation to BIL, preserving the internal mix of the remaining 90%; on Neutral restore the sleeve pro-rata to the candidate's then-current allocation. No underlying monthly signal/allocation rules changed.
- CNN source: https://raw.githubusercontent.com/whit3rabbit/fear-greed-data/main/datasets/cnn_fear_greed.csv. Available test overlap 2021-02-01–2026-12-03; 1,468 XNYS valuation sessions, 1,467 return observations. Initial $100,000 at 2021-02-01 close; 5 bps per traded side. CNN data does not support a full 2007 sample.
- BIL is not present in the canonical S&P constituent Parquet. Successful workaround: reuse the user's Library BIL daily OHLC file /BIL_day_adj_2007-05-30_2026-12-04.csv filtered to the overlap and official SSGA ledger /Research_Artifacts_2026-12-07/BIL_official_SSGA_distribution_ledger_2007-2026.csv; preserve both slices in data/research_inputs/. BIL distributions are credited to prior-close BIL holders on ex-date before the open. This is an exploratory mixed-source proxy, not a fully reconciled four-asset cashflow engine.
- Input SHA-256: prices 2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d; CNN 6a62024e6d3b699ad8caf3934794d3fb8a234dd711b01ff83e5f80a51b3bc937; BIL daily 94950d1016b8d74ba1de2445ee95077825930539d36945fa17442b5bf6646663; BIL distributions b98446de5d10b97a2f819953e3f1d10d77c9d97d6a3e84fd977aa071a22022ab.
- Matched base results exactly reproduced the archived QQQ sizing daily-equity file for all four candidates when rebased at 2021-02-01 close (ending-value difference under one cent). Overlay produced 7 exits and 7 re-entries; 207 return sessions in BIL (14.11%).
- Paired results: Candidate A ending $187,894.42 base vs $187,014.45 overlay (−$879.97); CAGR 11.4162% vs 11.3266%; max DD −15.3812% unchanged; vol 12.2580% vs 12.1170%; Sharpe .9453 vs .9482. Challenger 1 100% QQQ: $171,996.10 vs $172,124.44 (+$128.34); CAGR 9.7406% vs 9.7547%; max DD −19.0680% unchanged; vol 15.2167% vs 14.9969%; Sharpe .6884 vs .6972. Challenger 2 50% QQQ: $180,222.76 vs $179,849.35 (−$373.41); CAGR 10.6230% vs 10.5837%; max DD −17.1934% unchanged; vol 13.4957% vs 13.3209%; Sharpe .8174 vs .8237. Challenger 3 25% QQQ: $184,134.36 vs $183,507.69 (−$626.67); CAGR 11.0309% vs 10.9660%; max DD −16.2496% unchanged; vol 12.8064% vs 12.6503%; Sharpe .8831 vs .8878.
- Decision: EXCLUDE this overlay in tested form. No candidate's maximum drawdown improved. Volatility and Sharpe moved modestly in the desired direction, but wealth fell for three candidates; Challenger 1's +$128 result is negligible. No threshold optimization or follow-on variant authorized. Candidate A remains frozen; Challenger 1 remains a challenger/preferred higher-growth alternative from prior research, not adopted.
- CNN trigger signal/execution dates: 2021-02-09/02-10, 2021-11-09/11-10, 2022-12-01/12-02, 2023-02-01/02-02, 2023-06-02/06-05, 2023-12-19/12-20, 2025-07-03/07-07. Neutral re-entries: 2021-02-22/02-23, 2021-12-23/12-27, 2022-12-09/12-12, 2023-03-02/03-03, 2023-08-15/08-16, 2024-04-04/04-05, 2025-08-01/08-04.
- Report: research/CNN_EXTREME_GREED_10PCT_BIL_OVERLAY_FOUR_CANDIDATES_REPORT_2026-12-08.md (commit 4c2e10f26207efaf4f08a87d6031614461d3bf8e). Script commit d2fba8b690f64255c3133cbaeaaaa6479514597e; workflow commit 803046b8380923b447ee0d2f1960d3258f118162. BIL daily input commit 67e0798956f8559271edba27e54709f58e1ddbd0; BIL distribution/header commit cde57ea6fd4795f5697a49603da6aeef1ae90603.
- Successful workflow run 48116845176; artifact 16193343180; ZIP SHA-256 5f946977f841e4f10d0dccb7280fb6ca49b9588a0f56090f934a072fbc83f3fa; 344,129 bytes; expires 2027-03-08. Output hashes are in artifact output_hashes.json.
- Implementation workarounds: (1) canonical constituent Parquet has no BIL; use user-preserved BIL OHLC plus official SSGA distributions; (2) CNN source includes a duplicate latest-date row after the fixed test cutoff; restrict duplicate validation to the test window, where dates are unique; (3) extracted BIL distribution sheet initially included a sheet metadata line instead of a CSV header; restore explicit column header before parsing. Initial failed workflow runs are superseded by successful run above; do not use their results.

## 2026-12-08 — CNN Fear & Greed 2011-forward extension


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

- User authorized a narrow correction before any further theory tests: apply the established 5-bps trading-cost convention to the previously zero-cost SPY buy-and-hold benchmark, then review the same completed market drawdown windows and overall wealth.
- Reproduced the original zero-cost SPY benchmark ($749,938.50) exactly to the cent from the saved SPY OHLC + dividend-action input. Starting valuation is the 2007-01-03 close, aligned with the candidate curves. One 5-bps initial buy-side cost ($50) reduces terminal SPY wealth to **$749,563.53** and CAGR to **10.6437%**; maximum drawdown remains **-55.2014%**. No terminal sale fee was applied because the portfolio is marked to market.
- Candidate results were not rerun or changed: A $886,913.76 / 11.5825% / -17.3093%; 100% QQQ $1,024,723.30 / 12.3947% / -19.0680%; 50% QQQ $960,378.61 / 12.0293% / -17.1934%; 25% QQQ $924,614.77 / 11.8160% / -16.5447%.
 
- Initial-entry caveat: the four-candidate engine starts with 100% SPY already held and does not charge a separate setup purchase at the first valuation; this correction applies a 5-bps initial buy fee to SPY buy-and-hold only. For strict initial-entry symmetry, multiply candidate curves by 0.9995 as well (terminal wealth reductions: $443.46 for A, $512.36 for 100% QQQ, $480.19 for 50% QQQ, and $462.31 for 25% QQQ). This scaling leaves percentage drawdowns, event returns, recovery dates, and relative wealth ratios unchanged.
- The same 11 frozen event windows were reviewed. Great Recession: SPY -55.20% vs all candidates -4.31%. Candidate A was close to SPY in the 2015 correction and several later windows, but materially reduced losses in 2015-16, 2018 Q4, COVID, and 2022. 100% QQQ was worse than A in 2018 Q4 and 2022; 25% QQQ moderated those losses.
- The candidates' own maximum drawdowns occurred in different periods: A in 2011 (-17.31%), 100% QQQ in 2022 (-19.07%), 50% QQQ in 2022 (-17.19%), and 25% QQQ in 2011 (-16.54%). SPY's -55.20% max DD ran from 2007-10-09 to 2009-03-09 and recovered on 2012-08-16.
- Report: `research/SPY_5BPS_COST_CORRECTION_AND_DRAWDOWN_REVIEW_2026-12-08.md`; script: `research/spy_5bps_cost_correction.py`. Report commit `88bae27d06cd240fed3c6fbd9109223099d303b3`; script commit `735da83d1bd2d094cfa939e38f369d5e917e295b`.
- Output package saved in Library at `/Investment_Research/SPY_5BPS_BENCHMARK_CORRECTION_2026-12-08/`.
- **No strategy changes, no new theory test, and no optimization.** User's holding pattern remains in force.



## 2026-12-08 — Independent audit opened: Leading Candidate A with 100% QQQ overlay

- User authorized a formal audit limited to frozen Leading Candidate A with the 100% QQQ-when-leading risk-on overlay. The 5-bps-per-traded-side assumption applies to every trade, including the initial purchase. Higher-cost sensitivity tests, alternate models, indicators, and parameter optimization are explicitly out of scope.
- The combined model is the audit subject: Candidate A's monthly SPY/XLU 10-month ratio determines risk-on versus defensive; in risk-on periods, QQQ's 14-month monthly Wilder RSI must be strictly greater than SPY's to hold 100% QQQ; otherwise hold 100% SPY; defensive state remains 75% IEF / 25% XLP.
- Opened audit report: `research/audit/INDEPENDENT_AUDIT_READINESS_REPORT_2026-12-08.md`.
- Inspected the original sizing diagnostic script and artifact: run `48073029405`, artifact `16173965560`, ZIP SHA-256 `c116d5b11ad01f18412288dd22c02b37d38bdd62709a0c602371d9ca1a303fb2`. Independently recomputed the 100% QQQ summary statistics from its saved daily-equity output; they match the report to displayed precision. This does not independently validate source prices or the old return engine.
- Confirmed audit defects in the exploratory run: adjusted-open proxy rather than explicit position-level cashflows; no initial 5-bps SPY purchase fee; no share/cash/receivable/trade/fee ledger; turnover field labeled one-way when it contains gross buys plus sells; partial December 2026 signal label despite source prices ending December 3; and two-year RSI warm-up not compared with full-history initialization.
- Phase 1 distribution reconciliation was performed using preserved source extracts and issuer ledgers. SPY: 79/79 event dates match, with one amount conflict on 2021-12-17 ($1.633 Yahoo vs $1.636431 SSGA). XLU: 79/79 dates match after applying a 0.5 share-basis factor to pre-2025-12-05 distributions for its 2-for-1 split; maximum remaining amount difference $0.000415. IEF: 239 issuer events vs 238 Yahoo events; Yahoo omits the 2026-12-01 $0.305785 distribution. XLP: 79/79 dates match, with a 2009-12-18 amount conflict ($0.249 Yahoo vs $0.171410 SSGA). QQQ: 81 issuer events in the portfolio period are inventoried, but QQQ Yahoo price/action and split-basis reconciliation remains pending.
- Phase 1 files and hashes are preserved under `research/audit/`: summary CSV, event-level reconciliation CSV, and manifest.
- Next audit stages: create one immutable five-ETF OHLC/action snapshot with source hash; finish QQQ corporate-action/distribution reconciliation; implement and synthetic-test an explicit-cashflow position ledger; verify signals with full-history RSI initialization and no partial month; then independently rerun the frozen combined model and its unchanged Candidate A control.
- The old exploratory performance results remain historical and are not audit-passed. No model rule or allocation has been changed.


## 2026-12-08 — Audit Phase 1B: immutable five-ETF snapshot captured

- The initial snapshot workflow attempt failed because the default XNYS calendar bounds in `exchange_calendars` began in 2006-12-08 and did not cover the full pre-start history. The extractor was corrected to explicitly construct the calendar from 1995-01-01 through 2026-12-03. This failure and correction are retained in Actions history.
- Successful workflow run: `48131883038`; artifact `16199848517`; artifact ZIP SHA-256 `0701801bf819f9ed65e4d48d58e16df8a2a2db891ca7f55f14bbee71ba4afffc`.
- Source Parquet SHA-256: `2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`; source size 236,489,492 bytes; retrieved 2026-12-08 18:35:04 UTC. Extracted five-ETF CSV: 35,199 rows, 4,857,148 bytes, SHA-256 `96b28d03acfbf0f5044a2de74bc938965b7825c0c15f8dce345c8a8984585bd9`.
- The snapshot covers SPY, XLU, QQQ, IEF, XLP from each ETF's first available row through 2026-12-03. All five contain all 5,012 expected XNYS sessions in the portfolio window, with no missing/extra sessions, duplicate ticker/date rows, null/nonpositive required OHLC fields, or missing volume fields.
- Split events: QQQ 2-for-1 on 2000-03-20 (before portfolio window and Invesco ledger start); XLU 2-for-1 on 2025-12-05 (pre-split official distributions multiplied by 0.5 to align with split-adjusted OHLC); none in source window for SPY, IEF, XLP.
- Phase 1B distribution reconciliation against this single snapshot: SPY 79/79 dates match with one amount conflict (2021-12-17 $1.633 Yahoo vs $1.636431 SSGA); QQQ 81 issuer events vs 82 Yahoo events, 80 date matches, one issuer-only (2020-09-21 $0.38824), two Yahoo-only (2010-06-25 $0.089 and 2011-12-27 $0.049), plus 2009-12-18 amount conflict ($0.07760 Invesco vs $0.073 Yahoo); IEF 239 issuer events vs 238 Yahoo events, with Yahoo missing 2026-12-01 $0.305785; XLU 79/79 dates match after split-basis conversion, max amount difference $0.000415; XLP 79/79 dates match with one 2009-12-18 conflict ($0.171410 SSGA vs $0.249 Yahoo).
- QQQ 2010-06-25 appears to duplicate the 2010-06-18 issuer event ($0.08930) and requires issuer clarification. QQQ 2011-12-27 $0.049 is corroborated by third-party histories but is absent from the current Invesco API ledger; do not include/exclude it in the final ledger without official evidence.
- Official issuer total-return versus Yahoo adjusted-close daily-return diagnostics show maximum differences of 19.63 bps for QQQ (2010-06-25), 33.37 bps for IEF (2026-12-01), and 29.24 bps for XLP (2009-12-18). This confirms that Yahoo adjusted close must not be treated as an unquestioned total-return source for the audit.
- Phase 1B outputs are preserved under `research/audit/phase1b_*` including event-level reconciliation, summary, total-return diagnostics, and manifest. The raw extracted snapshot remains in a 90-day Actions artifact and must be archived permanently.
- The audit remains in progress. Do not rerun the strategy until QQQ distribution exceptions are resolved and the explicit-cashflow position engine is built and tested.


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


## 2026-12-08 — Phase 2A preliminary explicit-cashflow audit completed under user-approved Rule A

- User selected **Rule A**: rebalance only when the discrete allocation state changes among 100% SPY, 100% QQQ, and defensive 75% IEF / 25% XLP. Same-state month-end signals do not trigger trades; existing holdings drift naturally. No calendar rebalancing.
- Distribution cash is settled at the close of the first XNYS session on/after payable date and reinvested at the close into the current state target with a 5-bps buy fee. This invests new cash without resetting existing holdings. Temporary cash/receivables earn zero interest.
- Updated the portable audit engine to enforce Rule A and added a state-transition integration test. Successful GitHub Actions run: `48135891025`; artifact `16202026866`; ZIP SHA-256 `d402276dbffb5623bf041b0064655d25be545a0b6db184f5b186f8b81d1ce72e`.
- Signal reproduction: 239 overlapping completed months; 0 base-signal mismatches; 0 QQQ RSI-lead mismatches; no partial December 2026 signal. Two-year pre-start RSI warm-up preserved. Last completed signal November 30, 2026; next-session execution December 1.
- Preliminary results, 2007-01-03 through 2026-12-03, 5,012 sessions, $100,000 initial, 5 bps per side:
  - Candidate A control: ending $857,791.36; CAGR 11.3956%; max DD -17.3169%; volatility 12.2568%; Sharpe 0.9462; 30 state changes; fees $10,822.22.
  - Candidate A + 100% QQQ overlay: ending $993,160.75; CAGR 12.2182%; max DD -19.2323%; volatility 14.1697%; Sharpe 0.8883; 43 state changes; fees $19,461.81.
  - Overlay ends $135,369.39 (15.78%) above the control, but has deeper drawdown, higher volatility, and lower Sharpe. These are preliminary audit results, not a final audited conclusion or model adoption.
- Mechanical checks: max NAV bridge residual approximately $2e-10; zero rows over $1e-6; trade-ledger fees reconcile to summary within about $3e-11; terminal unpaid receivables $0 for both portfolios.
- Drawdown periods: Candidate A control peak 2011-04-29 / trough 2011-08-08 / recovery 2012-08-06; QQQ overlay peak 2021-11-19 / trough 2022-10-20 / recovery 2023-12-08.
- The final audit artifact, daily ledger, trade/event ledger, distribution-entitlement ledger, monthly signals, summary, signal check, and run manifest are archived at `/Investment_Research/Independent_Audit_2026-12-08/Phase_2A_RuleA/`.
- Remaining work: direct issuer/SEC confirmation or formal qualification of the two secondary-corroborated QQQ distributions; independent reconstruction of performance from archived ledgers; end-to-end test of payable-date settlement when the payable date coincides with a state-transition open; final discrepancy register and audit sign-off.
- The prior exploratory QQQ result near $1.025M is not comparable as the same methodology: it did not implement Rule A and used an adjusted-open proxy without the audited cashflow ledger. Do not substitute it for the Phase 2A result.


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


## 2026-12-08 — Phase 2B final official-only audit status (supersedes earlier provisional QQQ notes)

- Final official-only GitHub Actions run: `48138440255`; artifact `16203620629`; ZIP SHA-256 `5caf45b9083d2dfd40cf87e06dd54b7fed7192bd3e61e8fe4af49713548ac1ef`.
- Eight accounting primitive tests and two Rule A integration tests passed. Full-run workflow checks include signal reproduction, no partial month, NAV bridge, initial purchase cost, and per-trade fee assertions.
- A row-level fee allocation bug was found in an intermediate ledger: a price-column vector was used instead of the execution-date scalar. Portfolio-level costs and NAV were unaffected, but row-level rebalance fee cells were malformed. It was corrected; the final run verifies each initial purchase, rebalance, and distribution-reinvestment fee equals 5 bps of its own notional. Maximum per-row difference is approximately $1.14e-11.
- Official-only normalized distribution input contains 611 issuer records, including 87 QQQ records (81 portfolio-period and 6 RSI warm-up). The raw Invesco ledger has 89 events; two before the warm-up are omitted from the normalized audit input.
- The two secondary-only QQQ claims (2010-06-25 $0.089 and 2011-12-27 $0.049) are excluded from the audited signal and cashflow inputs and remain in `QQQ_secondary_unverified_distribution_exceptions.csv`. The 2020-09-21 $0.38824 Invesco issuer event absent from Yahoo is included. Do not describe the two secondary-only claims as included provisional distributions.
- Final official-only results, 2007-01-03–2026-12-03, 5,012 sessions, $100,000 initial, 5 bps per side:
  - Candidate A control: ending $857,791.36; CAGR 11.3956%; max DD -17.3169%; volatility 12.2568%; Sharpe 0.9462; 30 state changes; fees $10,822.22.
  - Candidate A + 100% QQQ: ending $991,100.52; CAGR 12.2065%; max DD -19.2323%; volatility 14.1699%; Sharpe 0.8876; 43 state changes; fees $19,422.35.
  - Overlay ends $133,309.16 (15.54%) above control, but has deeper drawdown, higher volatility, and lower Sharpe.
- Independent ledger reconstruction: all 14 checks passed, including ending value, CAGR, max DD, volatility, Sharpe, gross buys/sells, 5-bps fee totals, state changes, NAV bridge, distribution settlement, signal reproduction, and no partial month.
- A second independent full-period engine using the same pinned OHLC/action snapshot and official-only distribution ledger matched the primary daily equity curves within $0.00000000524, daily returns within 5e-11, daily fees within 5.82e-11, shares within 5.01e-11, and had zero state mismatches. 229 valid base-signal months and all 239 QQQ-lead decisions matched.
- Second-engine validation bundle SHA-256: `dab9df4031c74ebbe1b2938a623383b783f27634a7b4bc5f2655d3f6b45470e8`; independent engine source SHA-256 `cd4a58b3ebcb97c4e4912e023d74b572688f44066356a3595adbaad019142c5e`.
- All final artifacts are archived at `/Investment_Research/Independent_Audit_2026-12-08/Phase_2B_Final_OfficialOnly/`.
- The model remains the audit subject only; no strategy adoption or replacement of Leading Candidate A has been authorized. Remaining step is final review/disposition of documented source exceptions and audit sign-off.


### 2026-12-08 — independent second implementation passed

- Added `research/audit/independent_second_implementation.py`, a separately coded signal and position/cashflow engine. It does not import the primary engine; it uses an independent monthly signal path and bisection-based transaction-cost solver.
- Local reconciliation: 239 monthly signals, zero base/QQQ decision or missingness mismatches; 10,024 daily portfolio rows; maximum daily NAV difference $0.0000000091; 1,883 trade rows with zero missing/extra keys; 1,114 distribution entitlement rows with zero missing/extra keys; zero payable-date/payment-session mismatches; 22 event-window rows with zero missing/extra keys.
- Trade-notional max difference $0.0000000087; fee max difference $0.0000000000024; distribution cash amount max difference $0.000000000011; peak-to-trough event return difference < 5e-16.
- Full two-engine GitHub Actions workflow succeeded: run `48139757056`, artifact `16203302133`, ZIP SHA-256 `12f0cc3962b2d4a40070195ef3e01e19e1465812ad9892ac968562b4f052df0f`.
- Workflow ran 8 synthetic accounting primitive tests, 2 Rule A end-to-end integration tests, primary explicit-cashflow engine, independent second engine, and full signal/trade/distribution/NAV/event reconciliation. All passed.
- Current audit report: `research/audit/INDEPENDENT_AUDIT_READINESS_REPORT_2026-12-08.md`. Current run manifest: `research/audit/audit_run_2026-12-08_official_only_manifest.json`.
- Remaining gates: broaden synthetic edge-case coverage; prepare evidence package for external independent reviewer. This is not yet a third-party audit opinion.


## 2026-12-15 — post-2019 membership audit: two confirmed effective-date errors

- Extracted the archived Wikipedia change table from revision 1361794875 (2026-06-30): 155 rows from 2019-01-18 through 2026-06-30. Raw post-2019 CSV SHA-256: `d98e1762226bd3aacad148e713ea5be1a802ae5d5c9831573b9230f2b32d8e75`. Library copy: `/Investment_Research/wiki_change_log_post_2019_2026-06-30.csv`.
- Confirmed two effective-date errors in the replay: BHF was removed one session early (official removal 2019-04-03, not 2019-04-02); FLR was removed one session early (official removal 2019-06-04, not 2019-06-03). Primary sources are the S&P DJI Dow/Brighthouse release (2019-03-26) and Corteva/Fluor release (2019-05-28).
- Built isolated cumulative correction v2; original release files remain unchanged. Successful workflow: `49552421390`; artifact `16884168817`; corrected members SHA-256 `e226a6177da19bb063ca06530b77db8be41efb5f67a3f8a8d0da9ccf16653320`; corrected intervals SHA-256 `79ad43f47ff03759adad50c7683cbee6a5aa7ed6b5f97daabbc6ba6962dcd1f9`. Only BHF and FLR intervals changed.
- Rebuilt true 52-week highs/lows twice with identical December 15 price and recycled-ticker inputs, once with original membership intervals and once with corrected v2 intervals. Successful workflow: `49552608593`; artifact `16883549423`. Outputs differ only on 2019-04-02 and 2019-06-03. On 2019-06-03, new lows change 16 -> 17 and net new highs -1 -> -2. This is a data-impact check, not a portfolio or strategy test.
- Corrected true high/low series archived at `/Investment_Research/sp500_true_new_high_low_corrected_membership_v2_2019.csv`; paired impact report and manifest also archived in `/Investment_Research/`.
- Full audit is not complete: 153 of the 155 event rows still require independent S&P DJI primary-source reconciliation, and manual post-2026-06-30 changes require a separate audit. Do not call the entire post-2019 bridge verified.
- No Candidate A/B rules, parameters, allocations, challenger rules, or strategy conclusions changed.


## 2026-12-15 — SW/WRK price-lineage and 251-session lookback issue found

- Repository membership handoff is WRK ending 2024-07-08 and SW beginning 2024-07-08. SEC/company filings confirm SW's NYSE shares first traded July 8, 2024; before that date there was no U.S. domestic public market for SW ordinary shares. Merger consideration was one SW share plus $5 cash per WRK share. No S&P DJI primary index-treatment release was located; Bloomberg reported S&P's statement that WestRock was the survivor for index purposes.
- Selected price sources: SW Yahoo, 1,894 rows from 2008-06-17 to 2026-12-14; WRK Tiingo, 2,273 rows from 2015-06-24 to 2024-07-05. On 182 common pre-merger dates, adjusted-close correlation 0.763; 91.8% differ by >5%; daily return correlation 0.262; sign agreement 55.8%.
- On SW's first S&P 500 membership date (2024-07-08), its prior 251 Yahoo observations span 2022-08-16 through 2024-07-03: 692 calendar days and 473 SPY trading sessions. The builder's 251-row rolling window is therefore not a 251-market-session window for SW.
- Audit report: `research/MEMBERSHIP_SW_WRK_PRICE_LINEAGE_AUDIT_2026-12-15.md`. Extraction workflow: `49553231918`; 251-observation span workflow: `49553521688`. Data evidence stored in `/Investment_Research/SW_WRK_*`.
- Treat the existing true-high/low series and its incremental diagnostic as provisional for SW history and per-ticker session lookback. Do not splice raw WRK to SW or use pre-listing Yahoo SW history without validated merger adjustment and source lineage. No price data or strategy rules were changed.


## 2026-12-15 — HWM stale source selection confirmed; 251-session audit corrected

- The true-high/low builder selects one source per ticker by maximum count after filtering positive high/low. For HWM, it selects `kaggle-splice` (5,206 rows) ending 2016-10-31, despite a Yahoo source with 2,543 rows from 2016-11-01 through 2026-12-14. HWM is a current member; the selected source is stale and makes the builder's 251-row eligibility flag false-positive.
- Re-ran current-member 251-session coverage with the builder's exact OHLC-valid source filter and row-count source choice. Corrected result: 503 current members; 500 row-eligible; 499 with all 251 prior SPY sessions; HWM is the single false-eligible current member. VYLR, HONA, FDXF are recent additions and correctly lack 251 sessions.
- The first coverage diagnostic did not apply the builder's positive high/low filter and incorrectly selected CRSP-splice sources for AEE/FE/MCO. That preliminary four-ticker false-positive result is superseded and must not be reused.
- Workflow: `49554203262`; artifact `16886345437`. Report: `research/true_new_high_low/TRUE_HIGH_LOW_SOURCE_SELECTION_AUDIT_2026-12-15.md`.
- Along with SW's pre-listing Yahoo history / 473-session span issue, this means true-high/low breadth and its prior incremental validation remain provisional until source selection is recency-aware and the lookback uses a common trading-session calendar. No strategy rule changed.


## 2026-12-15 — client-ready Candidates A and B daily allocation report

- User requested the daily allocation report for client-ready Candidates A and B using the most recent available data. Both frozen client-ready definitions were run: Candidate A = SPY/XLU 10-month month-end ratio regime plus 4%/1% early-entry and vol20_declining_3d gate; Candidate B adds the 100% QQQ / 14-month monthly Wilder RSI leadership overlay during Candidate A risk-on periods. No other branch substituted.
- Upstream frozen `prices.parquet` snapshot SHA-256: `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`. Yahoo source rows for SPY, XLU, QQQ, IEF, XLP were each verified through 2026-12-14. Report generated 2026-12-15 using 5,019 common sessions from 2007-01-03 through 2026-12-14.
- Latest completed monthly signal: 2026-11-30. SPY/XLU ratio 16.82552708 vs 16.20525546 on 2026-01-31; 10-month change +3.82759549%, Candidate A risk-on. 14-month monthly Wilder RSI: SPY 66.45396167; QQQ 57.74996164; QQQ does not lead.
- Latest daily SPY close 697.43. Annualized 20-session realized volatility 27.8612%, versus 26.5051% three sessions earlier; vol20_declining_3d gate FALSE on Dec 14. Because monthly regime is risk-on, the temporary defensive-phase early-entry gate is not active.
- Candidate A and Candidate B both show 100% SPY at the Dec 14 close, no pending next-session model action, and 100% SPY as the Dec 15 next-open model target. No actual account positions or fills were supplied; actual holdings are UNKNOWN and must not be equated with model target.
- Successful GitHub Actions workflow: `49555504092`; artifact `16886921269`; artifact SHA-256 `26ddab462f610f43ffb909b151b88fd82e62332f8b17fadd2b8a26ae42961e20`. The first attempts failed and were superseded by this successful run; do not cite those failed runs as the final report.
- Client-ready report, JSON summary, and source manifest committed under `research/client_ready_daily_report/`; report commit `7cbec9b65ec9faf73651885eb2ca5f9f9b5c1408`, summary commit `94493285b3eea17196bac57d89d049a55d8444c2`, manifest commit `a6f4d1201fdfe6e29548b61f1488cb8469b67537`. Full output package and individual state/event CSVs saved to Library folder `/Investment_Research/Client_Ready_Daily_Allocation_2026-12-15/`.
- Daily status report does not calculate account share quantities, NAV, or fees, and does not submit orders. 5 bps per traded side remains the modeling assumption. Candidates remain not approved for live deployment; no strategy rules or historical conclusions changed.


## 2026-12-15 — broad theory testing resumed; NFCI early-entry gate screened

- User explicitly broadened the research scope: test new technical, macroeconomic, and sentiment theories against the frozen client-ready Candidates A and B; prioritize screening for incremental model value over prolonged data discrepancy investigations. Keep both candidates unchanged; each idea is an isolated challenger. If a theory looks promising, then perform deeper source/data validation.
- Recovered and preserved the correct client-ready A/B definitions: Candidate A = SPY/XLU 10-month monthly relative strength; Candidate B = A plus QQQ 14-month monthly Wilder RSI leadership during risk-on. Both include the frozen 4% rebound / 1% buffered reversal early-entry sleeve, 50% SPY plus 50% saved pre-entry allocation, 20-session volatility declining versus three sessions earlier, actual raw entry-session open for the 1% stop, next-open restore, and fresh-lower-close rearming.
- First new macro screen: Chicago Fed NFCI < 0 required for new 4%/1% early-entry signals only. NFCI has no exit authority and cannot override monthly risk-on. Weekly observations are treated as available on Thursday (observation Friday + 6 calendar days) to avoid using unreleased data.
- Successful run 49557339803; artifact 16886287958; artifact digest 865088566a8061e53095068d293dbf01735cc7543889bbad5e3a78cb3d932126; code commit 66f8712f1e7e85414c23b9fb5c52d9daae65316c. Script research/nfci_early_entry_gate_screen.py; workflow .github/workflows/nfci-early-entry-gate-screen.yml; report research/NFCI_EARLY_ENTRY_GATE_SCREEN_REPORT_2026-12-15.md.
- Inputs: prices snapshot SHA-256 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba; NFCI CSV SHA-256 e359d520835439a1749f3bd0f96bb7ccddd873160011cf5dd541a5ad295ce936; 5,019 common sessions, 2007-01-03 through 2026-12-14. Latest available NFCI observation was -0.422 for 2026-12-04, available 2026-12-10.
- Preliminary adjusted-open/adjusted-close proxy results: A control $991,082.56 / 12.1869% CAGR / -17.3093% max DD; A + NFCI gate $989,290.63 / 12.1767% / -17.3093%. B control $1,141,508.05 / 12.9846% / -19.2467%; B + NFCI gate $1,140,635.38 / 12.9802% / -19.2467%. The gate slightly reduced volatility and marginally improved Sharpe, but lowered ending wealth and did not improve max DD. It reduced early entries 36 to 24 and buffered reversals 27 to 17, with 207 qualifying signal-days vetoed.
- Disposition: do not adopt this broad NFCI gate in the tested form. It did not meet the improvement bar. This screen does NOT reproduce the prior explicit-cashflow 4%/1% benchmarks (approximately A $1,047,564 / 12.52% CAGR; B $1,206,693 / 13.32%); it is a matched preliminary proxy comparison only. Do not replace the explicit-cashflow references or start a full reconciliation for this rejected theory.
- Next research: test a credit-specific financial-conditions signal separately (not as a tuned NFCI threshold), then proceed to sentiment and other technical hypotheses. Preserve the frozen A/B definitions and 5-bps-per-side convention.


## 2026-12-15 — NFCI credit subindex early-entry gate screened and rejected

- Second macro theory: require the latest publicly released Chicago Fed NFCI Credit Subindex (NFCICREDIT) to be below zero before permitting a new 4%/1% early-entry signal. The gate affected only early entry; it had no exit authority and did not override monthly risk-on signals.
- Successful run 49557923181; artifact 16886333448; artifact digest be2146ab3d3a9e014056b185d02256c7b6de7b0d1c335633b3f75e51be347988; report research/NFCI_CREDIT_SUBINDEX_EARLY_ENTRY_GATE_SCREEN_REPORT_2026-12-15.md. Script research/nfci_credit_subindex_early_entry_gate_screen.py; workflow .github/workflows/nfci-credit-subindex-early-entry-gate-screen.yml.
- Inputs: price SHA-256 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba; NFCICREDIT SHA-256 f628fb143749319264866dcb50dfce9e4304b65226ca2eeb9c4334df28f61b86. Same 5,019 sessions, 2007-01-03 to 2026-12-14. Latest available credit subindex +0.007 for week ending 2026-12-04, released 2026-12-09.
- Results: A control 12.1869% CAGR / -17.3093% max DD versus credit gate 11.2424% / -17.3093%; B control 12.9846% / -19.2467% versus credit gate 12.0423% / -19.2330%. Ending wealth declined 15.52% for A and 15.38% for B. Volatility fell slightly but Sharpe worsened. Entries fell 36 to 13 and reversals 27 to 8; 516 qualifying entry-signal days were vetoed.
- Disposition: reject the below-zero credit-subindex gate as too restrictive. Do not optimize the threshold. As with the broad NFCI screen, adjusted-price proxy accounting is preliminary and absolute returns do not replace the explicit-cashflow benchmark.
- Next: move to a separate technical confirmation hypothesis for the 4%/1% reentry mechanism, then a sentiment test where historical source access and release timing are defensible.


## 2026-12-15 — weekly MACD early-entry confirmation screened and rejected

- Technical theory: require the latest completed weekly SPY MACD histogram (12-week EMA minus 26-week EMA minus 9-week signal EMA) to be strictly positive before permitting a new 4%/1% early-entry signal. The gate did not affect monthly allocations or exits.
- Successful run 49558630178; artifact 16887168353; digest 45d2b880d2d810dae5d8b66bbc1024d02999aa977d099914e09ca1d53c861df6. Report research/WEEKLY_MACD_EARLY_ENTRY_GATE_SCREEN_REPORT_2026-12-15.md; script research/weekly_macd_early_entry_gate_screen.py; workflow .github/workflows/weekly-macd-early-entry-gate-screen.yml.
- Pinned price SHA-256 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba; 5,019 sessions 2007-01-03 through 2026-12-14.
- Results: A control 12.1869% CAGR / -17.3093% max DD vs MACD gate 11.0531% / -17.4227%; B control 12.9846% / -19.2467% vs MACD gate 11.8431% / -21.0205%. Ending wealth fell 18.34% for A and 18.33% for B. Sharpe declined in both. Early entries fell 36 to 27; reversals 27 to 19; 263 qualifying signal days vetoed.
- Disposition: reject the weekly MACD histogram > 0 gate as too late for the early-entry objective. Do not tune MACD parameters. Preliminary adjusted-price proxy accounting only; not the explicit-cashflow benchmark.
- Next research: test a sentiment-based reentry confirmation on the CNN Fear & Greed overlap period beginning 2021-02-01, with the actual CNN-era data and a one-session publication lag.


## 2026-12-15 — CNN Fear & Greed early-entry gate screened and rejected

- Tested a distinct sentiment hypothesis on current client-ready A/B: require prior XNYS session CNN Fear & Greed >25 (outside Extreme Fear) before permitting a new 4%/1% early-entry signal. The gate was active only from the CNN-era overlap beginning 2021-02-01; pre-overlap model paths were identical to control. Same 5-bps-per-side assumption and same existing model rules.
- Successful run 49559600657; artifact 16888980795; digest 8c57ed0dfc1efe05aa8354455f29924a233c0b555296aab3d446ae8d62502fd9. Report research/CNN_FEAR_GREED_EARLY_ENTRY_GATE_SCREEN_REPORT_2026-12-15.md; script research/cnn_fear_greed_early_entry_gate_screen.py; workflow .github/workflows/cnn-fear-greed-early-entry-gate-screen.yml.
- Price SHA-256 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba; Fear & Greed CSV SHA-256 d21365e1ac273153c94661961ab1e8e458b9c345baf2e8f2182732e455b082b1; source repo commit 2e6bcba4cb7f7fd7d57c1f47738c68c1b80b67f2. Dataset through 2026-12-11; model availability through 2026-12-14 via one-XNYS-session lag. CNN-overlap exact prior-session coverage 99.9322%; gate disabled rather than using stale data on unmatched sessions.
- Primary 2021-02-01 overlap: A control 11.1518% CAGR / -15.6410% max DD vs gate 10.5979% / -18.1553%; B control 9.6316% / -19.2467% vs gate 9.0852% / -21.7211%. Sharpe declined for both; volatility only marginally declined. Each model had 22 entries and 16 buffered reversals; the gate vetoed 10 signal days and delayed entries.
- Disposition: reject F&G >25 as an early-entry gate. Do not tune. This does not test the separate 10% extreme-greed trim overlay. Older archived four-candidate test used a 10% pro-rata portfolio trim; the literal user proposal to trim 10% of the currently held leading position remains distinct and should be tested on current client-ready A/B if pursued.
- Next: evaluate the literal user-proposed extreme-greed 10% leading-position trim / neutral re-entry overlay on current A/B, using BIL only as the separate sentiment sleeve as previously specified. Preserve model rules.


## 2026-12-15 — literal CNN Extreme Greed 10% leading-position overlay tested on current A/B

- User-proposed overlay was retested on the current client-ready A/B including the frozen 4%/1% early-entry state machine. This test is the literal leading-position interpretation, distinct from the older pro-rata total-portfolio trim test.
- Rule: when prior-close CNN Fear & Greed >=75, trim 10% of the currently held single risk-on leader (SPY for A; SPY or QQQ for B) at next XNYS open. Do not trigger while base model is defensive or in the mixed early-entry sleeve. Hold one 10% BIL sleeve until score returns to 45-55 inclusive; reinvest at next open into the model's then-current base allocation. The remaining 90% continues to follow all base rules. 5 bps per traded side.
- Successful run 49560508573; artifact 16890755903; digest d325058c2b989ef2c4a7fd5435a23f72aa37b6a4eac3ccb07f17fafd8eed6274; report research/CNN_EXTREME_GREED_10PCT_LEADING_POSITION_OVERLAY_CLIENT_READY_AB_REPORT_2026-12-15.md. Script research/cnn_extreme_greed_bil_overlay_client_ready_ab.py; workflow .github/workflows/cnn-extreme-greed-bil-overlay-client-ready-ab.yml.
- Inputs: prices.parquet SHA-256 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba; CNN CSV SHA-256 d21365e1ac273153c94661961ab1e8e458b9c345baf2e8f2182732e455b082b1; BIL Yahoo split-adjusted OHLC SHA-256 b7dcf23d3a8faf54faf387dab1a0d536564c68b045a21e2b256082f032a7afd5; BIL SSGA reconciled distribution ledger SHA-256 a630442ac2452eed9a822298f4926b2487d89752714d8a77e7d353109c420d6a. Data 2011-01-03 through 2026-12-14, 4,011 sessions.
- Results: A control $671,145.08 / 12.6817% CAGR / -17.3093% max DD; overlay $650,621.00 / 12.4625% / -17.3093%. B control $743,501.69 / 13.4076% / -19.2470%; overlay $718,583.18 / 13.1654% / -19.2470%. Ending wealth fell 3.06% for A and 3.35% for B; max DD unchanged; Sharpe slightly lower. In CNN overlap from 2021-02-01, CAGR also declined (A -0.1930 pp, B -0.0959 pp) and max DD did not improve. Overlay triggered 21 times, reentered 21 times, BIL held 616 sessions.
- Disposition: reject this user-proposed overlay in its tested form. It lowers returns, adds turnover, and does not reduce drawdown. The older pro-rata overlay also failed. No BIL allocation is added to the base candidate rules.
- Next research: continue with other independently defined technical/sentiment/macro theories; preserve current A/B. Avoid re-running rejected gates unchanged.


## 2026-12-15 — DGS10 13-week rising-yield defensive BIL substitution screened

- New macro theory: at each completed month-end risk-off signal, if the latest DGS10 available by the signal close is above its value 65 XNYS sessions earlier, replace 75% IEF /25% XLP with 75% BIL /25% XLP. If zero/negative, retain IEF/XLP. The risk-on rules and frozen 4%/1% early-entry state machine are unchanged; early-entry saves/restores the exact defensive mix.
- Successful run 49561624289; artifact 16891100417; digest 37892c0e22dc2e128cd01247cd9e8a0e4e61dc2a96924f79b7739ab255dac848; report research/DGS10_13W_TREND_DEFENSIVE_BIL_SUBSTITUTION_SCREEN_2026-12-15.md. Script research/dgs10_yield_trend_defensive_bil_screen.py; workflow .github/workflows/dgs10-yield-trend-defensive-bil-screen.yml.
- Inputs: price SHA-256 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba; DGS10 CSV SHA-256 a7fd97300ceab88575e387043854d621e6bdfad10d8a31e70de268d02a8dd8f5; BIL Yahoo OHLC SHA-256 b7dcf23d3a8faf54faf387dab1a0d536564c68b045a21e2b256082f032a7afd5; BIL distribution ledger SHA-256 a630442ac2452eed9a822298f4926b2487d89752714d8a77e7d353109c420d6a. Test start 2007-06-01 due BIL launch; end 2026-12-14; 4,916 sessions.
- Full sample: A control $925,706 /12.0645% CAGR /-17.3093% max DD; full BIL replacement $863,851 /11.6685% /-17.3093%. B control $1,066,200 /12.8779% /-19.2470%; full BIL replacement $994,946 /12.4790% /-17.0494%. Full-sample CAGR falls about 0.40pp for both; A max DD unchanged, B improves about 2.20pp.
- Regime results: 2021-02-01 to 2026-12-14 overlap improves A CAGR 11.1517% to 11.6392% and max DD -15.6412% to -13.7265%; B CAGR 9.6314% to 10.1123% and max DD -19.2470% to -17.0494%. Sharpe improves in overlap. 2011-2020 CAGR declines about 0.94-0.96pp. Selected 2022 bear-market peak-to-trough loss improves A -12.37% to -8.73%, B -15.81% to -12.32%; 2018 Q4 worsens.
- Latest DGS10 observation available at 2026-12-14 close: 4.88% on 2026-12-11; 13-week change -0.07pp, so the switch is currently inactive. BIL defensive target applied on 752 sessions, average target BIL weight 8.57%.
- Disposition: promising regime-dependent challenger but not adopted because full-sample CAGR falls and earlier-period performance weakens. Next fixed robustness test is a half substitution of the IEF sleeve (37.5% IEF /37.5% BIL /25% XLP) under the same 13-week positive DGS10 rule. This is not a threshold sweep. If partial substitution looks materially better, then audit BIL/DGS10 lineage before promotion.


## 2026-12-15 — half IEF-to-BIL yield-trend substitution is strongest current challenger; validation warranted

- Fixed robustness variant of the DGS10 theory: when 13-week DGS10 change is positive at completed month-end, replace half the 75% IEF sleeve with BIL, producing 37.5% IEF /37.5% BIL /25% XLP. Otherwise keep 75% IEF /25% XLP. All risk-on and frozen 4%/1% rules unchanged.
- Successful run 49562264312; artifact 16892395572; digest efac7084db81394bbc51b846262708e60a66df2bbb50c79f105c1dba57543a01; report research/DGS10_13W_TREND_HALF_IEF_BIL_DEFENSIVE_SUBSTITUTION_SCREEN_2026-12-15.md. Script research/dgs10_yield_trend_defensive_bil_half_substitution_screen.py; workflow .github/workflows/dgs10-yield-trend-defensive-bil-half-substitution-screen.yml.
- Same inputs as full substitution: price SHA 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba; DGS10 SHA a7fd97300ceab88575e387043854d621e6bdfad10d8a31e70de268d02a8dd8f5; BIL OHLC SHA b7dcf23d3a8faf54faf387dab1a0d536564c68b045a21e2b256082f032a7afd5; distribution ledger SHA a630442ac2452eed9a822298f4926b2487d89752714d8a77e7d353109c420d6a. Test 2007-06-01 to 2026-12-14, 4,916 sessions.
- Full sample: A CAGR 12.0645% control vs 11.8741% half-substitution; max DD unchanged -17.3093%. B CAGR 12.8779% vs 12.6861%; max DD improves -19.2470% to -18.1281%. Ending wealth falls about 3.27% for both; volatility modestly lower; full-sample Sharpe slightly lower.
- 2021-02-01 overlap: A CAGR improves 11.1517% to 11.4028%, max DD -15.6412% to -14.6677%, Sharpe 0.8979 to 0.9337. B CAGR 9.6314% to 9.8791%, max DD -19.2470% to -18.1281%, Sharpe 0.6694 to 0.6919. 2011-2020 CAGR falls about 0.47-0.48pp. 2022 correction improves; 2018 Q4 worsens.
- Disposition: strongest risk-reduction challenger in this batch; still not adopted because full-sample CAGR and Sharpe are slightly lower and effects are regime-dependent. It merits the targeted data validation user asked for after a promising result: verify BIL OHLC against independent NAV/price source and distribution ledger; verify DGS10 release timing/vintage against Treasury H.15/ALFRED; then rerun through explicit-cashflow client-ready accounting. Do not change live Candidate A/B before validation and user approval.


## 2026-12-15 — CNN Fear & Greed delayed-entry gate screened and rejected

- Hypothesis: require previous-XNYS-session CNN Fear & Greed score >25 before allowing a new 4%/1% early-entry signal. Gate has no exit authority, and applies only from CNN overlap beginning 2021-02-01; before that, challenger equals control.
- Successful run 49559600657; artifact 16888980795; digest 8c57ed0dfc1efe05aa8354455f29924a233c0b555296aab3d446ae8d62502fd9; code commit 370bfde9fb8e353db3fe82e3c1ec98027f163114. Script research/cnn_fear_greed_early_entry_gate_screen.py; workflow .github/workflows/cnn-fear-greed-early-entry-gate-screen.yml; report research/CNN_FEAR_GREED_EARLY_ENTRY_GATE_SCREEN_REPORT_2026-12-15.md.
- Inputs: prices SHA-256 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba; sentiment archive whit3rabbit/fear-greed-data pinned commit 2e6bcba4cb7f7fd7d57c1f47738c68c1b80b67f2; CSV SHA-256 d21365e1ac273153c94661961ab1e8e458b9c345baf2e8f2182732e455b082b1. Sample 2011-01-03 to 2026-12-14 (4,011 sessions); CNN overlap 1,475 sessions; exact prior-session coverage 99.932%; missing observations disable gate.
- Results: A control 12.6972% CAGR / -17.3093% max DD vs gate 12.4903% / -18.1553%; B control 13.4233% / -19.2467% vs gate 13.2150% / -21.7216%. Ending wealth fell 2.89% for both; overlap CAGR fell about 0.55 pp; drawdowns worsened. 10 qualifying signals vetoed, although total entries/reversals remained 22/16 due to later signals.
- Disposition: reject waiting for F&G to leave Extreme Fear; do not optimize 25. A separate contrarian test may examine whether extreme fear relaxes the existing volatility-decline gate, retaining 4% rebound and 1% reversal.
- Accounting is adjusted-open/adjusted-close proxy, not explicit-cashflow benchmark. Absolute values are not replacements for established benchmark results. Archive package uploaded to Library under Investment_Research/CNN_Fear_Greed_Early_Entry_Gate_Screen_2026-12-15/.


## 2026-12-15 — CNN Extreme Fear entry assist screen found promising return improvement

- A separate successful run (49563222280, artifact 16893051390, digest 1618104a8779141d2009d276693cb5b5215bc3dacecf977c3edcea999b73a164) tested whether prior-session CNN Fear & Greed <=25 can substitute for the 20-session realized-volatility-declining gate after the mandatory 4% rebound. Existing 1% buffered reversal, saved-allocation restoration, and rearm rules remain unchanged. Active only in CNN-era overlap from 2021-02-01; exact prior-session data required; 5 bps per side.
- Report research/CNN_FEAR_GREED_EXTREME_FEAR_ENTRY_ASSIST_SCREEN_REPORT_2026-12-15.md; script research/cnn_fear_greed_extreme_fear_entry_assist_screen.py; workflow .github/workflows/cnn-fear-greed-extreme-fear-entry-assist-screen.yml.
- Full sample 2011-2026: A ending value $672,619 to $695,325, CAGR 12.6972% to 12.9321%, max DD unchanged -17.3093%; B ending value $745,141 to $770,293, CAGR 13.4233% to 13.6596%, max DD worsened slightly -19.2467% to -19.3138%. Sharpe improved slightly for both.
- CNN overlap: A CAGR 11.1518% to 11.7828%, max DD -15.6410% to -15.6382%, Sharpe .8979 to .9306. B CAGR 9.6316% to 10.2539%, max DD -19.2467% to -19.3138%, Sharpe .6695 to .7004.
- 7 assisted entry signals; total early entries remain 22 per model; buffered reversals 16 to 15; early-entry sessions 773 to 828. Main adverse effect: 2022 peak-to-trough losses worsen A -12.37% to -14.26%, B -15.81% to -17.63%. This improves return/recovery participation but is not pure risk reduction.
- Disposition: promising return-enhancement challenger, not adopted. Next test is a 2x2 ablation on current A/B: control, extreme-fear assist only, half IEF-to-BIL yield substitution only, and both combined. The combined variant should show whether BIL defensive substitution offsets the fear-assist 2022 drawdown penalty. Then audit promising inputs and rerun with explicit-cashflow engine.


## 2026-12-15 — BIL official SSGA NAV and distribution lineage audit completed

- Independent audit script research/audit_bil_official_nav_distribution_lineage.py; workflow run 49563810172; artifact 16891761901; digest 82765a0bb19d5067df27e94f2070fb7f38e471980d0a0c7a1ede715ec1a94c94; code/workflow commit 0c34ae7f86cbfc48d6a7eb9520df077ed25dfb32. Report research/BIL_OFFICIAL_SSGA_NAV_DISTRIBUTION_LINEAGE_AUDIT_2026-12-15.md.
- SSGA NAV workbook 4,921 rows, 2007-05-30 to 2026-12-14; Yahoo BIL OHLC 4,918 rows same date range. All 4,918 Yahoo dates are exact XNYS sessions; no missing/extra trading sessions. Three SSGA NAV-only dates: 2012-10-29, 2012-10-30, 2014-04-18.
- Reverse split 1-for-2 effective 2017-11-30. Median Yahoo close / raw NAV is 2.000077 pre-split and 1.000066 post-split; pre-split NAV/distributions must be doubled for Yahoo current-share basis. No ledger split-factor mismatches.
- After split adjustment, mean/median market premium to NAV +0.0090%/+0.0059%; p05 -0.0209%, p95 +0.0562%, p99 +0.1081%; max premium +0.6491% (2008-09-29), max discount -0.2738% (2008-12-29). Eight days exceeded 25 bps absolute and one exceeded 50 bps.
- Official SSGA distribution workbook and repository ledger both have 234 rows and exact matching dates; all 234 raw amounts match within $0.000001. Split-adjusted amounts match 233/234; one documented 2022-03-01 override of $0.022 (SSGA workbook shows zero, corroborated by Yahoo and DivTrkr). Official 2026-12-01 $0.29709 included although Yahoo action field omitted it.
- Cumulative total return multiples: Yahoo close plus SSGA distributions 1.316503 vs SSGA NAV plus distributions 1.317389 (difference -0.000886, about -8.86 bps). Yahoo adjusted-close cumulative multiple 1.316832 (difference -5.57 bps vs NAV). Daily return corr ~0.32 due small market-price/NAV noise; mean absolute daily difference 1.51 bps, p95 4.46 bps, max 42.14 bps. Latest 2026-12-14 NAV 91.515586 vs Yahoo close 91.519997 (+0.0048% premium).
- Disposition: BIL OHLC and distribution ledger pass targeted independent NAV/issuer-lineage screen with one explicit 2022 override. Yahoo OHLC remains execution price; SSGA NAV is independent valuation cross-check. Audit bundle uploaded to Library Investment_Research/BIL_Official_SSGA_NAV_Distribution_Audit_2026-12-15/.
- Next: correct DGS10 point-in-time availability. H.15 is released at 4:15 p.m. ET, after the 4:00 p.m. ET equity close, and is posted next Federal business day after the observation. The previous DGS10 script used obs_date+1 calendar day, which can make Friday observations appear available Monday before the Monday H.15 release. Correct availability is next XNYS session after the H.15 release date. See Fed H.15 release schedule and dated examples in official sources.


## 2026-12-15 — DGS10 H.15 release timing corrected; half-BIL result superseded by release-aware run

- Important correction: the first DGS10 screens used a next-calendar-day shortcut. H.15 is released at 4:15 p.m. ET on the next Federal business day, after the 4:00 p.m. equity close. A DGS10 observation becomes usable at the close of the next XNYS session after the H.15 release. The corrected calendar includes special federal closures 2018-12-05 and 2025-01-09. The initial one-calendar-day DGS10 mapping is too early and superseded.
- Authoritative corrected half IEF-to-BIL run: 49564885833; artifact 16892323196; digest 73b0adfeb172800bd7588c51098f6928c230228effa916426d576e6467371b25; report research/DGS10_H15_RELEASE_AWARE_HALF_IEF_BIL_SCREEN_2026-12-15.md; script research/dgs10_yield_trend_defensive_bil_half_substitution_corrected_release_screen.py; workflow .github/workflows/dgs10-h15-release-corrected-half-bil-screen.yml.
- Corrected full sample: A control CAGR 12.0645% vs half-BIL 11.8413%, max DD unchanged -17.3093%; B control 12.8779% vs half-BIL 12.6531%, max DD improves -19.2470% to -18.1281%. Overlap 2021-2026 still improves A CAGR 11.1517% to 11.4028% and max DD -15.6412% to -14.6677%; B 9.6314% to 9.8791% and max DD -19.2470% to -18.1281%. Average BIL target weight 4.44%, 772 sessions.
- Corrected latest raw DGS10: 4.88% for 2026-12-11, released 2026-12-14 at 4:15 p.m. and usable 2026-12-15 close. Latest usable at 2026-12-14 close was 4.93% for 2026-12-10; 65-session change +0.10pp. If defensive at that signal, half-BIL would be selected. Candidate A/B were both risk-on 100% SPY at the latest close, so no current allocation effect.
- Earlier one-calendar-day screens 49561624289 and 49562264312 are preliminary/superseded for DGS10 timing. Full 75% IEF-to-BIL replacement has not been rerun with the corrected release calendar.
- Combined 2x2 ablation script was corrected to use H.15 release-aware DGS10 timing. The authoritative combined run is pending; ignore any earlier one-calendar-day combined output.


## 2026-12-15 — corrected H.15 timing 2x2 ablation completed; combined challenger merits explicit-cashflow audit

- The 2x2 ablation was run on the frozen client-ready A/B: CONTROL; FEAR_ASSIST_ONLY; HALF_BIL_ONLY; COMBINED. It tests the 2021+ CNN Fear & Greed <=25 substitution for the 20-session declining-volatility gate after the mandatory 4% rebound, and the 13-week positive DGS10 half-IEF-to-BIL defensive substitution (37.5% IEF /37.5% BIL /25% XLP). No base model rules changed.
- **Important correction:** the 2x2 run uses point-in-time H.15 availability: next Federal business day at 4:15 p.m. ET, after equity close, then next XNYS session as the first close at which the observation is usable. Includes special Board closures 2018-12-05 and 2025-01-09. Do not use the earlier one-calendar-day DGS10 mapping or the first combined run 49564789551; it was superseded because it used the early availability mapping. The valid corrected run is 49565263891.
- Corrected run 49565263891; artifact 16892198801; digest 2a6ce9f28e732886aea67f7cf12096e077c39e1446ab362eff5e0652d179b74e; code commit 76df0b6658ea56047bbb1c6504d432e648fc13fa. Report research/COMBINED_CNN_EXTREME_FEAR_DGS10_HALF_BIL_2X2_ABLATION_REPORT_2026-12-15.md; script research/combined_cnn_extreme_fear_dgs10_half_bil_ablation.py; workflow .github/workflows/combined-cnn-extreme-fear-dgs10-half-bil-ablation.yml.
- Data: 4,916 sessions 2007-06-01 to 2026-12-14. Prices SHA 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba; DGS10 SHA a7fd97300ceab88575e387043854d621e6bdfad10d8a31e70de268d02a8dd8f5; CNN archive commit 2e6bcba4cb7f7fd7d57c1f47738c68c1b80b67f2, CSV SHA d21365e1ac273153c94661961ab1e8e458b9c345baf2e8f2182732e455b082b1; BIL OHLC SHA b7dcf23d3a8faf54faf387dab1a0d536564c68b045a21e2b256082f032a7afd5; BIL distribution ledger SHA a630442ac2452eed9a822298f4926b2487d89752714d8a77e7d353109c420d6a.
- Results: A CONTROL $925,706 /12.0645% CAGR/-17.3093% max DD; FEAR_ONLY $956,955 /12.2551%/-17.3093%; HALF_BIL_ONLY $890,346 /11.8413%/-17.3093%; COMBINED $929,999 /12.0911%/-17.3093%. B CONTROL $1,066,200 /12.8779%/-19.2470%; FEAR_ONLY $1,102,190 /13.0699%/-19.3139%; HALF_BIL_ONLY $1,025,468 /12.6531%/-18.1281%; COMBINED $1,071,136 /12.9046%/-17.0381%.
- Combined vs control: A ending wealth +0.46%, CAGR +0.0265pp, max DD unchanged, Sharpe +0.0041; overlap CAGR +1.082pp and overlap max DD improves 2.382pp. B ending wealth +0.46%, CAGR +0.0267pp, max DD improves 2.209pp, Sharpe +0.0031; overlap CAGR +1.067pp and overlap max DD improves 2.209pp. The combination offsets most of the half-BIL full-sample return penalty while retaining B's drawdown improvement. It does not dominate fear-only on CAGR/Sharpe; for B it trades ~0.165pp CAGR and ~0.0059 Sharpe for ~2.276pp lower max DD. In selected 2018 Q4 window BIL substitution worsens losses; 2022 peak-to-trough losses are slightly worse despite modestly improved within-window worst drawdown.
- Disposition: promising Candidate B risk-reduction challenger; not adopted. Candidate A has no full-sample max-DD improvement. Next task: versioned explicit-cashflow 2x2 engine, preserving current monthly and 4%/1% state machine; BIL distributions should be accrued on ex-date to prior holders and paid on official payable dates. Use official SSGA workbook payable dates, keep the 2022-03-01 $0.022 override as a flagged sensitivity, and compare COMBINED B against FEAR_ASSIST_ONLY B and CONTROL B. Do not change live candidates before user approval.
- Full calculation package uploaded to Library Investment_Research/Combined_CNN_Extreme_Fear_DGS10_Half_BIL_2x2_Ablation_2026-12-15/.


## 2026-12-15 — CNN official API adopted for next audit; BIL payable-date anomaly corrected

- CNN official graphdata audit run 49566405649, artifact 16892539025, digest 9cf6da77145f7afccfb91a5e50d7a2a61c50e834a96d74a081bdedb557036dc7. Official endpoint: https://production.dataviz.cnn.io/index/fearandgreed/graphdata/2021-02-01. 1,474 archive/API dates matched; 1,473 scores exact; one threshold-class mismatch on 2026-12-11 (archive 24.457 vs official API 27.8); official API also has 2026-12-14 and 12-15, while archive stops 12-11. On 2026-12-14 the model was MONTHLY_RISK_ON, so this one discrepancy did not trigger the fear assist in the 2x2 sample. For the explicit-cashflow audit, use CNN's official API snapshot (save raw JSON and hash), not the third-party archive. Historical revisions remain possible; no point-in-time vintage feed.
- During explicit cashflow preparation, found SSGA BIL distribution workbook row ex-date 2008-03-03 ($0.086739) incorrectly repeats record date 2008-02-05 / payable date 2008-02-11. Three independent dividend sources (TradersUnion, FinanceCharts, DividendSpot) corroborate record date 2008-03-05 and payable date 2008-03-11. Builder now applies a separately flagged date-only correction (`date_override=true`); SSGA ex-date and amount remain unchanged. This is separate from the 2022-03-01 $0.022 amount override.
- New builder: research/audit/build_cnn_official_api_csv.py. BIL payable-date builder: research/audit/build_bil_cashflow_distribution_ledger.py. Explicit-cashflow engine: research/audit/client_ready_ab_bil_explicit_cashflow_v1.py. Workflow: .github/workflows/client-ready-ab-bil-explicit-cashflow-v1.yml.
- First explicit-cashflow workflow attempts failed before engine execution due the BIL workbook's invalid 2008 payable date; builder correction is now in place. Next run should execute the 2x2 position/share/cash/receivable audit, with 5 bps per traded side, actual BIL payable-date reinvestment, DGS10 H.15 corrected timing, and CNN official endpoint data.


## 2026-12-15 — True constituent 52-week high/low breadth corrected and screened

- Corrected the builder to align each constituent's lookback to the canonical SPY session ordinal using a 251-session RANGE window. A member is eligible only when all 251 prior SPY sessions have valid highs/lows; no forward-fill. Code PR #2 merged in `f8a37e4a0024c34893fd568ed6e9fcba0324237f`.
- The first dedicated workflow attempt stopped at its Dec 12 prices hash check because the upstream `data` release asset had been replaced. Do not silently reuse the Dec 12 label. Successful Dec 15 paired membership workflow run `49570920962`, artifact `16896071905`, digest `5791828ae8d2e67e9c8765bcf4eb8264dfc8442b5edd4b4b3743fc9bec5a176b`, used prices SHA `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`, membership intervals SHA `bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa`, recycled tickers SHA `58cf35bc54c5c7d93c5ea60039965bc4293cf8fdfb29bedef0b8aac369c16375`.
- Corrected series: 8,041 rows, 1995-01-03 to 2026-12-14; 3,312 rows pass both 95% price and eligible-history coverage gates, beginning 2011-10-11. Dec 14 reading: 2 new highs, 15 new lows, net -13; 499/503 members have complete 251-session histories; eligible coverage 99.20%.
- BHF membership correction changes output on 2019-04-02 only and has a very small impact on breadth percentages.
- Preliminary 2016-2026 chronological screen used SPY Yahoo adjusted-close data through 2026-12-03 (same dominant vendor as Dec 15 source selection, but not exact same snapshot). Training 2016-2021 (1,511 obs), holdout 2022-2026-09-09 (1,175 obs). Continuous new-low and combined high/low features degraded holdout Brier/AUC versus the simple price baseline. A binary divergence feature gave only a tiny 60-session Brier improvement with no AUC gain. A 12-episode washout/recovery screen re-entered after 6.75 sessions on average and surrendered early returns without reducing subsequent drawdown. No overlay is promoted.
- Full report: `research/true_new_high_low/TRUE_NEW_HIGH_LOW_PRELIMINARY_VALIDATION_2026-12-15.md`. The dedicated workflow is now pinned to Dec 15 hashes and exports matched SPY prices; matched export has not yet been verified. Candidates A/B remain frozen; no portfolio simulation or allocation change.


## 2026-12-15 — Baa-10Y credit-spread screen prepared; execution pending

- Began the promised credit-spread incremental-value screen against SPY price-only controls. The canonical ICE BofA high-yield OAS (BAMLH0A0HYM2) and investment-grade OAS (BAMLC0A0CM) are now restricted by FRED to a rolling three-year history following the April 2026 licensing change; do not treat current FRED downloads as a full 2007+ history.
- Selected FRED BAA10Y as the long-history proxy: Moody's seasoned Baa corporate yield minus 10-year Treasury constant maturity, daily from 1986. It is not equivalent to high-yield OAS and includes Treasury-yield movement; it is a broad credit-stress measure. FRED's current history is not a full point-in-time ALFRED vintage reconstruction.
- Prepared and merged code/workflow in PR #4, merge commit `8eacd11e6a44f7b74f78e9fbfe3581afcd910434`: `research/credit_spread_baa10y_incremental_screen.py` and `.github/workflows/credit-spread-baa10y-screen.yml`.
- Screen design: BAA10Y observation is first usable on the next XNYS session; price-only, credit-only, and combined L2 logistic models; training 2007 through 2018-09-30 with a 60-session purge; 2019+ chronological holdout; outcomes are next-20-session >=5% drawdown and next-60-session >=8% drawdown. Metrics include Brier, constant-rate Brier, AUC, top-decile alert hit/recall, and forward returns/drawdowns.
- The workflow is pinned to the Dec 15 SPY Parquet hash `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`. Raw BAA10Y is fetched from FRED at runtime and intentionally excluded from uploaded artifacts due Moody's licensing restrictions; only derived metrics and input hashes are retained.
- No successful workflow run or model result is yet available. The GitHub Actions workflow must be manually dispatched if the push event did not start it: https://github.com/kschuyler64-web/sp500-data/actions/workflows/credit-spread-baa10y-screen.yml. Do not claim the screen has run or draw a signal conclusion until its artifact is inspected. Candidate A and B remain frozen.


### Credit-spread screen timing correction — 2026-12-15
- During review of FRED's BAA10Y release page, found that an observation dated Friday Dec 11 was shown as updated Monday Dec 14 at 4:02 p.m. CT. Therefore the BAA10Y observation is NOT usable on the immediately following session's close. The earlier workflow draft's one-session availability assumption was too optimistic.
- Corrected `research/credit_spread_baa10y_incremental_screen.py` in commit `480401914844336b52beda41acba1cd370f19292`: the signal now becomes available on the XNYS session after the first XNYS session following the observation date (conservative two-session lag). This removes after-close lookahead.
- Current BAA10Y last reported value is 1.60 percentage points for 2026-12-11, updated 2026-12-14 at 4:02 p.m. CT. It is a low absolute level, but no full 20-/63-session historical trend or percentile should be inferred from the five observations surfaced in the current page. No model conclusion can be made without the actual full-history run.
- Source: FRED BAA10Y page https://fred.stlouisfed.org/series/BAA10Y/1000. The page explicitly defines the series as Moody's seasoned Baa corporate bond yield less 10-year Treasury constant maturity and includes Moody's licensing restrictions.
- A secondary market-data dashboard reports BAA10Y 1.60 and ICE HY OAS 3.80 on Dec 11, with HY OAS up about 0.92 percentage points year-over-year. Treat this as a contextual cross-check only, not a replacement for the reproducible test or a canonical data source.


## 2026-12-15 — VIX/VIX3M term-structure screen added

- Added and merged PR #5, merge commit `4d73445bccc24d361ef6c83710e55e43cabbfff7`.
- New code: `research/options_vol_term_structure_incremental_screen.py`; workflow: `.github/workflows/options-vol-term-structure-screen.yml`.
- Tests whether CBOE VIX / 3-month VIX3M term structure adds predictive information beyond the same SPY price-only baseline. Inputs: VIX five-year percentile, 5-/20-session VIX change, VIX/VIX3M ratio, 5-session ratio change, and inversion flag.
- Chronological design: train 2009 through 2018-09-30; 60-session purge; 2019+ holdout. Outcomes next-20-session minimum SPY adjusted close <= -5%, and next-60-session minimum <= -8%. Metrics: Brier vs constant-rate, AUC, fixed top-decile alert precision/recall, forward return and drawdown context.
- VIXCLS and VXVCLS are CBOE daily close observations available through FRED. FRED/CBOE pages show the prior close updated around 8:38 a.m. CT next business day, so the screen maps each observation to the next XNYS session's open (unlike BAA10Y, which has a later 4:02 p.m. publication time and uses a two-session lag).
- Current visible values for Dec 11, 2026: VIX 23.25, VIX3M 24.22, term ratio about 0.960; curve is not inverted. Latest five VIX closes Dec 7-11: 23.26, 21.83, 20.73, 26.23, 23.25. This is contextual only, not evidence of predictive improvement.
- No successful workflow run is yet confirmed. Manually dispatch from https://github.com/kschuyler64-web/sp500-data/actions/workflows/options-vol-term-structure-screen.yml if automatic push event did not start.
- Candidate A and B remain frozen. No portfolio simulation or allocation change.


## 2026-12-15 — Earnings-revision data feasibility review

- Began the next independent research arm: whether deterioration in forward earnings expectations adds warning value beyond the existing SPY price baseline, credit spread and volatility term structure. Candidates A/B remain frozen.
- Direct point-in-time analyst estimate history is not freely available as a complete S&P 500 constituent-level dataset. S&P Capital IQ Estimates offers point-in-time snapshots since August 2016, including estimate revisions, but is a commercial dataset. LSEG I/B/E/S history and FactSet historical consensus snapshots are also commercial products. Sources: https://www.spglobal.com/market-intelligence/en/solutions/capital-iq-estimates ; https://www.lseg.com/en/data-catalogue/company-data/ibes-estimates/actuals ; https://insight.factset.com/resources/factset-consensus-estimates-datafeed
- Public evidence confirms that S&P 500 net earnings-revision breadth has been charted historically from the mid-1980s using I/B/E/S, but the freely accessible Yardeni PDF is a plotted chart rather than a clean machine-readable point-in-time series. Do not digitize chart pixels and present them as precise observations without a separate uncertainty audit. Source: https://archive.yardeni.com/pub/sp500squiggles.pdf
- A December 2026 SENS ADVISOR research note reconstructed FactSet's weekly Earnings Insight bottom-up EPS chart at month-end from Jan 2016 to Nov 2026 (131 issues; 120 months scored through Dec 2025). It provides an appendix CSV for annual forecast-error summaries, not the complete monthly point-in-time revision series needed for a proper timing test. The note reports next-year forecasts were too high in 7 of 9 target years, but that is forecast-level bias, not evidence that revisions time market drawdowns. Source: https://sensadvisor.com/market-notes/sp500-eps-forecasts/
- FRED/BEA corporate profits after tax with IVA/CCAdj (CPATAX) is public quarterly macro data from 1947 onward, but it is actual aggregate corporate profits, not analyst estimate revisions; it is revised and released with a lag. It may serve only as a distinct macro earnings/profits proxy, with conservative publication timing and vintage controls, not as a substitute for revisions breadth. Source: https://fred.stlouisfed.org/series/CPATAX
- Research decision: pursue two clearly separated paths. (1) Search for publicly archived FactSet Earnings Insight snapshots and reconstruct a coarse monthly S&P 500 forward-EPS growth/revision-magnitude proxy only where original publication date and value are verifiable. (2) If coverage is too sparse, test a BEA corporate-profits deterioration proxy separately with ALFRED vintage/release-date discipline. Do not merge the two or label either as analyst revision breadth. Do not promote either into Candidates A/B without out-of-sample incremental predictive evidence and a portfolio-level overlay test.
- No earnings-revision model has been run yet. This entry records source feasibility and prevents confusing public aggregate earnings/profits with point-in-time analyst revisions.

## 2026-12-15 — Explicit-cashflow A/B 2x2 audit completed

- User manually dispatched GitHub Actions run 49610733748; run completed success. All workflow steps passed: pinned core prices/signals, BIL OHLC/SSGA workbook download, 234-row payable-date ledger, explicit position-level simulation, artifact upload.
- Artifact ID 16914146538, name client-ready-ab-bil-explicit-cashflow-v1-49610733748, GitHub digest sha256:fc01ab00c4ed421d674772442e761e0a7f6926ce14b560a1e658a83d164e2d80. Local downloaded ZIP hash matches. Artifact contains complete daily holdings/NAV, trades, dividend entitlement/payable ledgers, inputs, hashes, validation and results.
- New report: research/audit/CLIENT_READY_AB_BIL_EXPLICIT_CASHFLOW_AUDIT_RESULTS_2026-12-15.md, commit e316d9f6be6cce6a7ca063d1fed278f68f75d12d.
- Accounting model: $100,000 initial; 2007-06-01 to 2026-12-14 (4,916 XNYS sessions); 5 bps per traded side plus distribution reinvestment fee. Monthly A is SPY/XLU 10-month ratio momentum. B adds 14-month monthly Wilder RSI QQQ leadership when risk-on. Defensive base is 75% IEF / 25% XLP. Fear Assist permits exact prior-XNYS-session CNN Fear & Greed <=25 to replace the declining-20-day-volatility gate after the unchanged 4% SPY rebound; 1% buffered reversal remains. Half-BIL replaces half of IEF with BIL only when DGS10 is above its 65-session lagged observation at completed month-end risk-off.
- Explicit accounting tests PASS: rebalance cost, prior-close ex-date entitlements, payable-date reinvestment fee, split neutrality; no negative holdings, weights sum to 1; NAV bridge residual max 4.66e-10; independent NAV recalc max 2.33e-10; 234 BIL distributions, payable dates complete, no terminal receivables.
- Summary: A control $923,980 /12.0538% CAGR/-17.3169% maxDD; A Fear Assist $955,078/12.2438%/-17.3169%; A Half-BIL $888,683/11.8306%/-17.3169%; A combined $928,219/12.0801%/-17.3169%. B control $1,064,336/12.8678%/-19.2416%; B Fear Assist $1,100,156/13.0592%/-19.3024%; B Half-BIL $1,023,550/12.6423%/-18.1343%; B combined $1,069,085/12.8935%/-17.0346%. SPY B&H $643,721/10.0000%/-55.0890%.
- Interpretation: Candidate B combined is modestly better vs B control: +$4,749 ending wealth (+0.45%), +0.0257 pp CAGR, maxDD improved 2.207 pp, Sharpe +0.0031. This is a risk-reduction challenger, not a proven return enhancer; do not change frozen baseline candidates. B Fear Assist-only has higher CAGR but worsens maximum DD slightly. B Half-BIL-only reduces maxDD by 1.107 pp but costs 0.226 pp CAGR. Combined offsets the return drag and adds drawdown improvement.
- A combined has no full-history maxDD improvement because its maximum drawdown remains 2011, before CNN data availability; on CNN overlap period (from 2021-02-01) A combined improved CAGR +1.0748 pp and overlap maxDD by 2.3959 pp. B combined improved overlap CAGR +1.0586 pp and overlap maxDD by 2.207 pp.
- Crucial attribution nuance: B control maxDD peak/trough was 2021-11-19 to 2023-03-13; B combined trough was 2022-10-20. At combined trough the portfolio was ~49.9% SPY, 18.9% BIL, 18.7% IEF, 12.3% XLP versus control 100% SPY at its later trough. The drawdown improvement comes from the combined early-active/defensive path through the subsequent period; it must not be simplistically attributed to just the BIL coupon or just CNN.
- Selected windows were mixed: B combined 2018 Q4 peak-to-trough -11.02% vs control -10.05% (worse); 2022 Jan-Oct -15.93% vs -15.80% (slightly worse). The improvement in full maximum DD relates partly to the subsequent path after October 2022, through March 2023.
- CNN contributed 7 distinct assisted entries (2022-05-18, 2022-10-05, 2022-10-19, 2025-03-25, 2025-04-10, 2025-04-24, 2025-11-28). Four had buffered reversals 1, 5, 2 and 1 calendar days after entry respectively; another reversal followed the Nov 28 2025 entry after 20 days. This is a whipsaw warning, not a standalone CNN entry endorsement.
- The $0.022 BIL distribution override dated 2022-03-01 had no portfolio impact because no BIL shares were held on that ex-date; sensitivity values for $0 / $0.0215 / $0.022 were identical. Likewise 2008-03-03 date correction to March 5 record / March 11 payable was immaterial because no BIL shares held that ex-date. Cashflow engine and general BIL distribution handling still remain validated for the dates where positions existed.
- Limitations: current DGS10 (no ALFRED point-in-time vintage), official CNN endpoint may have historical revisions, no taxes/spread/market impact/custody fees/interest on temporary cash or receivables, fractional shares.
- Disposition: preserve frozen Candidate A/B. Next test should decompose B combined DD benefit into DGS10/BIL substitution, CNN-assisted entry, and interaction effects with identical dates/signals/5 bps. Then test smaller IEF-to-BIL sleeve fractions and independent chronological holdout before considering promotion.
- Input hashes and full tables are in the report; artifact hash above verified locally.


## 2026-12-15 — BIL defensive-sleeve dose-response sensitivity

- Replayed the position-level explicit cashflow engine from audit run 49610733748 over BIL substitution fractions 0%, 25%, 50%, 75%, 100% of the defensive IEF sleeve. Kept exact saved underlying states, monthly rules, early-entry/1% reversal state machine, DGS10 timing, CNN availability, OHLC, prior-close distribution entitlement, payable-date reinvestment, and 5 bps per traded side unchanged. Tested A/B, CNN assist off/on.
- Strong reproduction check: f=0% reproduces CONTROL; f=50% reproduces HALF_BIL_ONLY and COMBINED from the official audit, to within $0.05 on ending wealth and <~2e-14 on CAGR/maxDD/Sharpe; fee totals within ~1e-9. Residuals all <7e-10. Sensitivity uses same strategy state path and accounting.
- Candidate B, CNN assist OFF, fraction 0/25/50/75/100%:
  - Ending value $1,064,336 / $1,044,568 / $1,023,550 / $1,002,607 / $981,749.
  - CAGR 12.8678 / 12.7596 / 12.6423 / 12.5232 / 12.4022%.
  - MaxDD -19.2416 / -18.6826 / -18.1343 / -17.5950 / -17.0650%.
  - Sharpe 0.9123 / 0.9081 / 0.9026 / 0.8961 / 0.8888.
- Candidate B, CNN assist ON:
  - f=0: $1,100,156; 13.0592%; -19.3024% MaxDD; Sharpe .9214.
  - f=25: $1,085,380; 12.9810%; -18.1705%; .9190.
  - f=50: $1,069,085; 12.8935%; -17.0346%; .9154.
  - f=75: $1,052,683; 12.8042%; -16.6643%; .9109.
  - f=100: $1,036,186; 12.7131%; -16.6643%; .9056.
- Versus B control, B + CNN + 25% IEF substitution gives +$21,044 ending value (+1.98%), +0.1132 pp CAGR, improves MaxDD 1.0711 pp and Sharpe +0.0067. The 50% setup yields +$4,749 (+.45%), +.0257pp CAGR, improves MaxDD 2.207pp. 75% loses $11,653 (-1.10%) and -0.0636pp CAGR, but improves MaxDD 2.5773pp. 100% loses $28,150 (-2.65%) and -0.1547pp CAGR; same maxDD as 75%, so 100% is dominated by 75% in this sample.
- A has no full-history MaxDD improvement at any fraction because the trough remains in 2011 (before CNN sample). Higher BIL fraction reduces A CAGR/Sharpe but improves CNN-overlap drawdown and CAGR, without affecting the earlier full-history maxDD.
- Fraction 25% is an interesting balanced challenger to carry forward for B, not an optimum and not a new baseline. Fraction 50% remains a stronger drawdown-reduction alternative. No fraction is promoted. Next validation: define 25% and 50% ahead of test, evaluate chronological holdout and all major drawdown windows. Distinguish CNN off/on effects and keep underlying state machine frozen.
- Full local results: /mnt/data/fractional_bil_dose_response_results.csv; exact reconciliation: /mnt/data/fractional_bil_reconciliation.csv; script at /mnt/data/fractional_bil_test.py currently uses fixed /mnt/data/cf_audit path and requires refactoring before repository use.


## 2026-12-15 — Previously pending credit and VIX screens executed and dispositioned

- Corrected the earlier status note: both screens ran successfully on push and artifacts were inspected.
- BAA10Y run 49574534038, artifact 16897261168, digest sha256:69a307ff6673c321ac8500d482572f6f3a886ced546a3a93f1f8d461eca6487a. Holdout Jan 2 2019–Sep 18 2026, n=1939. Price-only AUC .6576/.6204 for 5%/20s and 8%/60s events; credit-only .5806/.4988; price+credit .6212/.5263. Combined model has worse Brier than price-only and worse AUC for both labels. BAA10Y is not ICE HY OAS. No overlay promoted.
- VIX/VIX3M run 49574750132, artifact 16898200657, digest sha256:563e1c4142695e88b2884a34216931ecec3d71c4c1ac5a39256e001ab441ba45. Same 1939-observation holdout. Price-only AUC .6470/.6249; vol-only .6025/.5111; price+vol .6446/.5561. Combined Brier shifts are tiny and AUC deteriorates; no overlay promoted.
- Full report: research/credit_vol/BAA10Y_AND_VIX_TERM_STRUCTURE_HOLDOUT_RESULTS_2026-12-15.md, commit 026f38e9ed2114eff628473a6667a71d12ebda49.
- Decision: close these exact feature bundles/definitions to avoid tuning on the same holdout. Neither is added to Candidates A/B. The point-in-time earnings/profits research remains the next distinct research arm.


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


## 2026-12-16 — public earnings-revision source review; no-purchase path identified

- Continued the Estimize point-in-time revision research without purchasing or subscribing to any service. The Estimize 2012+ historical pack remains blocked pending authorized research access; the existing preregistered specification was not changed.
- Identified Factor Watch as the strongest publicly visible no-cost short-history alternative. Its methodology says daily point-in-time analyst FY EPS/revenue consensus snapshots began for S&P 500 members on 2026-06-10, with broader FW 3000 coverage from 2026-07-04. Same fiscal-year comparisons, 1/5/20/60 NYSE-session windows, a 0.1% minimum revision threshold, and a three-analyst minimum are used. This is suitable for prospective monitoring / descriptive checks only; the history is too short for robust training and holdout validation and is not the same feature definition as the Estimize spec.
- Publicly indexed Dec 15 Factor Watch S&P 500 read: approximately $3.25T FY1 expected EPS, -0.01% over five sessions; 51 raised, 45 lowered among 490 covered, net breadth +1.2%. This is mildly positive / near-balanced breadth, not a broad upgrade wave. The accessible page rendering has shown an older Dec 9 read, so future observations must pin exact as-of dates and raw evidence. No predictive result is inferred.
- Yahoo Finance/yfinance provides current EPS trend values (current and 7/30/60/90 days ago) and up/down revision counts (7/30 days). It is not a recoverable historical point-in-time archive; daily collection would create a prospective series only. TickerLake's public design notes confirm this limitation.
- Also reviewed S&P Capital IQ Estimates Snapshot (commercial point-in-time data since Aug 2016), WRDS/I/B/E/S (academic long history but access-gated), Gloom Data (credit/API-gated beyond sample), and SEC XBRL (actuals/guidance, not analyst consensus revisions). No alternative provides an authorized free full-history replacement for Estimize.
- Full source review and disposition: research/earnings/PUBLIC_EARNINGS_REVISION_SOURCE_REVIEW_2026-12-16.md. Decision: no purchase; no proxy substitution into historical model; keep Estimize spec unchanged; Factor Watch may be used as prospective monitor only. Frozen Candidates A/B remain unchanged.


## 2026-12-16 — second-pass public historical earnings-estimate source audit

- Screened additional public alternatives after the initial source review. No new source qualifies as an authorized, broad-universe point-in-time revision archive suitable for the preregistered SPY warning test.
- dAgentBase / FMP quarterly analyst consensus listing (listing ID 25d518d1-9f64-41f8-a8f4-13a452893aae): advertises 175,834 rows for 8,480 US issuers, 2016-01-01 through 2026-09-05, and quarterly consensus low/mean/high plus analyst counts. However, the listing methodology says it fetched FMP's analyst-estimates endpoint and calls the result a static snapshot reflecting what FMP had indexed as of the build date. Its date field appears to identify the fiscal estimate period (sample dates are quarter-end-like), not a documented timestamp of what consensus was known on each historical day. It does not document daily/monthly as-of snapshots or revision timestamps. Not a validated PIT revision history; do not infer historical revision paths from it. Source: https://dagentbase.com/listing/25d518d1-9f64-41f8-a8f4-13a452893aae.
- Gloom Data analyst-estimates revisions API technically documents observedOn, recordedAt, publishedAt, observedAt and asOf controls, but free access is restricted to ten named mega-cap symbols, the most recent 30 days and 25 rows/page. Broader symbols and up to 366 days require paid credits/plan. Not adequate for S&P 500 breadth or historical regime testing; no paid use authorized. Source: https://gloom.sh/datasets/docs/datasets/analyst-estimates.
- S&P Capital IQ Estimates Snapshot remains a credible commercial PIT archive (two-hour snapshots; updates since Aug 2016), but paid access is outside current authorization. I/B/E/S remains the strongest long-history research dataset (monthly consensus from 1976; daily analyst detail from 1983 per university access documentation), but requires institutional WRDS/LSEG access; no unrestricted free archive identified. Sources: https://www.spglobal.com/market-intelligence/en/solutions/capital-iq-estimates; https://libguides.vu.nl/finding-data/ibes.
- Decision: keep the Estimize preregistered historical test blocked pending authorized 2012+ history and terms. Factor Watch and Yahoo/yfinance remain prospective monitors only. Do not use dAgentBase static snapshot rows or Gloom's restricted free sample to claim historical point-in-time revisions. No new model test, purchase, trial, scraping or data collection was initiated. Candidates A/B remain frozen.
- Detailed disposition: research/earnings/SECOND_PASS_PUBLIC_ESTIMATE_SOURCE_AUDIT_2026-12-16.md.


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


## 2026-12-16 — NERI research closed; cross-asset risk-appetite screen initiated

- User directed the project away from the lagging earnings-revisions/NERI research. Mark NERI inactive; preserve existing source audits and chart review as historical research only. Do not continue chart digitization, threshold exploration, or vendor access work unless explicitly requested.
- Research focus returns to earlier market-condition transitions and incremental improvement of frozen client-ready Candidates A/B: (1) deterioration in risk appetite/leadership, (2) liquidation/breadth stress, and (3) repair/recovery. The goal is actionable improvement in downside control without sacrificing recovery participation.
- Existing eliminations retained: NFCI and NFCI Credit early-entry gates rejected; weekly MACD and CNN F&G >25 early-entry gates rejected; BAA10Y and VIX/VIX3M feature bundles did not improve the 2019+ chronological holdout; true 52-week new-high/new-low features did not add robust predictive value and breadth recovery confirmation was late. Do not rerun these same definitions on the same holdout.
- New independent test registered: cross-asset risk-appetite leadership composite. Features are 63-session relative momentum of IWM/SPY, RSP/SPY and XLI/XLP, equally averaged into one feature. It deliberately excludes Candidate A's SPY/XLU ratio and Candidate B's QQQ/SPY RSI to reduce direct overlap with the existing candidate logic.
- Fixed price-only comparator remains SPY 20-session momentum, 20-session annualized realized volatility, distance from trailing 252-session high, and gap versus 50-session SMA. Compare PRICE_ONLY, CROSS_ASSET_ONLY, PRICE_PLUS_CROSS_ASSET for next-20-session >=5% and next-60-session >=8% drawdown labels. Training 2007 through 2018-09-30; chronological holdout from 2019 onward with complete forward labels; StandardScaler fit on training only; L2 logistic regression C=1; fixed top-decile alert budget; month-end diagnostic uses last available trading session per month and same fitted daily models. No feature/window/weight tuning.
- Specification: research/cross_asset_risk_appetite_incremental_screen_spec_2026-12-16.md. Script: research/cross_asset_risk_appetite_incremental_screen.py. Workflow: .github/workflows/cross-asset-risk-appetite-screen.yml.
- Workflow is configured for push/path and manual dispatch. No successful run or result artifact is confirmed yet; do not report predictive results until the workflow run and artifact are inspected. The GitHub Actions dispatch action is not available through the current connector; user can manually dispatch the workflow if push did not automatically start it.
- Data source is Yahoo Finance adjusted daily closes for SPY, IWM, RSP, XLI and XLP downloaded in one run; no forward filling; common dates only. This is a predictive screen, not a portfolio accounting audit. If promising, next steps are a separate event-timing review and paired explicit-cashflow A/B portfolio test with identical dates and 5 bps per traded side.
- Candidates A/B, monthly allocation rules, 4%/1% early-entry state machine, saved-allocation restoration, execution rules, and cost assumptions remain frozen.
- Spec commit dbec21b460d3427de386a2067d21f481729d73cf; initial script commit 743160583e89095d9b3d5961d51864e4ea5a86fe; month-end diagnostic correction commit bc797899ff8764793ba8320fecde6221eabb3845; workflow commit ff7a04f1029ff5d1475532b741a23f63412ca9ef.


### Cross-asset screen implementation review — 2026-12-16
- Code review caught and corrected a forward-label endpoint issue before any run: the input panel must retain prices after the last holdout signal date so 20-/60-session outcomes can be observed. The script now downloads/retains all available data through the retrieval end date while limiting holdout signal dates to 2026-09-18. Correction commit 85a0e6bd6aa1596384f31823cf91a2a98c042870.
- Verified month-end diagnostic selects the last available trading session in each month, not only dates that happen to be calendar month-end.
- No workflow run is visible for the push commits at this time. Manually dispatch .github/workflows/cross-asset-risk-appetite-screen.yml; inspect the run logs and artifact before interpreting any metrics.


## 2026-12-16 — Cross-asset risk-appetite screen completed; no promotion

- User manually dispatched the workflow. Successful run 49881249350; all job steps succeeded. Artifact ID 17038700982, digest sha256:b2e9c15588c40ec9491aec4f203370e7cad6c68668dcd06c60fe584fc3f3de03.
- The run includes five Yahoo adjusted-close series SPY/IWM/RSP/XLI/XLP, common panel 5,021 sessions 2007-01-03 to 2026-12-16. Raw panel SHA 5897ae0ff7aa64bc6df74dcc8df8c7d67a4c1b94c8c1dd2c765b95a2c0b8b63e. Train 2,706 observations 2008-01-02 to 2018-09-28; chronological holdout 1,939 observations 2019-01-02 to 2026-09-18.
- Preregistered feature: equal-weight average of 63-session relative momentum IWM/SPY, RSP/SPY and XLI/XLP. Compared price-only, cross-asset-only, and combined L2 logistic models, fixed features and training-only scaler, for next-20-session >=5% and next-60-session >=8% drawdown labels.
- Full holdout: price-only vs combined AUC 0.6575 vs 0.6715 (20-session) and 0.6204 vs 0.6453 (60-session). Brier 0.13241 vs 0.13201 and 0.14784 vs 0.14718, respectively; both combined Brier scores remain worse than constant-rate reference. Top-decile event rates are lower for combined than price-only: 27.84% vs 28.35% (20-session), 23.20% vs 24.23% (60-session).
- Month-end diagnostic (93 observations, 17 events per label; same daily-fitted models): combined 20-session AUC 0.643 vs price 0.632 and Brier 0.1549 vs 0.1555; 60-session AUC 0.667 vs 0.684 and Brier 0.1498 vs 0.1494. Too small and inconsistent to justify a month-end overlay.
- Subperiods show instability. Combined 60-session AUC improvement is concentrated in 2019-2021 (0.627 vs 0.439) and reverses in 2022-2023 (0.545 vs 0.565) and 2024-2026 (0.670 vs 0.677). 20-session AUC improvements are small across subperiods. A 60-session moving-block bootstrap (1,000 resamples) suggests a positive 20-session AUC difference but uncertain Brier difference; 60-session intervals are very wide. This is exploratory, not independent replication.
- Latest composite at Dec 16 close: IWM/SPY -0.73%; RSP/SPY +7.48%; XLI/XLP -10.15%; composite -1.13%, about 33rd percentile of training distribution. Mixed leadership, not a uniform deterioration.
- Disposition: do not add to Candidates A/B; no portfolio test; close this exact composite as diagnostic challenger and do not tune on the same holdout. Report research/cross_asset/CROSS_ASSET_RISK_APPETITE_SCREEN_RESULTS_2026-12-16.md, commit d3699a38e01e72837284f8fb0047a0247172142a.
- Next research: recover exact historical RF2 variants from prior Dec 3 discussion. RF2 was a recovery-failure concept: after initial 50% re-entry, consider returning to 0% only when SPY short-term recovery trend fails and 50-day breadth deteriorates persistently; one bad day/reading is insufficient. Variants previously discussed: RF2-A short-term recovery trend loss + weakening breadth; RF2-B 20-day trend loss + persistent breadth weakening; RF2-C loss and failure to recover 20-day trend + continued breadth deterioration. No persistence threshold was fixed or adopted. Reconstruct, preregister, and screen only as a separate challenger; preserve frozen A/B and 5 bps per side.
- Current Candidates A/B and all existing rules remain frozen.


## 2026-12-16 — RF2 recovery-failure overlay preregistered; execution pending

- Retrieved prior Dec 3 RF2 discussion. RF2 was a recovery-failure concept, not an adopted strategy. Prior variants: RF2-A short-term recovery trend loss plus weakening breadth; RF2-B 20-day trend loss plus persistent breadth weakening; RF2-C loss and failure to recover the 20-day trend plus continued breadth deterioration. Persistence thresholds had not been fixed.
- Registered a new operational specification, separate from frozen A/B: RF2 can act only while the existing 4% rebound mechanism is in EARLY_ACTIVE (50% SPY plus 50% exact saved allocation). On signal close, restore the exact saved allocation at next XNYS open, preserve existing 1% buffered reversal priority, and require a fresh lower close below the RF2 signal close before rearming. RF2 cannot create entries or change monthly allocations.
- Three fixed variants: RF2-A = SPY below 5-day SMA for 2 consecutive closes AND 50-day breadth down on >=3 of the last 5 sessions; RF2-B = SPY below 20-day SMA AND breadth down on >=3 of last 5; RF2-C = SPY below 20-day SMA for 3 consecutive closes AND breadth down on >=3 of last 5. The 3-of-5 breadth persistence is an explicit preregistered operational definition because the historical discussion left persistence unresolved. No optimization after results.
- Baseline comparisons are A CONTROL and B CONTROL only, retaining current monthly SPY/XLU ratio rules, B QQQ RSI leadership, original 4%/1% mechanism, and 5 bps per traded side. No CNN Fear Assist or DGS10/BIL challenger in this first RF2 screen. Explicit position/share/cash/receivable engine reused.
- To prevent price/breadth snapshot mismatch, workflow downloads the exact price Parquet from the prior explicit-cashflow audit artifact (run 49610733748; price SHA 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba) and verifies the point-in-time membership file SHA bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa before rebuilding 50-day breadth. It fails closed if either hash differs.
- Spec: research/RF2_RECOVERY_FAILURE_SCREEN_SPEC_2026-12-16.md, commit a6e2068e5c813148db46d48ddf88bdba9d87d8b0. Script: research/rf2_recovery_failure_screen.py, latest commit 160926e2c1c5196d7932f47ebdb8aa2b28027ca4. Workflow: .github/workflows/rf2-recovery-failure-screen.yml, commit 9fbb2feac53a1a706c96772d44cf09030ab48abf. Workflow is active; no run/artifact confirmed yet. User must manually dispatch if push does not start it: https://github.com/kschuyler64-web/sp500-data/actions/workflows/rf2-recovery-failure-screen.yml.
- RF2 remains an untested challenger. Do not claim performance, do not change Candidates A/B, and do not promote any RF2 variant without a completed matched-data explicit-cashflow result and event-by-event review.


## 2026-12-16 — Corrected RF2 run completed and reviewed

- Run 49885346558 completed successfully; artifact 17041181629 (6.38 MB), digest sha256:639c06442e008ee0968648591913ac056515dcc6f6905d468120956b888f088b. The earlier apparently successful run 49884652637 is invalid/withdrawn because the state machine did not transition to EARLY_ENTRY_PENDING after the volatility gate passed.
- Corrected run verified 35 early entries in each control, 44–48 in RF2 variants, and 10/14/21 RF2 exits by variant. Existing 1% buffered reversal remained higher priority. RF2 events use the next XNYS open and restore the saved allocation; the event and trade ledgers were spot-checked (e.g. 2007-12-14 signal -> 2007-12-17 open execution). No BIL exposure occurred.
- Baseline A reproduced $923,979.51, 12.0538% CAGR, -17.3169% MaxDD; baseline B $1,064,336.46, 12.8678%, -19.2416%. All RF2 variants reduced ending value/CAGR and Sharpe. A's MaxDD was unchanged for all three. B RF2-A and RF2-C made MaxDD shallower by 2.25/2.58 pp but cost 17.63%/14.29% of ending wealth; B RF2-B reduced MaxDD only 0.14 pp. No variant passes the return/risk trade-off.
- Decision: reject RF2-A/B/C as tested; no threshold tuning on same sample, no promotion, no changes to A/B. Full report path: research/RF2_RECOVERY_FAILURE_RESULTS_2026-12-16.md.

## 2026-12-16 — Gemini correction-condition hypotheses added to research queue

- New candidate families: (1) breadth divergence, (2) RSI/MACD momentum divergence, (3) defensive-sector relative strength, (4) repeated short/medium moving-average failures plus volume, (5) bullish sentiment/low cash positioning, (6) persistently low VIX, (7) margin debt/leverage, (8) valuation stretch, (9) real-yield/financial-conditions tightening, (10) credit-spread widening, (11) yield-curve inversion/rapid steepening, (12) LEI deterioration and earnings revisions.
- Treat the phrase “almost always precede” as unverified. Test lead time, false positives, conditional event rates, incremental predictive value over price-only and frozen A/B, and actual portfolio outcomes. Separate slow-moving vulnerability features from short-horizon trigger features.
- Do not rerun previously rejected definitions: NFCI/NFCI Credit early-entry gates; BAA10Y and VIX/VIX3M bundles; NERI/earnings-revision arm; cross-asset risk-appetite composite; RF2-A/B/C. User has closed NERI and RF2 variants in their tested form.


## 2026-12-16 — continuation: cross-asset screen inspected; downside-volume screen staged

- Inspected completed cross-asset risk-appetite workflow run 49871347098 and downloaded artifact 17034930522 (ZIP SHA-256 30f3daf637184cc83fc2760e1db9a1522ae0d91f7b0f7dc9d81eb4c2aecb1f03). Combined model improved full daily AUC modestly but not top-decile capture; month-end 60-session diagnostic and later subperiod reversed. Disposition: not promoted. Full report: research/CROSS_ASSET_RISK_APPETITE_SCREEN_RESULTS_2026-12-16.md.
- Important continuity correction: CPATAX point-in-time profit-growth screen was already completed on 2026-12-15 and rejected. Do not restart it based on the Philadelphia Fed dataset discovery; see research/earnings/CPATAX_ALFRED_POINT_IN_TIME_INCREMENTAL_SCREEN_RESULTS_2026-12-15.md.
- Registered next distinct predictive screen: SPY downside-volume distribution days (<= -0.20% close return and higher raw volume than prior session; 20-/63-session counts and 20-session volume share). Script/spec/workflow committed. No Actions run was returned for the app-authored workflow commit, so this is staged but NOT EXECUTED. Wait for a manual workflow dispatch or an Actions run, then inspect actual output artifact before making claims.
- Candidate A and Candidate B remain frozen. No new allocation rule is adopted. Preserve 5 bps per traded side for any later portfolio test.


## 2026-12-16 — Downside-volume workflow execution repair

- The first downside-volume workflow run (49892089319) failed before Python analysis: the downloaded public release Parquet did not match the pinned SHA-256. No research output was generated.
- Diagnosis: the new workflow's configured checksum differed from the verified checksum used by the successful RF2 workflow for the audited historical panel. This is likely a checksum transcription error; the downloaded release file was not accepted as a research input. Integrity validation worked as intended; do not bypass it.
- Repaired workflow to reuse the verified prices.parquet from the successful Dec. 15 A/B audit artifact (run 49610733748; artifact client-ready-ab-bil-explicit-cashflow-v1-49610733748), using the same SHA-256 verification already used by the successful RF2 workflow.
- Workflow repair commit: 48c99abb4775cef6b5c898926726dbf6d6be0eea. Data workaround register updated in commit 0c8f223f0c9832edd071de306eb17f4aeb1f438b.
- The GitHub API file update did not auto-trigger Actions. The repaired workflow requires a manual workflow_dispatch. Until it runs successfully and outputs are inspected, the downside-volume test remains pending and has no performance result.
- Frozen Leading Candidate A/B unchanged; no new signal promoted.


## 2026-12-16 — Downside-volume screen completed and closed

- User confirmed the manual launch was completed. Successful run 49907738026; artifact `spy-downside-volume-distribution-screen-49907738026`; artifact SHA-256 `6be6f160b23d56e541b57dce44d60c05f85d7e7a4b46a117baffa7d1639c89a9`.
- Source was the exact audited A/B price panel reused from run 49610733748 and verified at SHA-256 `13a423db743ec878d99a7babddee7dab3267ad151bfb83b836822fe12eee81ba`. Workflow checksum and analysis steps succeeded.
- Results report: `research/SPY_DOWNSIDE_VOLUME_DISTRIBUTION_SCREEN_RESULTS_2026-12-16.md` (commit 11fd93580bb5222cf6025c3972dda3cbb02540e0).
- Disposition: NOT PROMOTED. PRICE_PLUS_VOLUME underperformed PRICE_ONLY on Brier and AUC for both targets over the full 2019-2026 holdout; subperiod stability was poor and month-end results did not rescue the combined model. VOLUME_ONLY showed a stronger top-decile concentration for the 8%/60-session event, but lower AUC than PRICE_ONLY and no incremental benefit to the baseline.
- Close this exact definition. Do not run a portfolio overlay or change Candidate A/B. A genuinely different hypothesis would require constituent-level volume/breadth rather than SPY ETF volume.
- A second successful workflow run 49907571485 also exists for the repaired workflow; latest inspected artifact 49907738026 is the reference run/report.


## 2026-12-16 — Yield-curve inversion/re-steepening screen registered

- Duplicate check completed: existing DGS10 tests measure 13-week change in the 10-year yield and defensive IEF-to-BIL substitution; BAA10Y tests corporate credit stress. Neither tests Treasury curve slope/inversion. The new hypothesis is distinct.
- Registered primary 10Y-3M spread (DGS10-DGS3MO) and confirmatory 10Y-2Y spread (DGS10-DGS2). Fixed features: current level, 20-/63-observation change, current inversion, any inversion during prior 126 observations, and positive 20-observation steepening after a recent inversion.
- Same price-only features and drawdown targets as prior predictive screens; chronological train through 2018-09-28, holdout from 2019-01-02, L2 logistic C=1, fixed top-decile alert budget, month-end and subperiod diagnostics. No threshold sweeps.
- FRED DGS10/DGS3MO/DGS2 are current-history downloads, not full PIT vintage panels. Conservative availability is the second XNYS session strictly after observation date, matching the previous BAA10Y FRED/H.15 after-close convention. Treasury's underlying daily curve inputs are around 3:30 p.m. ET, but this screen intentionally avoids same-day-close assumptions.
- Script: research/treasury_yield_curve_incremental_screen.py. Spec: research/TREASURY_YIELD_CURVE_SCREEN_SPEC_2026-12-16.md. Workflow: .github/workflows/treasury-yield-curve-screen.yml.
- First workflow run 49908508599 failed before analysis because the price checksum pin had a one-character transcription error. Script month-end selection was corrected in commit 4aa4fea37c7960cadd501e7d8d15069645e94597, but run 49908529491 also failed at the same checksum gate, so neither run produced analysis results. The correct audited price SHA is 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba. Workflow checksum corrected in commit 441a41dfcf341f94c9981f5cdfe2edec07970c9c. GitHub API commit did not dispatch a new run; manual dispatch is required. No yield-curve metrics exist yet.
- Frozen Candidates A/B unchanged; no signal promoted.


## 2026-12-16 — Yield-curve screen execution repair

- The corrected-checksum run 49908818745 passed the audited price-panel integrity check and downloaded all three FRED inputs (DGS10 16,223 non-null observations; DGS3MO 11,321; DGS2 12,631; each through 2026-12-15), but the Python screen stopped before calculations due to an unmatched closing brace in the run-manifest dictionary (IndentationError at line 230). No metrics were produced.
- Fixed the manifest dictionary in script commit cda0b14ed3887b84492edc41e94eff2237239394. Current workflow run 49909156807 is in progress; price-panel verification passed and the FRED download/validation step is running. Inspect the final job and artifact before claiming results.
- Prior checksum issue: the curve workflow initially had one character wrong in the pinned audited price SHA; correct SHA is 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba. Corrected in workflow commit 441a41dfcf341f94c9981f5cdfe2edec07970c9c.
- No yield-curve results exist yet. Candidate A/B remain frozen.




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

## 2026-12-29 — Event-centered money-flow screen for Settled Candidates A/B

- Created research/money_flow_event_study/ and workflow .github/workflows/settled-ab-event-centered-money-flow.yml; the extraction and matched-control workflow completed successfully (run 52566553181; artifact 18163189685).
- Canonicalized 132 unique signals: 36 early-entry triggers, 27 reversals, 21 monthly defensive transitions, 22 monthly risk-on transitions, 9 monthly overrides, 9 QQQ leadership entries, and 8 QQQ leadership exits. Common A/B SPY events counted once; Candidate B QQQ events retained separately.
- Extracted D-20 through D-1 trajectories and D-20/D-10/D-5/D-3/D-1/D snapshots using OHLCV and point-in-time membership. Daily panel covers 8,072 dates from 1990-01-02 through 2026-12-28; SPY history begins 1995-01-03. Median represented constituent count is 479, with no imputation.
- Matched 5 non-event controls per event (660 control observations), excluding ±20 sessions around all signal dates; matching uses five-year block and SPY 200-day trend regime where possible, then nearest 20-session realized volatility and return.
- Preliminary isolated screens: early-entry events show strongest separation in 5-session change of constituent 10-day net-volume share (AUC 0.890), SPY MFI(14) change (0.829), CMF(20) change (0.817), and OBV slope change (0.804). Reversal exits have weak separation overall (best constituent up/down-volume ratio change AUC 0.698); monthly defensive events are near chance (best 0.546), monthly risk-on modest (best 0.620). QQQ leadership switches show promising relative QQQ/SPY CMF/MFI separation (AUC ~0.84), but only 8–9 events and potential overlap with Candidate B's existing RSI leadership rule.
- Fixed-threshold pair screen: constituent net-volume share + SPY MFI confirms 55.6% of early-entry events versus 32.2% matched controls; net-volume + CMF confirms 55.6% versus 33.9%. No pair improves reversal-exit or monthly-defensive confirmation rates. QQQ-relative CMF + MFI confirms 88.9%/87.5% of QQQ leadership entries/exits versus 37.8%/35.0% controls, still exploratory and not yet shown incremental to RSI.
- Implementation correction: normalized 20-session A/D-line slope equals CMF(20) under the current formula and is not an independent feature. Next pass will test genuine A/D divergence instead.
- Preliminary results are in research/money_flow_event_study/PRELIMINARY_EVENT_CENTERED_MONEY_FLOW_SCREEN_2026-12-29.md. No portfolio-level benefit has been demonstrated; no candidate rule or allocation changed.
- Next: expand breadth to all advancing/declining volume and count variants; test genuine OBV/A-D divergence; improve event-state matching to isolate incremental value beyond Candidate A's rebound/volatility and reversal conditions; condition QQQ flow tests on Candidate B's existing monthly RSI spread; then decide whether a narrow portfolio challenger is warranted.

## 2026-12-29 — Corrected D-1 money-flow screen and persistence study

- **Timing audit correction:** the first matched-control/AUC/pair script selected D rather than D-1. Those first metrics were invalidated and the preliminary file now points to the corrected report. Event trajectory extraction D-20..D-1 was correctly anchored.
- Corrected workflow completed successfully: run 52569809873; artifact 18165282040. All event predictors now use strictly prior session D-1.
- Corrected canonical event set: 132 event-type observations across 121 distinct signal dates; 36 early-entry triggers, 27 reversals, 21 monthly defensive, 22 monthly risk-on, 9 monthly overrides (coincident with 9 monthly risk-on dates), 9 QQQ leadership entries, 8 QQQ leadership exits.
- State-matched controls: early entry 36/180, reversal 27/135, monthly defensive 21/81, monthly risk-on 20/84 (2 events lacked enough eligible controls), QQQ entry 9/35, QQQ exit 8/34. Entry controls are same defensive/armed state and same volatility-gate status, matched by rebound/volatility/return. Exit controls are active early-entry days matched by drawdown from actual fill, entry age, volatility, and return. Monthly controls match prior regime and ratio momentum; QQQ controls additionally match prior RSI leadership state and RSI spread.
- Corrected isolated AUC screen: early-entry top breadth features are 5-day up-volume share (0.832), net-advancer share (0.826), up/down-volume ratio (0.819), and net-volume share (0.819). Reversal exits remain weak (best SPY CMF 0.682). Monthly defensive remains weak (best 0.608); monthly risk-on has moderate relative-flow signals (QQQ-minus-SPY MFI 5-day change 0.722). QQQ leadership entries/exits show strong relative-flow separation (CMF/MFI AUCs about 0.86–0.97), but only 8–9 events.
- Fixed D-1 pair screen: early-entry net-volume share + SPY CMF confirmed 52.8% of events vs 21.7% controls; net-volume + MFI 41.7% vs 16.1%. Reversal and monthly-defensive pairs were less common than controls. QQQ-relative CMF + MFI confirmed 88.9%/87.5% of QQQ entries/exits vs 30.6%/16.7% controls.
- Refined three-session persistence, active at D-1: early-entry up/down-volume 5-day percentile 72.2% vs 22.2% controls; up-volume share 63.9% vs 16.7%; net-volume share 63.9% vs 22.2%. QQQ leadership entry QQQ-relative CMF 100% vs 35%; QQQ leadership exit QQQ-relative MFI 100% vs 26.7%, CMF 87.5% vs 30.8%. Early-entry net-volume+MFI and net-volume+CMF pairs remain active at D-1 in 22.2% of events vs 10.0%/10.6% controls. Reversal and monthly-defensive pair persistence does not improve.
- Genuine 20/60-day OBV/A-D and constituent cumulative-flow divergences were tested; rare and not robust. A/D slope duplicate of CMF was excluded. TRIN historical series was not present in the repository and was not allowed to delay this study.
- Corrected full results are in research/money_flow_event_study/CORRECTED_EVENT_CENTERED_MONEY_FLOW_RESULTS_2026-12-29.md. No portfolio-level CAGR/Sharpe/drawdown benefit has been established; no Settled Candidate A/B rule or allocation changed.
- Next: run narrow portfolio challengers only for (a) constituent breadth + SPY CMF/MFI around Candidate A early entries, and (b) QQQ-relative CMF/MFI timing around Candidate B RSI leadership switches. Do not add money-flow exit vetoes or monthly defensive overlays without new evidence. Use frozen next-session execution and 5 bps per traded side; retain holdout/chronological validation.

## 2026-12-29 — S&P 500 constituent TRIN proxy and 60-session sensitivity

- Added an S&P 500 constituent TRIN proxy, calculated as (advancers / decliners) divided by (advancing volume / declining volume), with 5/10-session smoothing, changes, and trailing ranks. This is not NYSE-wide TRIN; it is derived from the existing point-in-time S&P 500 member OHLCV dataset.
- Corrected state-matched isolated results for TRIN: early-entry TRIN(10) AUC 0.718; reversal-exit TRIN(5-day change over 5 sessions) AUC 0.676 (56% event threshold hits vs 7% controls); monthly risk-on TRIN(5) AUC 0.688; QQQ leadership exit TRIN(5) AUC 0.906 and TRIN(5) 5-session change AUC 0.875 (n=8).
- Three-session persistence active at D-1: reversal TRIN(5) change5 40.7% of exits vs 11.1% controls, median latest-run lead five sessions. QQQ leadership exit TRIN(5) change5 87.5% vs 14.2% controls (n=8). Monthly defensive TRIN did not distinguish events from controls.
- TRIN level + SPY CMF pairs: early entry 30.6% vs 10.0%; monthly risk-on 40.0% vs 19.0%; reversal exit 18.5% vs 29.6% (no improvement). TRIN is a breadth composite of already-tested components, so treat it as a compact composite, not an independent data source.
- 60-session strict-control sensitivity retained 29/36 early entries (102 controls), 12/27 reversals (17 controls), and 7/8 QQQ exits (16 controls). First persistent conditions often began 45–60 sessions before the event, suggesting persistent backdrop rather than precise fresh trigger; use 20-session state-matched D-1 tests as primary.
- The latest rerun adds TRIN-change5 confirmation pairs with SPY CMF/MFI and QQQ-relative CMF/MFI, and extends TRIN-change lead-time analysis to 60 sessions. Await that run before finalizing these combinations.
- Corrected report updated at research/money_flow_event_study/CORRECTED_EVENT_CENTERED_MONEY_FLOW_RESULTS_2026-12-29.md. No Settled Candidate A/B rule or live allocation changed.


## 2026-12-29 — Event-centered money-flow testing and portfolio challengers completed

Completed the event-centered money-flow investigation requested for Settled Candidates A and B. No settled rules or allocations were changed.

- Final event ledger: 338 model-labelled rows, 121 distinct signal dates. Includes 36 shared early-entry executions, 27 reversals, 21 monthly defensive transitions, 22 monthly risk-on transitions, 10 Candidate B direct QQQ entries at monthly risk-on, 8 QQQ leadership entries and 7 QQQ leadership exits. Nine monthly override diagnostic records are retained.
- Final data snapshot: 6,190,187 OHLCV rows, 1,050 tickers, 1,806 point-in-time membership intervals, 8,072 constituent-breadth dates, median 479 constituent rows/date, 100% valid-return coverage among observed member rows.
- Tested 148 isolated feature variants, 78 state-matched confirmation-pair comparisons, 57 persistence/lead-time pair tests and 57 60-session pair tests. Features covered constituent volume breadth and cumulative net-volume flow, SPY CMF/MFI/OBV/A-D, QQQ-relative flow, 20/60-session divergences, ranks/changes, and the constituent-based TRIN proxy.
- Event-forward diagnostics found positive conditional spreads for some signals, notably A early-entry up/down volume, A reversal TRIN change, A monthly risk-on TRIN10/up-down+OBV, and B direct QQQ-entry TRIN/net-volume/relative-flow signals. These are event-study findings, not portfolio improvements.
- Full-period portfolio challengers were run from 2007-01-03 through 2026-12-28 (5,028 sessions), using adjusted open/close prices and 5 bps per traded side. Tested early-entry flow delay, TRIN early exit with and without TRIN re-entry, early monthly SPY/QQQ entries using TRIN, net-volume, OBV, and QQQ-relative CMF/MFI, plus limited combinations.
- No overlay delivered robust improvement in CAGR, Sharpe and drawdown together. Small CAGR gains came with lower Sharpe, worse drawdown or materially higher turnover; most challengers reduced CAGR. The TRIN early-exit and re-entry variants were particularly poor at portfolio level.
- Stop condition met: do not continue searching thresholds or combinations within this same money-flow indicator family. Reopen only for a genuinely new independent indicator/data source or materially different hypothesis.

Final report: research/money_flow_event_study/MONEY_FLOW_PORTFOLIO_CHALLENGER_RESULTS_2026-12-29.md  
Portfolio challenger script: research/money_flow_event_study/run_portfolio_challengers.py  
Final successful workflow: https://github.com/kschuyler64-web/sp500-data/actions/runs/52577815202  
Artifact ID: 18169277808 (full event data, feature panels, test outputs and daily challenger allocations; retained by GitHub for 90 days).

Baseline challenger-engine results are close to, but do not replace, the December 10 reported settled-candidate figures. The control register remains authoritative. All portfolio comparisons above are within the same recovered data/state engine.


Permanent result tables added:
- research/money_flow_event_study/MONEY_FLOW_PORTFOLIO_CHALLENGER_METRICS_2026-12-29.csv
- research/money_flow_event_study/MONEY_FLOW_FORWARD_RETURN_SUMMARY_20D_2026-12-29.csv
