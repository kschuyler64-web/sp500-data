# Complete Project Handoff — Frozen Leading Candidate A

**As of:** December 7, 2026  
**Project:** S&P 500 investment research / Leading Candidate A  
**Purpose:** A new ChatGPT conversation must be able to continue without relying on prior chat history.

## FIRST: follow this handoff exactly

You are continuing an established project. Do not restart discovery, reopen model selection, or generate a broad collection of new tests. Read `PROJECT_SOURCE_OF_TRUTH.md`, `DATA_WORKAROUND_REGISTER.md`, and `CONTINUITY_LOG.md` in the GitHub fork and the matching Library copies before any work. Search Library and GitHub before asking the user for files or repeating data retrieval.

The user has explicitly instructed that the GDELT/ChatGPT Sentiment Indicator research arm be disregarded because it is lagging rather than leading. Archive it; do not continue it, poll its workflows, or integrate its data. The user's objective is to continue research by applying user-requested hypotheses to the already settled Leading Candidate A.

## 1. Original goal

Build a model that intelligently reduces investment risks in a measured and reasonable way, restores investment risk when warranted, considers trading costs, and potentially beats buy-and-hold. Risk reduction alone is not sufficient if it sacrifices too much long-term compounding. The settled Leading Candidate A is the control for all future research.

## 2. Frozen Leading Candidate A

- Signal: completed month-end SPY adjusted close / XLU adjusted close ratio.
- Compare current ratio with the ratio 10 completed months earlier.
- If current ratio is higher: 100% SPY.
- If current ratio is equal or lower: 75% IEF / 25% XLP.
- Execute at next common trading-session open.
- Standard cost convention: 5 bps per traded side.
- Standard initial capital: $100,000.

Do not alter signal, lookback, monthly frequency, asset weights, or execution. Do not add CNN, GDELT, breadth, VIX, rates, regime labels, or other indicators. A new idea must be an isolated challenger, not a baseline edit. Compare to unchanged A and label it exploratory until the user approves a change.

## 3. Model-name conflict

Several historical systems were also called Candidate A. The active Leading Candidate A is only the SPY/XLU 10-month relative-ratio momentum model with 75% IEF / 25% XLP in the non-positive state. Older SPY/BIL, SPY/IEF, SPY 10-month SMA, staged weekly exit/reentry, SPY/XLU/BIL A-E, and CNN variants are historical experiments, not the active baseline.

## 4. Current state and historical findings

The original fixed-defensive-asset artifact has been inspected directly: `xlu-ratio-momentum-results_2026-12-06.zip`, SHA-256 `c17ba0ba537facd9bd73d2e6c98dd9fddaf7ffa2669252b10df1ee1e270eba37`, run `47709090615`, artifact `16012188418`. Its `ief_xlp_output/summary.csv` reports the active 75% IEF / 25% XLP row over 5,012 observations from 2007-01-03 through 2026-12-03: at 5 bps, $886,913.76 ending value, 11.5825% CAGR, -17.3093% max drawdown; at 10 bps, $860,662.70 ending, 11.4143% CAGR, -17.3093% max drawdown. The SPY buy-and-hold row is 0-bps: $749,938.50, 10.6465% CAGR, -55.2014% max drawdown, so disclose the benchmark cost mismatch. This is a **reported exploratory** result using adjusted-close ratio signals and adjusted-open approximation, not a fully reconciled explicit-cashflow backtest. The package methodology says it reconstructs the hypothesis rather than authenticating a prior 17.3% claim. Do not overstate it or treat it as a fully validated current result. The settled comparable-test convention is 5 bps per traded side.

CNN diagnostic (Feb 1, 2021–Dec 3, 2026; 1,468 sessions; 5 bps): baseline ending $187,894.42, CAGR 11.4162%, max DD -15.3812%; CNN A identical; CNN B ending $182,344.53, CAGR 10.8451%; CNN C ending $181,720.98, CAGR 10.7801%. B/C delayed reentry without improving max drawdown. No CNN rule adopted. The separate buy-and-hold benchmark had a compounding bug and was withdrawn; correct formula is `(1 + overnight_return) * (1 + intraday_return) - 1`. A corrected benchmark artifact was not confirmed. This test is archived, not an active research branch.

The separate GDELT sentiment arm is rejected/archived. It was news/media sentiment, not a validated leading investor sentiment indicator. Its archive format bug and corrected GDELT 2.1 path are preserved in the data register only.

## 5. Data sources and workarounds

The upstream data repository is `Johnbrick123/sp500-data`; the user's fork is `kschuyler64-web/sp500-data`. The canonical Parquet release is public and is queried from GitHub Actions. Local Parquet-reader installation failed due to DNS; GitHub Actions hosted runner is the proven workaround. Use it instead of repeating local installs or asking the user to install Python.

Leading model asset inputs:
- SPY and XLU: canonical Parquet/Yahoo-source OHLC; source and split basis were audited in the Dec 7 input artifact.
- IEF: canonical Parquet prices plus official iShares/BlackRock distribution records. Yahoo omitted the 2026-12-01 $0.305785 distribution.
- XLP: canonical Parquet prices plus State Street API/workbook. Issuer API and workbook matched all 111 dates; Yahoo dates matched. One amount conflict: 2009-12-18 issuer $0.171410 versus Yahoo $0.249; official issuer amount used and anomaly retained.
- Marilux SPY/XLU/BIL pages are known cross-check sources, not automatic primary cashflow sources.
- Official State Street workbook/API and BlackRock/iShares records are preferred for distributions.

Use `DATA_WORKAROUND_REGISTER.md` for all known source details, hashes, exceptions, engine defects, and artifact IDs. Do not repeat data discoveries already recorded.

## 6. Data / engine caveats to preserve

- Yahoo Close can already be split-adjusted; never apply splits twice.
- Yahoo Adj Close can be restated after dividends; preserve immutable raw input snapshots and hashes.
- Upstream Parquet has source-dependent close basis; use `source` metadata and explicit corporate-action logic.
- Point-in-time membership has documented era-specific caveats; do not treat 2019+ membership reconstruction as equally verified with earlier years.
- Do not use same-day close to size a trade executed at that day's open.
- Align strategy and benchmark entry/valuation dates.
- Adjusted-open scaling is approximate and differs on ex-dividend dates because existing holders own receivables.
- Use explicit issuer distribution ledgers where possible; preserve known BIL, IEF, and XLP exceptions.
- Do not confuse a price-only signal with dividend-adjusted total-return momentum.
- The explicit-cashflow engine developed for the separate SPY/XLU/BIL A/E study is not automatically the validated engine for active Leading Candidate A's IEF/XLP defensive allocation. Do not claim it is.

## 7. GitHub repository / branches

User fork: https://github.com/kschuyler64-web/sp500-data  
Upstream parent: https://github.com/Johnbrick123/sp500-data

Branches observed on Dec 7, 2026:
- `main` — `08ed0384e660346533bc0ac456fb75730f3d4251` (current continuity-record commit at final verification)
- `cnn-leading-candidate-one` — `9bc67446815430e494a352f0688f8f5a46e619f8` (**ARCHIVED; CNN diagnostic completed, no rule adopted**)
- `research/frozen-ae-input-validation` — `0d5419837b90d5885a44622db86b2feee9e89392` (**ARCHIVED; retain source-audit evidence**)
- `research/isolated-breadth-v21` — `ea378447455e28725ddd01d9e9b831dec245713d` (**ARCHIVED; breadth research not in current scope**)
- `research/public-sentiment-prototype` — `2f8059701e9fdc317cf91b274375695a9b3beff9` (**ARCHIVED; GDELT/CSI rejected, do not continue**)
- `xlu-research-test` — `983bde716fe9fd858c380119dc8b7c70f36cf23d` (**ARCHIVED historical code for prior SPY/XLU tests; preserve**)

The account's connected repository inventory showed one user-owned fork, `kschuyler64-web/sp500-data`, forked from `Johnbrick123/sp500-data`. These are branches within that fork, not separate forks. Preserve all branches and commit history; do not force-push/delete or merge unrelated experiments into main without need.

Important workflow history:
- Canonical SPY/XLU input audit: run `47834218285`, artifact `16064529445`.
- IEF input audit: run `47865237543`, artifact `16079068690`.
- XLP input retrieval: run `47878229880`, artifact `16084574572`.
- Main SPY/XLU ratio momentum run: `47709090615`, artifact `16012188418`.
- CNN diagnostic: run `47899479198`, artifact `16096117064`.
- GDELT historical/current runs: `47919700656`, `47920137502`, `47920813521`, `47920955770` — archived; no more work.

## 8. Files already downloaded/shared — search before requesting

Library has project documents, raw inputs, scripts, and outputs including:
- Core docs: `RESEARCH_DEPOSITORY.md`, `CONTINUITY_LOG.md`, `BACKTEST_PROTOCOL.md`, `MODEL_REGISTRY_AND_PRESERVATION_RULE.md`, Dec 6/7 addenda, Dec 6/7 handoffs.
- Leading model / related: `xlu-ratio-momentum-results.zip`, `xlu-ratio-momentum-results_2026-12-06.zip`, `sentiment.xls` (archive only), CNN-related images and run artifacts.
- BIL/IEF/XLP/three-asset inputs: `BIL_day_adj_2007-05-30_2026-12-04.csv`, official and reconciled BIL ledgers, SPY/XLU/BIL explicit-cashflow input CSV and manifest, IEF-vs-BIL package/report/manifest, Side Test B XLP package/report, regime-change-only package/report.
- Historical tests: `SPY_BIL_backtest_run8_results.zip`, breadth research run2/run8 ZIPs, `sp500_breadth_v21.csv`, breadth jump audits, asymmetric event/quintile/turning-point CSVs, `three_asset_xlu_engine.zip`, `sp500_backtest_stage_v22.zip`, `FLAWED_PROTOCOL_*` files.
- Scripts: `prepare_spy_bil_data*.py`, `spy_bil_backtest_harness*.py`, `generate_provisional_signals*.py`, `run_benchmark_controls*.py`, `build_sp500_breadth*.py`, `inspect_uploaded_parquet.py`, `three_asset_monthly_explicit.py`, tests, manifests, audit scripts.
- Point-in-time membership files were previously named `membership_intervals.parquet` and `membership_intervals(1).parquet`; verify Library presence before using.

The Library inventory is not necessarily exhaustive. Search by topic and exact filenames. Preserve duplicate names if they are distinct snapshots; record exact file IDs, versions, hashes, and canonical path.

## 9. Permanent repository and session update rule

Use a two-part permanent system:
1. GitHub fork is the version-controlled project source for model spec, data dictionary, workaround register, code, manifests, workflow definitions, run IDs, and artifact hashes.
2. ChatGPT Library stores the same canonical handoff/register/log plus original user-shared files and output ZIPs/CSVs.

At each working session:
- Start by reading the project source of truth, handoff, and workaround register.
- Inspect current GitHub branch heads and artifacts; inspect Library files.
- Work only on the user-requested question.
- Save inputs and outputs with immutable run IDs and SHA-256 hashes.
- Append a dated continuity entry and update the repository docs and Library copies.
- Preserve old evidence; mark abandoned work ARCHIVED instead of deleting it.

## 10. Immediate instruction

Do not start a new test until the user supplies the next specific query. Do not resume GDELT. Do not reopen broad market timing or add indicators. Keep all future analysis anchored to frozen Leading Candidate A. Be direct, careful, and candid about mistakes and unresolved issues. Never claim that files, tests, or repository commits exist unless actually verified.

## 11. Latest completed user-requested challenger — QQQ RSI Restore Point

User-authorized hypothesis: when the frozen Leading Candidate A is risk-on, hold QQQ while QQQ's 14-month monthly Wilder RSI is greater than SPY's; at month-end when QQQ no longer leads, revert to SPY. This is a risk-on instrument Restore Point, not a defensive exit. The original Candidate A SPY/XLU signal and 75% IEF / 25% XLP defensive state remain unchanged.

Corrected run details: workflow 47927686642, artifact 16108861549, SHA-256 74f8b4149e0fd8d219b4404f19042b481cf94e478f82268aa492e81633844ee5. It uses 5,012 identical sessions (2007-01-03–2026-12-03), $100,000, and 5 bps per traded side. The paired Candidate A baseline reproduces $886,913.76 ending value, 11.5825% CAGR, and -17.3093% max drawdown. The QQQ overlay ends at $1,024,723.30, 12.3947% CAGR, -19.0680% max drawdown, 14.1864% volatility, and 0.8960 Sharpe versus A's 0.9552. Thus QQQ adds $137,809.54 (+15.54%) ending wealth and 0.8122 pp CAGR, but worsens max drawdown by 1.7587 pp and lowers Sharpe. It is a growth-enhancing but higher-risk challenger, not an established risk-adjusted improvement.

Important correction: an initial run was discarded because it incorrectly used pre-start ratio history to initialize Candidate A's 10-month signal. The corrected run uses pre-start data only for RSI warm-up and preserves Candidate A's original in-sample signal warm-up; first valid base signal is 2007-11-30, executed 2007-12-03. The corrected baseline exactly matches the prior Candidate A 5-bps result. Do not quote the discarded first run.

See research/QQQ_RSI_RESTORE_POINT_REPORT_2026-12-07.md for the ten correction episodes and Great Recession breakdown, Restore Point execution dates, and caveats. Keep the active model frozen.

## 9. Latest continuation — CNN overlay historical extension (2026-12-08)


- User directed that the oldest available historical Fear & Greed dataset be selected and used, accepting that the older gauge readings are sufficiently useful for this broad threshold-based overlay. Selected the combined `whit3rabbit/fear-greed-data/fear-greed.csv`, earliest observation 2011-01-03. Its README states that 2011-01-03–2021-01-29 is a frozen archive derived from HackingtheMarkets and OpenStockAlert, while 2021-02-01 onward comes from the direct CNN endpoint. Pre-2021 values are therefore archived/reconstructed readings, not direct CNN endpoint records.
- Extended the same four-candidate 10% BIL overlay diagnostic to 2011-01-03–2026-12-03: 4,004 XNYS valuation sessions / 4,003 return observations; $100,000 initial capital; 5 bps per traded side.
- Used the same thresholds: Extreme Greed >=75 exits; Neutral 45–55 inclusive re-enters. The archived implementation funds a 10%-of-NAV BIL sleeve pro-rata across the current candidate allocation. This is not yet a literal 10% trim of one selected leading holding; preserve this distinction and clarify before any such corrected rerun.
- BIL full-history data path: Yahoo Finance daily OHLC with `auto_adjust=False` (split-adjusted, dividend-excluded OHLC) plus the user's reconciled SSGA distribution ledger `data/research_inputs/BIL_distribution_ledger_reconciled_2007-2026.csv`, which includes share-basis conversion and the 2022-03-01 override. The ledger was committed at `db3bad30a5e58cea868745ade096f1bd68f08da3`.
- Results: Candidate A base $586,742.30 / 11.7594% CAGR / -17.3093% max DD; overlay $568,172.34 / 11.5338% / same max DD. Challenger 1 base $652,724.56 / 12.5103% / -19.0680%; overlay $630,312.63 / 12.2636% / same DD. Challenger 2 base $622,758.03 / 12.1785% / -17.1934%; overlay $602,071.48 / 11.9407% / same DD. Challenger 3 base $605,431.97 / 11.9798% / -16.5447%; overlay $585,761.66 / 11.7477% / same DD.
- The overlay reduced ending wealth by 3.16%–3.43%, reduced CAGR by 0.226–0.247 pp, did not improve max drawdown, modestly reduced volatility, and slightly reduced Sharpe for all four candidates. Thirty exits and thirty re-entries per candidate; BIL sleeve active for 876 sessions (21.88%). Decision: exclude this pro-rata overlay in tested form; no threshold optimization or persistence additions.
- The full-history run's 2021-02 onward matched-base results reproduce the earlier base candidate results. Overlay values differ from the old 2021-only artifact because the BIL price source/accounting was upgraded to split-adjusted Yahoo OHLC plus reconciled SSGA distributions; do not treat the old and new overlay wealth values as identical-input comparisons.
- Report: `research/CNN_EXTREME_GREED_10PCT_BIL_OVERLAY_FOUR_CANDIDATES_2011_FORWARD_REPORT_2026-12-08.md`. Workflow run 48123863215; artifact 16197021982; artifact ZIP SHA-256 `c9014d0e7fdced41f824bb8d51c80791d39f8bb0a1c5bd3c11882339c4de6af3`; expires 2027-03-08. Workflow commit `43c81298edc2a64db58f9c1e66cd1e117ee2420a`; script calculation commit `51e0f4c96701594812446c91ab7caa9c0cd5fba6`; methodology caveat clarification commit `a1aeb8978cae2a8b0f97447a05a82c0446a60393`.
- Input SHA-256s: combined Fear & Greed `ec603e64311dfd57bfc1e9bbe52caa146cd61d7fdeadb59b37ecdf01c3d8e76e`; canonical Parquet `2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`; BIL Yahoo OHLC `1f1103f8ee5ce913cc63ab502a72d434d033eb0c10787ce3983155ac28400746`; reconciled BIL distributions `a630442ac2452eed9a822298f4926b2487d89752714d8a77e7d353109c420d6a`.


## 2026-12-08 — Latest benchmark correction before any further theory work

The previously zero-cost SPY buy-and-hold benchmark has now been corrected to include one 5-bps initial buy-side cost. The zero-cost value of $749,938.50 was reproduced from the saved SPY OHLC plus Yahoo dividend-action input; after the $50 initial fee, ending wealth is **$749,563.53**, CAGR **10.6437%**, and maximum drawdown remains **-55.2014%**. No terminal sale fee is applied because all portfolios are marked to market on 2026-12-03.

The four candidate paths were not changed or rerun. Their established results remain:
 
- Initial-entry caveat: the four-candidate engine starts with 100% SPY already held and does not charge a separate setup purchase at the first valuation; this correction applies a 5-bps initial buy fee to SPY buy-and-hold only. For strict initial-entry symmetry, multiply candidate curves by 0.9995 as well (terminal wealth reductions: $443.46 for A, $512.36 for 100% QQQ, $480.19 for 50% QQQ, and $462.31 for 25% QQQ). This scaling leaves percentage drawdowns, event returns, recovery dates, and relative wealth ratios unchanged.
- Candidate A: $886,913.76 / 11.5825% CAGR / -17.3093% max DD.
- 100% QQQ: $1,024,723.30 / 12.3947% / -19.0680%.
- 50% QQQ / 50% SPY: $960,378.61 / 12.0293% / -17.1934%.
- 25% QQQ / 75% SPY: $924,614.77 / 11.8160% / -16.5447%.

The same 11 frozen market-event windows were compared. The Great Recession remains SPY -55.20% versus -4.31% for all four candidates. Candidate A's own full-sample maximum drawdown was in 2011; the 100% and 50% QQQ variants' max drawdowns were in 2022. See `research/SPY_5BPS_COST_CORRECTION_AND_DRAWDOWN_REVIEW_2026-12-08.md` for the complete event table, own-peak/trough/recovery dates, methodology, and output hashes.

Reproducibility: `research/spy_5bps_cost_correction.py`. Library copy: `/Investment_Research/SPY_5BPS_BENCHMARK_CORRECTION_2026-12-08/`. The SPY distribution source remains Yahoo action-field data rather than an issuer-audited ledger; candidate curves retain the adjusted-open approximation. This correction resolves the benchmark cost mismatch only, not the broader accounting-validation work.

**Current project status remains holding pattern.** Do not start further theory tests, optimize candidates, or change Leading Candidate A unless the user explicitly authorizes it.


## 11.2. Phase 2A — Rule A preliminary explicit-cashflow audit (2026-12-08)

The user approved Rule A: rebalance only when the discrete allocation state changes among 100% SPY, 100% QQQ, and defensive 75% IEF / 25% XLP. Same-state month-end signals do not trigger trades; existing holdings drift naturally. Distribution cash is settled at the close on/after payable date and reinvested into current state target weights with 5 bps cost, without resetting existing holdings.

Successful workflow `48135891025`, artifact `16202026866`. Signal comparison passed across 239 completed months with zero base-signal or QQQ-lead decision mismatches and no partial December signal. NAV bridge max residual approximately $2e-10; zero rows over $1e-6; fee ledger reconciles; terminal receivables zero.

Preliminary results (2007-01-03–2026-12-03, 5,012 sessions, $100k initial, 5 bps/side):
- Candidate A control: $857,791.36 ending, 11.3956% CAGR, -17.3169% max DD, 12.2568% vol, 0.9462 Sharpe, 30 state changes, $10,822.22 fees.
- Candidate A + 100% QQQ overlay: $993,160.75 ending, 12.2182% CAGR, -19.2323% max DD, 14.1697% vol, 0.8883 Sharpe, 43 state changes, $19,461.81 fees.

Overlay ends 15.78% higher than control, but with deeper drawdown, higher volatility, and lower Sharpe. This is not a final audit-passed result or a model adoption. Remaining work: direct issuer/SEC confirmation or formal qualification of QQQ special events, independent ledger reconstruction, end-to-end payable-date/state-transition timing test, final audit sign-off. Archive: `/Investment_Research/Independent_Audit_2026-12-08/Phase_2A_RuleA/`.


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


## Latest handoff state — 2026-12-08, Phase 2B official-only audit

Continue only the audit of frozen Leading Candidate A with the 100% QQQ-when-leading overlay. Do not introduce alternative models, indicators, parameter changes, or higher trading-cost scenarios.

**User-approved Rule A:** rebalance only when the discrete allocation state changes among 100% SPY, 100% QQQ, and defensive 75% IEF / 25% XLP. Same-state month-end signals cause no trade; holdings drift naturally. Distribution cash settles at the close on/after payable date and is reinvested into the current state target without resetting existing holdings. Every buy/sell, initial purchase, and distribution reinvestment costs 5 bps per traded side.

**Final official-only run:** GitHub Actions `48138440255`; artifact `16203620629`; ZIP SHA-256 `5caf45b9083d2dfd40cf87e06dd54b7fed7192bd3e61e8fe4af49713548ac1ef`. Permanent archive: `/Investment_Research/Independent_Audit_2026-12-08/Phase_2B_Final_OfficialOnly/`.

**Official-only results** (2007-01-03–2026-12-03, 5,012 sessions, $100,000 initial, 5 bps/side):
- Candidate A control: $857,791.36 ending; 11.3956% CAGR; -17.3169% max DD; 12.2568% volatility; 0.9462 Sharpe; 30 state changes; $10,822.22 fees.
- Candidate A + 100% QQQ: $991,100.52 ending; 12.2065% CAGR; -19.2323% max DD; 14.1699% volatility; 0.8876 Sharpe; 43 state changes; $19,422.35 fees.
- Overlay ends $133,309.16 / 15.54% higher but has a deeper drawdown, higher volatility, and lower Sharpe.

Eight accounting primitive tests and two Rule A integration tests passed. The final workflow checks per-trade 5-bps fees and NAV bridge. Independent ledger reconstruction passed all 14 checks. A separate full-period engine using the same pinned raw OHLC/action snapshot and official-only issuer distribution ledger matched daily equity curves within $5.24e-9, daily returns within 5e-11, daily fees within 5.82e-11, and all state transitions/signals.

**Data treatment:** normalized official QQQ input has 87 records (81 portfolio-period, 6 RSI warm-up); raw Invesco ledger has 89, with 2 pre-warm-up events omitted. The two secondary-only Yahoo/third-party QQQ claims (2010-06-25 $0.089 and 2011-12-27 $0.049) are excluded from signal and cashflow inputs and remain in `QQQ_secondary_unverified_distribution_exceptions.csv`. The 2020-09-21 Invesco issuer event absent from Yahoo is included.

**Fee ledger correction:** an intermediate version had malformed row-level rebalance fee cells due vector/scalar indexing. This is corrected in the final engine; every initial purchase, rebalance, and distribution-reinvestment fee is verified at 5 bps of its own notional (max residual ~1.14e-11).

**Remaining work:** final review of source-exception register and audit sign-off. No adoption of the QQQ overlay or replacement of the active Leading Candidate A is authorized.


### 2026-12-08 — independent second implementation passed

- Added `research/audit/independent_second_implementation.py`, a separately coded signal and position/cashflow engine. It does not import the primary engine; it uses an independent monthly signal path and bisection-based transaction-cost solver.
- Local reconciliation: 239 monthly signals, zero base/QQQ decision or missingness mismatches; 10,024 daily portfolio rows; maximum daily NAV difference $0.0000000091; 1,883 trade rows with zero missing/extra keys; 1,114 distribution entitlement rows with zero missing/extra keys; zero payable-date/payment-session mismatches; 22 event-window rows with zero missing/extra keys.
- Trade-notional max difference $0.0000000087; fee max difference $0.0000000000024; distribution cash amount max difference $0.000000000011; peak-to-trough event return difference < 5e-16.
- Full two-engine GitHub Actions workflow succeeded: run `48139757056`, artifact `16203302133`, ZIP SHA-256 `12f0cc3962b2d4a40070195ef3e01e19e1465812ad9892ac968562b4f052df0f`.
- Workflow ran 8 synthetic accounting primitive tests, 2 Rule A end-to-end integration tests, primary explicit-cashflow engine, independent second engine, and full signal/trade/distribution/NAV/event reconciliation. All passed.
- Current audit report: `research/audit/INDEPENDENT_AUDIT_READINESS_REPORT_2026-12-08.md`. Current run manifest: `research/audit/audit_run_2026-12-08_official_only_manifest.json`.
- Remaining gates: broaden synthetic edge-case coverage; prepare evidence package for external independent reviewer. This is not yet a third-party audit opinion.
