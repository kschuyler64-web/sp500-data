# MASTER HANDOFF PROMPT — S&P 500 INVESTMENT RESEARCH
**As of:** 2026-12-07  
**Active baseline:** Leading Candidate A (SPY/XLU ratio, 10-month, 75/25 IEF/XLP)  
**Purpose:** This document is the operational handoff for a fresh ChatGPT conversation. It must let the next assistant resume the project without relying on chat history, rediscovering solved data problems, re-running completed work, confusing old model names, or inventing missing evidence.

---

# 0. MANDATORY FIRST INSTRUCTIONS

You are continuing an established, evidence-driven investment research project. The user expects careful continuity and is frustrated by rediscovery, unsupported claims, and incorrect backtest conclusions.

Before doing any research, read these current canonical files from the user's GitHub fork:
1. `research/PROJECT_SOURCE_OF_TRUTH.md`
2. `research/PROJECT_HANDOFF_PROMPT_2026-12-07.md`
3. `research/DATA_WORKAROUND_REGISTER.md`
4. `research/CONTINUITY_LOG.md`
5. `research/BACKTEST_PROTOCOL.md`
6. `research/MODEL_REGISTRY_AND_PRESERVATION_RULE.md`
7. The latest report/specification for the specific challenger under discussion.

Then inspect the current GitHub branch heads, workflow definitions, latest completed workflow runs, artifact IDs, commit SHAs, and relevant files. Search the ChatGPT Library for existing inputs, outputs, scripts, reports, and user uploads before asking for anything or retrieving another copy.

**Do not treat this handoff as permission to start a new test.** Wait for the user's specific direction. If the user says “continue,” continue the most recent authorized task, not a new research branch or broad test matrix.

Use the latest canonical repository state when details conflict. Older handoffs and prior model names are historical records, not authority over the current frozen model.

# 1. PROJECT PURPOSE AND DECISION STANDARD

The user's stated goal:

“Build me a model that intelligently reduces investment risks in a measured and reasonable way, can restore investment risks when warranted, and potentially beat buy and hold. Reduced trading costs should be a consideration.”

Success is not merely avoiding drawdowns. Evaluate the balance among:
- Long-run compounding and CAGR.
- Ending wealth versus SPY buy-and-hold.
- Maximum drawdown, depth/duration, and recovery.
- Participation in recoveries and upside capture.
- Downside capture and loss severity.
- Turnover, trading costs, slippage, and operational simplicity.
- Robustness across different market environments and independent episodes.
- Data quality, point-in-time validity, and reproducibility.

The user has said losses have an emotional impact, so downside reduction matters. However, the user has also repeatedly emphasized that reducing risk at the expense of too much compounding is not success. Do not optimize one metric in isolation.

Preserve the user's research principle:
“Don't demand perfect evidence before buying something. Demand progressively stronger evidence before buying everything.”
This is a research philosophy, not an authorization to lower data-quality standards or make unsupported claims.

# 2. THE ONLY ACTIVE BASELINE — FROZEN LEADING CANDIDATE A

Always use its full name to avoid collisions:
**Leading Candidate A (SPY/XLU ratio, 10-month, 75/25 IEF/XLP).**

Exact frozen rules:
- At each completed calendar month-end, calculate SPY adjusted close divided by XLU adjusted close.
- Compare the current month-end ratio with the ratio 10 completed months earlier.
- If the current ratio is strictly higher: allocate 100% SPY.
- If the ratio is equal or lower: allocate 75% IEF and 25% XLP.
- Signal is known only after the completed month-end.
- Execute allocation changes at the next common trading-session open.
- Standard initial capital: $100,000.
- Standard comparison cost: 5 basis points per traded side.

Do not change the signal, adjusted-close ratio definition, 10-month lookback, monthly frequency, allocation weights, execution timing, or baseline instruments unless the user explicitly authorizes a baseline change.

Do not silently change adjusted-close ratio momentum into price-only momentum. That would be a separate, explicitly labeled audit/challenger.

All new ideas must be isolated, separately named challengers. Compare each directly with unchanged Candidate A using identical data, dates, costs, execution, and corporate-action treatment. No challenger is promoted automatically. Only the user can authorize changing the active model.

Do not introduce CNN, GDELT, breadth, VIX, rates, macro regime labels, sentiment, or other indicators into the baseline. Do not reopen archived work unless the user asks.

# 3. MODEL-NAME COLLISION — CRITICAL

Many older projects used labels such as “Candidate A.” They are not the current active model.

The active model is only the SPY/XLU 10-month adjusted-close relative-ratio model with 75% IEF / 25% XLP in the non-positive state.

Historical and archived models include:
- Older weekly SPY/BIL staged exit/reentry systems, including Original V2, V5, E4/S0 and related variants.
- SPY 10-month moving-average systems with SPY/BIL or SPY/IEF defensive sleeves.
- SPY/XLU/BIL Candidate A–E experiments.
- SPY/IEF 200-day moving-average comparisons and Side Test B.
- Other SPY/XLU strategies using 100% IEF, XLU, SHY, or different defensive mixes.
- CNN Fear & Greed overlays.
- GDELT / ChatGPT Sentiment Indicator.
- Breadth, Tides/Cabot, VIX, rate-regime, and other market-timing research.

Preserve their files, branches, scripts, manifests, and conclusions. Mark them ARCHIVED or SUPERSEDED; do not delete them or let their results redefine active Candidate A.

# 4. CURRENT COMPLETED QQQ RESTORE POINT CHALLENGER

The most recent user-requested test explored replacing SPY with QQQ during Candidate A risk-on periods, with an RSI-based return to SPY.

## Exact challenger definition
- The frozen Candidate A SPY/XLU signal is unchanged.
- If Candidate A is defensive: 75% IEF / 25% XLP, regardless of RSI.
- If Candidate A is risk-on: compare QQQ 14-month monthly Wilder RSI with SPY 14-month monthly Wilder RSI.
- If QQQ RSI is strictly greater than SPY RSI: hold 100% QQQ.
- If QQQ RSI is equal to or below SPY RSI: hold 100% SPY. This is the “SPY Restore Point.”
- Signals use completed month-end observations and execute at the next common trading-session open.
- RSI calculation uses a 14-month arithmetic seed followed by Wilder recursive smoothing.
- Two years of pre-start data are used to initialize RSI only. They must NOT initialize the frozen Candidate A SPY/XLU 10-month signal.
- Candidate A's in-sample 10-month signal lookback begins at the portfolio start; first valid month-end signal is 2007-11-30 and execution is 2007-12-03.

## Corrected run and evidence identifiers
- Corrected GitHub Actions workflow run: `47927686642`.
- Artifact ID: `16108861549`.
- Artifact SHA-256: `74f8b4149e0fd8d219b4404f19042b481cf94e478f82268aa492e81633844ee5`.
- 5,012 common sessions, 2007-01-03 through 2026-12-03.
- $100,000 initial capital; 5 bps per traded side.
- Corrected paired run calculates both unchanged Candidate A and the QQQ challenger on the same calendar and cost basis.
- The paired Candidate A row exactly reproduces the established 5-bps result.
- A first run (workflow `47927170222`, artifact `16106773201`) was discarded because pre-start SPY/XLU ratio history was incorrectly used to initialize Candidate A's signal. Never quote that first run.

## Corrected full-period results

| Metric | Frozen Candidate A | QQQ Restore Point |
|---|---:|---:|
| Ending value | $886,913.76 | $1,024,723.30 |
| CAGR | 11.5825% | 12.3947% |
| Maximum drawdown | -17.3093% | -19.0680% |
| Annualized volatility | 12.2825% | 14.1864% |
| Sharpe, risk-free rate zero | 0.9552 | 0.8960 |
| One-way turnover | 60.0 | 86.0 |
| Allocation changes | 30 | 43 |
| Average SPY weight | 62.49% | 21.31% |
| Average QQQ weight | 0.00% | 41.18% |
| Average IEF weight | 28.13% | 28.13% |
| Average XLP weight | 9.38% | 9.38% |

QQQ adds $137,809.54 (15.54%) of ending wealth and 0.8122 percentage points of CAGR. However, maximum drawdown is 1.7587 percentage points deeper, volatility is 1.9039 points higher, Sharpe is 0.0592 lower, turnover rises from 60 to 86, and allocation changes rise from 30 to 43.

QQQ RSI led SPY in 98 of 140 valid risk-on month-end observations (70%). QQQ was held for 41.18% of all sessions; SPY 21.31%; defensive allocation 37.51%.

Seven QQQ-to-SPY Restore Point execution dates:
- 2012-11-01
- 2014-04-01
- 2017-07-03
- 2022-02-01
- 2023-05-01
- 2024-08-01
- 2026-08-03

These transitions are not defensive exits. SPY is still an equity exposure. The base Candidate A defensive signal is the only mechanism in this challenger that moves to IEF/XLP.

## Great Recession and ten decline episodes

Great Recession (S&P price peak 2007-10-09 to trough 2009-03-09):
- S&P price decline: -56.8%.
- SPY total return: -49.77%.
- Both Candidate A and QQQ challenger portfolio return: -4.31%.
- Both worst drawdown within interval: -9.92%.
- Both identical because Candidate A turned defensive on 2007-12-03 and remained defensive through the trough.

Previously frozen ten S&P 500 declines of 9%+ (strategy peak-to-trough event return):

| Event | S&P price decline | SPY total return | Candidate A | QQQ challenger |
|---|---:|---:|---:|---:|
| May 21–Aug 25, 2015 | -12.4% | -11.86% | -11.86% | -11.09% |
| Nov 3, 2015–Feb 11, 2016 | -13.3% | -12.81% | -0.99% | -1.13% |
| Jan 26–Feb 8, 2018 | -10.2% | -10.10% | -10.10% | -10.10% |
| Sep 20–Dec 24, 2018 | -19.8% | -19.34% | -7.35% | -8.05% |
| Feb 19–Mar 23, 2020 | -33.9% | -33.70% | -1.65% | -1.65% |
| Jan 3–Oct 12, 2022 | -25.4% | -24.50% | -13.91% | -17.29% |
| Jul 31–Oct 27, 2023 | -10.3% | -9.97% | -9.97% | -9.87% |
| Feb 19–Apr 8, 2025 | -18.9% | -18.76% | +0.57% | +0.57% |
| Jan 27–Mar 30, 2026 | -9.1% | -8.88% | -8.88% | -8.88% |
| Oct 6–Nov 20, 2026 | -11.6% | -11.46% | -11.46% | -11.46% |

QQQ challenger was better in two, worse in three, and unchanged in five. It was notably worse in 2018 Q4 and 2022. Event-level worst drawdown figures and detailed allocation states are in the full report.

**Interpretation/disposition:** QQQ leadership improved growth in this historical sample, but did not improve risk-adjusted performance or downside protection. Retain as an exploratory growth-oriented challenger; do not adopt automatically. The user has not approved changing Candidate A.

## QQQ files
- `research/qqq_monthly_rsi_restore_point.py`
- `research/QQQ_RSI_RESTORE_POINT_TEST_SPEC_2026-12-07.md`
- `research/QQQ_RSI_RESTORE_POINT_REPORT_2026-12-07.md`
- Corrected run `47927686642`, artifact `16108861549`.
- Corrected results ZIP was uploaded to ChatGPT Library as `/Investment_Research/QQQ_RSI_RESTORE_POINT_RESULTS_2026-12-07.zip`.

# 5. ORIGINAL LEADING CANDIDATE A PERFORMANCE AND DRAWdown REVIEW

Original package:
- `xlu-ratio-momentum-results_2026-12-06.zip`
- SHA-256 `c17ba0ba537facd9bd73d2e6c98dd9fddaf7ffa2669252b10df1ee1e270eba37`
- Workflow run `47709090615`
- Artifact `16012188418`
- Active strategy row: `SPY_XLU10m_IEF75_XLP25`
- 5,012 observations, 2007-01-03 through 2026-12-03.

Reported 5-bps results: $886,913.76 ending value; 11.5825% CAGR; -17.3093% max drawdown. At 10 bps: $860,662.70; 11.4143% CAGR; same max drawdown. At 0 bps: $913,938.02; 11.7508% CAGR; same max drawdown.

SPY buy-and-hold in that package: $749,938.50, 10.6465% CAGR, -55.2014% max drawdown, but at 0 bps. This is not a perfectly cost-matched benchmark. Disclose it whenever comparing these rows.

Drawdown review:
- Candidate A avoided much of the Great Recession collapse, with -4.31% portfolio return versus SPY total return -49.77% from S&P peak to trough; its worst drawdown within that interval was -9.92%.
- Post-GFC (2009-03-09 through 2026-12-03), Candidate A returned +726.60%, CAGR 12.6471%, ending multiple 8.266x; SPY returned +1,392.89%, CAGR 16.4650%, ending multiple 14.929x. Candidate A materially lagged SPY after the GFC.
- Relative wealth advantage narrowed from roughly 2.136x at the GFC trough to 1.183x by the end of the sample.
- Candidate A materially reduced losses in five of the ten frozen 9%+ declines: 2015–16, 2018 Q4, COVID, 2022, and 2025. It stayed 100% SPY through the other five.
- Candidate A maximum full-sample drawdown -17.3093% occurred Apr 29–Aug 8, 2011, not during the GFC.

Report: `research/LEADING_CANDIDATE_A_DRAWDOWN_EVENT_REVIEW_2026-12-07.md`.

# 6. REPOSITORY, FORK, BRANCHES, AND WORKFLOW RULES

User-owned fork:
https://github.com/kschuyler64-web/sp500-data

Upstream parent:
https://github.com/Johnbrick123/sp500-data

There is one connected user-owned fork, not multiple forks. Preserve branch history and do not force-push, delete branches, or merge unrelated research experiments into main without a clear reason.

Verified branch heads on 2026-12-07:
- `main`: `d77651205007cff1ad144d6f4600aedd798ed0fe` (contains current project source, handoff, data register, continuity log, QQQ challenger code/spec/report).
- `xlu-research-test`: `8b4a486c766da9ddf3b7e6e5df9423ffcce84d5c` (historical experiment branch; QQQ artifacts and scripts also reside here).
- `cnn-leading-candidate-one`: `9bc67446815430e494a352f0688f8f5a46e619f8` (archived).
- `research/frozen-ae-input-validation`: `0d5419837b90d5885a44622db86b2feee9e89392` (archived; retain source-audit evidence).
- `research/isolated-breadth-v21`: `ea378447455e28725ddd01d9e9b831dec245713d` (archived).
- `research/public-sentiment-prototype`: `2f8059701e9fdc317cf91b274375695a9b3beff9` (archived; do not continue GDELT).

These are branches in one fork, not separate forks. Recheck branch heads before relying on these SHAs in a future session.

Canonical repository docs:
- `research/PROJECT_SOURCE_OF_TRUTH.md`
- `research/PROJECT_HANDOFF_PROMPT_2026-12-07.md`
- `research/DATA_WORKAROUND_REGISTER.md`
- `research/CONTINUITY_LOG.md`
- `research/RESEARCH_DEPOSITORY.md`
- `research/BACKTEST_PROTOCOL.md`
- `research/MODEL_REGISTRY_AND_PRESERVATION_RULE.md`

Latest main commit for this handoff's source state: `d77651205007cff1ad144d6f4600aedd798ed0fe`. The project documents and QQQ code/report/spec are present on main. Verify before future updates.

Workflow history:
- Main ratio momentum run: `47709090615`, artifact `16012188418`.
- SPY/XLU input audit: run `47834218285`, artifact `16064529445`, hash `cd243048c006c1945358e428fa2f03408169ea08b1fb1d58827952d1c8c98efe`.
- IEF input audit: run `47865237543`, artifact `16079068690`.
- XLP retrieval/audit: run `47878229880`, artifact `16084574572`, hash `294696975b075e8678c6ed40884a548e4963a7d1fefc07dcf16287394053a743`.
- CNN diagnostic: run `47899479198`, artifact `16096117064`; archived/no adoption.
- QQQ first discarded run: `47927170222`, artifact `16106773201`; do not quote.
- QQQ corrected run: `47927686642`, artifact `16108861549`; use corrected report.
- GDELT runs `47919700656`, `47920137502`, `47920813521`, `47920955770`: archived, do not poll or continue.

Workflow caution:
- Existing workflow `.github/workflows/xlu_ratio_momentum.yml` runs a suite of historical/diagnostic jobs and checks out `xlu-research-test`. A push to main may trigger it. Inspect triggers and branch behavior before committing to avoid wasteful or unintended workflow execution.
- No assumption that a GitHub workflow completed successfully just because it was triggered. Inspect run status, job status, step status, logs, uploaded artifact, artifact contents, and hashes.
- Never claim a backtest result based only on a script, a running workflow, or a success badge. Inspect actual output rows.

# 7. PRIMARY DATASET AND PROVEN DATA-ACCESS PATH

Canonical upstream repository:
https://github.com/Johnbrick123/sp500-data

Canonical release:
https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet

User fork:
https://github.com/kschuyler64-web/sp500-data

Documented Parquet columns:
`date,ticker,open,high,low,close,volume,adj_close,dividends,stock_splits,source`.

Dataset documentation reports:
- 12,285,625 records.
- 1,895 tickers.
- 1,742 historical S&P 500 members.
- About 3,019 constituent-days with suspended/missing/no-trade observations explicitly identified.
- Reported 99.990% agreement with CRSP within 0.5 percentage points across roughly 6.94 million member-days.
- Membership provenance varies by era. 2019 onward membership was reconstructed from Wikipedia change logs; do not treat all eras as equally verified.

## Proven data access workaround
The local runtime previously lacked a working Parquet reader, and package installation failed because of DNS/network restrictions. Do not repeat local pip installs or ask the user to install Python.

Successful path:
1. Use GitHub Actions hosted runner.
2. Install/use DuckDB in the hosted runner.
3. Read the public Parquet release directly.
4. Query only required tickers/date ranges where possible.
5. Export CSV/JSON audit outputs.
6. Upload outputs as workflow artifacts.
7. Download the artifact and inspect it.
8. Preserve input/output hashes, run ID, artifact ID, script commit, workflow commit, and methodology.

For the corrected QQQ test, the canonical Parquet already contained SPY, XLU, QQQ, IEF, and XLP; no separate Yahoo QQQ download was needed.

# 8. DATA QUALITY AND COMPLETENESS — REQUIRED CHECKLIST BEFORE ANY BACKTEST

Do not treat data acquisition, parsing, validation, and backtesting as one step. Report each separately. Before any performance result is accepted, perform and document the checks below, scoped to the tickers, dates, and features actually used.

## A. Data identity and provenance
- Identify exact upstream URL/release/tag/commit and dataset snapshot.
- Record retrieval date, source field, schema, source/provider per ticker, and any transformation.
- Preserve raw input before modification.
- Record byte size and SHA-256 for each input and output.
- Record script path, script commit SHA, workflow YAML commit SHA, workflow run ID, artifact ID, and artifact hash.
- Do not mix data snapshots or provider conventions between baseline and challenger.
- Preserve immutable snapshots because adjusted history may later be restated.

## B. Date range and expected-session completeness
- Define requested start/end and actual available start/end for every ticker.
- Use an independent exchange-session calendar (XNYS/NYSE as appropriate) rather than treating observed rows as proof of completeness.
- Check duplicates, missing sessions, unexpected dates, nulls, zero/negative prices, non-finite values, stale values, and suspicious jumps.
- Never forward-fill missing market bars to manufacture tradable prices.
- For portfolio calendars, use the intersection of required assets' valid common sessions, but also report each asset's missing dates separately.
- Record IPO/inception dates, delistings, suspensions, ticker changes, and periods with no trade.
- If a required asset lacks a common session, do not quietly substitute another date or price. Explain treatment and align baseline/challenger.
- Ensure the test has enough pre-start history for indicators, but distinguish indicator warm-up from the baseline's original in-sample signal warm-up.

## C. OHLC and adjustment basis
- Inspect the `source` field by ticker and date range.
- Determine whether `close` is raw/as-traded or already split-adjusted.
- Yahoo Close in the extracted SPY/XLU series is already split-adjusted. Never apply the split factor a second time.
- Other sources such as Tiingo/WIKI/CRSP may use as-traded basis; normalize only once and document it.
- Distinguish raw OHLC, split-adjusted OHLC, adjusted close, and total-return series.
- Do not combine price basis from one provider with adjustment factors from another without a reconciliation.
- Check OHLC ordering and impossible bars; inspect large price discontinuities and corporate-action dates.

## D. Corporate actions and distributions
- Preserve dated split/dividend records and issuer source documents.
- Check ex-dates, pay dates, amounts, frequency, special distributions, reverse splits, and missing Yahoo events.
- Avoid double-counting distributions already included in adjusted close.
- For total-return portfolios, ensure distributions are credited to the correct holder based on ex-date entitlement.
- Prefer official issuer records where available; retain discrepancies rather than silently overwrite.
- Reconcile distributions against price/adjusted-close behavior, but recognize internal consistency does not prove issuer truth.
- Document whether returns are price-only, total-return, or include cash distributions, and whether reinvestment occurs at open or close.

## E. Point-in-time membership / survivorship / ticker recycling (if constituents or breadth are used)
- Use historical point-in-time membership, not current constituents projected backward.
- Audit membership start/end intervals, source provenance by era, ticker reuse/recycled symbols, mergers, delistings, bankruptcies, suspensions, and missing constituent days.
- Use no-trade/suspended-day and exit-gap files.
- Do not silently drop a delisted security or carry its last price forward.
- Identify when a security leaves the index and how its final return/exit is handled.
- Do not treat 2019+ Wikipedia-reconstructed membership as equal confidence to directly sourced older records.
- Do not use broad-market or ETF breadth as S&P 500 constituent breadth without explicitly labeling it a proxy.
- These checks are not part of the current baseline signal, but remain mandatory if a future user-authorized test uses constituent data.

## F. Signal and timing integrity
- Signal must use only data available at its stated observation time.
- Monthly signals use completed calendar month-end data only.
- A signal observed at month-end executes no earlier than the next common trading-session open.
- No look-ahead, future revisions, same-day close sizing for same-day open orders, or use of incomplete month data.
- Indicator warm-up must be declared. Do not accidentally let pre-start history alter the frozen baseline's established in-sample warm-up convention.
- Store signal values, dates, target weights, and actual execution dates in a separate audit file.
- Verify each target allocation sums to 100% and that allocation changes occur only when intended.
- Verify the first valid signal and first execution manually.

## G. Portfolio accounting and execution
- Use next-session open execution; size orders using information available before execution.
- Avoid legacy logic that uses same-day close NAV to size an order filled at that day's open.
- Reconcile opening gap returns, intraday returns, distributions, cash, and rebalancing.
- Do not let a missing/invalid price create a negative NAV reset or silently reset capital to $100,000.
- Fail loudly on non-positive NAV, missing required data, duplicate trade rows, or impossible weights.
- Explicitly state whether execution prices are raw open, split-adjusted open, adjusted-open proxy, or another basis.
- Apply costs to actual traded notional/turnover. Clearly define “bps per traded side” and whether a full rotation incurs costs on both sale and purchase legs.
- Include slippage only if requested or justified; never quietly omit meaningful costs.
- Check cash balances and distributions separately from security returns.

## H. Benchmark alignment
- Strategy and benchmark must have the same initial capital, first investment date, execution convention, valuation dates, and transaction-cost assumptions.
- Do not compare a next-open strategy entry with a benchmark starting at a prior close.
- If benchmark cost is zero while strategy cost is 5 bps, disclose mismatch and do not claim strict cost parity.
- Calculate benchmark total return with correct compounding; for split overnight/intraday return use `(1 + overnight_return) * (1 + intraday_return) - 1`, not their sum or product alone.
- Independently verify benchmark calculations.

## I. Independent engine / reconciliation tests
- Where practical, independently reproduce portfolio accounting using a second implementation or hand-check selected dates.
- Reconcile daily portfolio NAV and cashflows; spot-check trades, ex-dividend dates, splits, month boundaries, and defensive transitions.
- Test synthetic edge cases for execution mechanics, missing data, corporate actions, and NAV integrity. Passing synthetic tests validates code mechanics only, not market performance.
- Compare baseline outputs with the canonical stored baseline; a paired test must reproduce the exact baseline metrics before challenger results are interpreted.
- Do not use an engine built for another strategy's instruments/ledger as canonical without validation.

## J. Performance reporting and robustness
At minimum, report:
- Exact period, number of sessions, initial capital, costs, and data snapshot.
- Ending wealth, CAGR, max drawdown, annualized volatility, Sharpe with risk-free convention, turnover, transaction costs, and allocation changes.
- Time in each allocation, and where relevant upside/downside capture.
- Drawdown episode returns, worst intra-window drawdown, recovery time, and allocation at event peak/trough.
- Full-sample results and predeclared holdout/subperiod analysis when relevant; do not create post-hoc splits to flatter the model.
- Sensitivity to transaction costs if requested.
- All caveats, conflicts, proxy inputs, missing observations, and unresolved checks.
- Do not claim statistical significance or robustness from one historical sample without suitable tests.

# 9. KNOWN SOURCE-SPECIFIC DATA WORKAROUNDS — DO NOT REDISCOVER

## SPY and XLU
- Canonical Parquet/Yahoo source extracted using GitHub Actions.
- SPY: 8,034 rows, 1995-01-03 through 2026-12-03.
- XLU: 7,030 rows, 1998-12-22 through 2026-12-03.
- Dec 7 audit found zero missing expected NYSE sessions, unexpected dates, null prices, or nonpositive prices in the audited range.
- Yahoo Close was already split-adjusted. Do not apply split factors again.
- SPY had 128 dividend event rows and no split event in the audited data.
- XLU had 112 dividend event rows and one 2-for-1 split dated 2025-12-05.
- Adjusted-close internal return arithmetic matched (close + dividends) / prior close to floating-point tolerance in audited rows. This is an internal consistency check, not independent validation of every issuer payment.
- Audit workflow run `47834218285`, artifact `16064529445`, SHA-256 `cd243048c006c1945358e428fa2f03408169ea08b1fb1d58827952d1c8c98efe`.
- Script commit `d3a47171623873739ad4a497e1951f4a05d4efc5`; workflow commit `6301f2ef08c83e467c8a14ec44e55fbb31c2ab48`.

## IEF
- Canonical Parquet price input; official iShares/BlackRock distribution records preferred.
- 235 official distribution events from 2007-05-30 through 2026-12-03.
- Yahoo omitted the 2026-12-01 $0.305785 distribution. Use official issuer value.
- Audit commit `a734e020cb2e3187b362147eabb27941743dd1a4`; workflow run `47865237543`; artifact `16079068690`.

## XLP
- Canonical Parquet/Yahoo price data: 7,030 rows from 1998-12-22 through 2026-12-03.
- 4,911 expected XNYS sessions in aligned portfolio window; no missing bars in audited range.
- State Street official API and official historical workbook each had 111 rows; dates and total amounts matched across all 111, and ex-dates matched Yahoo event dates.
- One amount conflict: 2009-12-18 issuer/SSGA $0.171410 versus Yahoo $0.249. Use official issuer value and preserve conflict.
- None of the tested rotation portfolios held XLP on that date.
- Commit `fc436261a79c22d6ef757ef68b6e0a167013f0d2`; run `47878229880`; artifact `16084574572`; SHA-256 `294696975b075e8678c6ed40884a548e4963a7d1fefc07dcf16287394053a743`.

## BIL (historical research, not active A allocation)
- Yahoo split-adjusted, dividend-excluded daily OHLC: 2007-05-30 through 2026-12-04, 4,912 rows; portfolio common calendar through 2026-12-03, 4,911 sessions.
- Official SSGA workbook: 234 ex-date rows.
- BIL reverse split 1-for-2 effective 2017-11-30. Double pre-split distribution amounts to align with current-share Yahoo price basis.
- SSGA workbook has zero on 2022-03-01, while Yahoo and DivTrkr list $0.022. Reconciled ledger adds $0.022 and flags override; corrected 2022 total $1.235786 across nine payments, consistent with DivTrkr rounded $1.24 / nine payments.
- SSGA records $0.29709 on 2026-12-01, absent from Yahoo dividend action field. Use issuer ledger.
- Marilux BIL adjusted OHLC is cross-check only. Reconstructed close within 1.13 bps max absolute error of Yahoo Close; reconstructed open within 6.53 bps. Its adjustment convention is not automatically equivalent to explicit cashflow total return.
- Known Library files: `BIL_day_adj_2007-05-30_2026-12-04.csv`, `BIL_official_SSGA_distribution_ledger_2007-2026.csv`, `BIL_distribution_ledger_reconciled_2026-12-07.csv`, `BIL_reconstructed_price_and_explicit_TR_validation_2026-12-07.csv`, `BIL_reconstruction_validation_manifest_2026-12-07.json`.

## Known additional sources
- Marilux: https://marilux.dev/en/data/SPY/ ; /XLU/ ; /BIL/ . Already discovered; use as cross-check unless adjustment conventions are reconciled.
- State Street ETF distribution page: https://www.ssga.com/us/en/individual/resources/documents/etf-dividend-distributions
- State Street workbook: https://www.ssga.com/library-content/products/fund-data/etfs/us/spdr-etf-historical-distributions.xlsx
- BlackRock/iShares official IEF distribution records.
- FRED DGS10/DGS2 were used for descriptive rate attribution only; not active signals.
- CNN Fear & Greed CSV: https://raw.githubusercontent.com/whit3rabbit/fear-greed-data/main/datasets/cnn_fear_greed.csv ; historical diagnostic only.
- GDELT 2.1 archive/master list: https://data.gdeltproject.org/gdeltv2/ and https://data.gdeltproject.org/gdeltv2/masterfilelist.txt ; archived research only.

# 10. SOLVED ENGINE / DATA FAILURES AND EXACT WORKAROUNDS

1. **Local Parquet access failure:** local reader installation failed due DNS. Use hosted GitHub Actions + DuckDB; do not retry local installs or ask user to install tools.
2. **Yahoo double split adjustment:** Yahoo Close already split-adjusted for SPY/XLU series; applying splits twice caused extreme false returns (example AAPL off by 56x and phantom basket alpha). Use `source` metadata; adjust as-traded series once only.
3. **Yahoo adjusted-close restatement:** preserve immutable raw OHLC, dated corporate-action ledger, source snapshots, and SHA-256 hashes.
4. **Ticker recycling/survivorship:** use point-in-time membership, recycled ticker checks, delisted history, `no_trade_days.csv`, and `exit_gaps.csv`. Upstream docs flag 17 recycled symbols. Never project today's membership backward. Membership quality differs by era; 2019+ Wikipedia bridge is a caveat.
5. **Look-ahead sizing bug:** legacy `qbt/engine.py` sized same-day open fills using same-day close NAV. Use next-session open with only pre-execution information. Align benchmark start/valuation dates.
6. **Adjusted-open proxy/ex-date entitlement:** `adjusted_open = raw_open * adjusted_close / raw_close` is approximate. Existing holders own ex-date distribution receivables; new open buyers do not. Audited max opening-value proxy errors: SPY 3.46 bps, XLU 5.00 bps, BIL 0.16 bps. Prefer explicit ledger: split-adjusted dividend-excluded OHLC; credit official distribution to prior-close holders before opening NAV; reinvest at close on non-rebalance days. Never mix proxy and explicit-cashflow results silently.
7. **Old monthly engine defects:** `three_asset_monthly.py` trimmed SPY/XLU warm-up to first common BIL date (losing ten valid signals), conflated signal cutoff and valuation end, could reset nonpositive NAV to starting capital, and did not independently prove calendar completeness.
8. **Corrected separate three-asset engine:** `three_asset_monthly_explicit.py` preserves SPY/XLU pre-BIL warm-up, separates `signal_cutoff_month` and `valuation_end_date`, requires independent expected common-session calendar, fails on missing prices, and raises on non-positive NAV. First valid signal 2007-04-30, executed 2007-05-30; 236 monthly signals through 2026-11-30; ten synthetic tests passed. It was built for the separate SPY/XLU/BIL Candidate A/E study, **not validated as the canonical engine for active A's IEF/XLP sleeve**.
9. **Distribution discrepancies:** preserve BIL 2017 reverse split, BIL 2022 $0.022 override, BIL 2026-12-01 $0.29709, IEF 2026-12-01 $0.305785, and XLP 2009-12-18 issuer/Yahoo conflict. Prefer official issuer data; never silently overwrite.
10. **CNN benchmark compounding error:** incorrect benchmark multiplied two simple returns. Correct overnight/intraday composition is `(1 + overnight_return) * (1 + intraday_return) - 1`. CNN strategy rows were reported unaffected; invalid benchmark row withdrawn. A corrected benchmark artifact was not confirmed. Do not quote the invalid benchmark or claim a rerun without inspecting artifact.
11. **GDELT parser/archive error:** parser expected 27 fields but read 11-column GDELT 1.0 daily compatibility archives and reported zero records. Those zeros were parser failures, not no data. Corrected to GDELT 2.1 15-minute GKG/document archives; validated official master list MD5, byte size, 27-column schema, timestamp prefix. Historical runs 47919700656 and 47920137502; current snapshot 47920813521; matched-time run 47920955770 last recorded in progress. **GDELT is now archived at user's instruction. Do not poll, extend, or use it.**

# 11. EXISTING FILES AND USER-SHARED MATERIAL — SEARCH BEFORE REQUESTING

The ChatGPT Library contains a substantial collection. The inventory below is known but may not be exhaustive. Verify exact file ID, version, path, byte size, and hash before materializing or relying on any item. Duplicates in root, `/Research/`, `/Research/Artifacts/`, and `/Research_Artifacts_2026-12-07/` may be distinct snapshots; preserve them.

## Core documents
- `PROJECT_SOURCE_OF_TRUTH.md`
- `PROJECT_HANDOFF_PROMPT_2026-12-07.md`
- `DATA_WORKAROUND_REGISTER.md`
- `CONTINUITY_LOG.md`
- `RESEARCH_DEPOSITORY.md`
- `BACKTEST_PROTOCOL.md`
- `MODEL_REGISTRY_AND_PRESERVATION_RULE.md`
- `HISTORICAL_DATA_PIPELINE_AUDIT_2026-12-04.md`
- `INDICATOR_ROLE_AND_VALIDATION_CHECKPOINT.md`
- `MOMENTUM_FAMILY_DEFINITION_AUDIT.md`
- `EXPLORATORY_SPY_XLU_SHY_SCREEN.md`
- `ENGINE_AUDIT_2026-12-07.md`

## User-provided source material
- `Pasted text (1).txt` through `Pasted text (7).txt`; Dec 7 `Pasted text (7).txt` is the user-provided master handoff resolving the active model-name conflict.
- `sentiment.xls`: user-shared workbook; archive with rejected GDELT/CSI work, not an active A input.
- `image(1).png` through `image(10).png`, `image(20261207-174137).png`, `image(20261207-183624).png`, `image(20261207-190522).png`, `download.png`: retain as historical context; inspect only if specifically needed.

## Active Candidate A and related results
- `xlu-ratio-momentum-results_2026-12-06.zip` and `xlu-ratio-momentum-results.zip`.
- `LEADING_CANDIDATE_A_DRAWDOWN_EVENT_REVIEW_2026-12-07.md`.
- `QQQ_RSI_RESTORE_POINT_RESULTS_2026-12-07.zip` in `/Investment_Research/`.
- QQQ report/spec/script listed in Section 4.
- CNN diagnostic artifact run 47899479198 / artifact 16096117064; persistence in Library was previously not confirmed.

## ETF input and cashflow packages
- `BIL_day_adj_2007-05-30_2026-12-04.csv`.
- `BIL_official_SSGA_distribution_ledger_2007-2026.csv`.
- `BIL_distribution_ledger_reconciled_2026-12-07.csv`.
- `BIL_reconstructed_price_and_explicit_TR_validation_2026-12-07.csv`.
- `BIL_reconstruction_validation_manifest_2026-12-07.json`.
- `SPY_XLU_BIL_explicit_cashflow_inputs_2007-05-30_2026-12-03.csv`.
- `SPY_XLU_BIL_explicit_cashflow_manifest_2026-12-07.json`.
- `IEF_vs_BIL_rotation_research_package_2026-12-07.zip`, associated report and manifest.
- `SIDE_TEST_B_PRELIMINARY_PACKAGE_2026-12-07.zip`, report, XLP research package and results report.
- `REGIME_CHANGE_ONLY_EXECUTION_PACKAGE_2026-12-07.zip`, report.
- `FLAWED_PROTOCOL_FULL_XLU_CANDIDATE_MATRIX_2026-12-07.csv`, summary, report, addendum, defensive episode returns and follow-up. Historical/flawed protocol; do not use as valid evidence.

## Older research and scripts
- `AUDITED_HYBRID_AUTOMATIC_REDEPLOYMENT_2026-12-07.zip` and `REPORT.md`.
- `SPY_BIL_backtest_run8_results.zip`.
- `sp500-breadth-research-run2.zip`, `sp500-breadth-research-run8.zip`, `sp500_breadth_v21.csv`.
- `breadth_weekly_jump_quality_audit.csv`, `breadth_jump_crosscheck.csv`.
- `asymmetric_turning_point_events.csv`, `asymmetric_continuous_quintiles.csv`, `asymmetric_episode_turning_point_audit.csv`, `asymmetric_signal_event_summary.csv`.
- `three_asset_xlu_engine.zip`, `sp500_backtest_stage_v22.zip`.
- `prepare_spy_bil_data*.py`, `spy_bil_backtest_harness*.py`, `generate_provisional_signals*.py`, `run_benchmark_controls*.py`, `build_sp500_breadth*.py`, `inspect_uploaded_parquet.py`, `three_asset_monthly_explicit.py`.
- Membership files previously named `membership_intervals.parquet` and `membership_intervals(1).parquet`; verify presence before use.
- Keep old packages as historical records. Do not reactivate them without explicit user request.

# 12. EVIDENCE LABELS AND REPORTING LANGUAGE

Use these labels consistently:
- **CONFIRMED:** directly inspected source/file/workflow evidence.
- **CALCULATED:** reproduced by a script from identified inputs.
- **REPORTED:** taken from a prior report/artifact but not independently rerun in current work.
- **PROXY:** approximate source, price, or execution convention.
- **PENDING:** required validation or work not completed.
- **BLOCKED:** a specific dependency prevents completion.
- **CONFLICTING:** sources disagree; record both and explain chosen convention.
- **SUPERSEDED:** replaced by a corrected version; preserve old record.
- **ARCHIVED:** retained but out of active scope.

A successful workflow trigger is not proof of success. A successful workflow is not proof that the calculation is correct. A successful calculation is not proof that inputs are complete. State which stages were completed:
1. Source discovered.
2. Data retrieved.
3. Data parsed.
4. Completeness and source validated.
5. Calculations executed.
6. Results independently checked.
7. Artifact inspected and hashed.
8. Findings documented and persisted.

Never fabricate data, metrics, artifact IDs, SHAs, source confirmations, or repository updates. If a value is unavailable, state it is unavailable. Do not silently fill missing prices, distributions, or membership.

# 13. PERMANENT REPOSITORY AND LIBRARY GOVERNANCE

The durable project record has two required locations:

## GitHub fork
https://github.com/kschuyler64-web/sp500-data

Use GitHub for version-controlled:
- Model definitions and registry.
- Source-of-truth and handoff docs.
- Data dictionaries and workaround registers.
- Backtest protocols.
- Scripts and tests.
- Workflow definitions.
- Manifests, source hashes, run IDs, artifact IDs, and reports.
- Archived branches and historical provenance.

## ChatGPT Library
Folder:
https://chatgpt.com/library/d/6b17249b0d788191b3e3faa7f1d032f7

Use the Library for:
- Canonical handoff, source of truth, continuity log, data workaround register, and depository.
- User-uploaded source files.
- Immutable raw inputs and distribution ledgers.
- Completed result ZIPs, CSVs, JSON manifests, and reports.

The corrected QQQ results ZIP was uploaded to:
`/Investment_Research/QQQ_RSI_RESTORE_POINT_RESULTS_2026-12-07.zip`.

## Mandatory end-of-session update
After every substantive work session:
1. Add a dated entry to `CONTINUITY_LOG.md`.
2. Update `PROJECT_SOURCE_OF_TRUTH.md` if active status/findings changed.
3. Update `PROJECT_HANDOFF_PROMPT_2026-12-07.md` or create a dated new handoff if the state materially changed.
4. Update `DATA_WORKAROUND_REGISTER.md` only when a source, discrepancy, or workaround is added/changed.
5. Update `RESEARCH_DEPOSITORY.md` and `MODEL_REGISTRY_AND_PRESERVATION_RULE.md` when project structure/model status changes.
6. Commit scripts, specs, reports, manifests, and workflow changes to the correct branch.
7. Preserve outputs in GitHub Actions artifacts and Library. Record exact paths, file IDs, versions, byte sizes, SHA-256, run IDs, artifact IDs, and commit SHAs.
8. Verify the GitHub commit and branch head after writing.
9. Verify Library upload/overwrite success and final path/version.
10. Do not claim a Library document was updated if only GitHub was updated, or vice versa.

Use optimistic concurrency when replacing shared Library files: fetch the current Library file/version, materialize the actual current bytes if needed, update the file, then upload with the canonical library file ID and expected current version. Do not overwrite a shared file without version checking. Keep duplicate snapshots when provenance differs.

Never rely on model memory or chat history as the sole source of project state.

# 14. CURRENT LIMITATIONS AND OPEN VALIDATION ITEMS

- Active Candidate A and the QQQ challenger use the adjusted-open approximation `adjusted_open = raw_open * adjusted_close / raw_close`, not a fully reconciled explicit distribution cashflow ledger.
- The separate `three_asset_monthly_explicit.py` engine was validated for a different SPY/XLU/BIL study; it is not automatically valid for active A's IEF/XLP defensive sleeve.
- SPY buy-and-hold result in the original package is 0-bps while active A is 5-bps; disclose cost mismatch.
- The corrected QQQ paired run reproduces the Candidate A baseline exactly under the same proxy engine and aligned dates, but this does not remove the proxy limitation.
- The QQQ Restore Point raises growth but worsens drawdown, volatility, Sharpe, and turnover. No adoption decision has been made.
- The prior CNN benchmark row was withdrawn after a compounding error; corrected artifact was not confirmed.
- Historical point-in-time membership has era-specific provenance caveats; not relevant to current Candidate A unless future work explicitly uses constituent data.
- Preserve all issuer distribution conflicts and source-specific corporate-action exceptions.
- No claim of final production readiness, live-trading validation, or fully reconciled cashflow accounting is warranted.

# 15. NEXT-SESSION OPERATING PROCEDURE

When the user gives the next instruction:
1. Identify exactly what dimension they want tested or examined.
2. Re-read the current canonical docs and inspect current branch/workflow/artifact state.
3. Search Library for the exact input/report/script first. Do not ask for a file already present.
4. State the proposed isolated test definition briefly before execution if any ambiguity materially affects the calculation.
5. Keep frozen Candidate A untouched.
6. Use the canonical data path and successful GitHub Actions/DuckDB workaround; do not repeat failed local Parquet setup.
7. Complete the full data completeness, corporate-action, execution, accounting, and benchmark checks relevant to the test.
8. Run unchanged Candidate A and challenger on identical data/calendar/cost assumptions.
9. Inspect the actual output artifact, confirm the paired baseline, verify key rows, and record hashes.
10. Analyze the requested question only; do not add broad unrelated research.
11. Clearly distinguish measured result from hypothesis or interpretation.
12. Preserve findings and update both GitHub and Library.

If a material issue is discovered, stop and correct it before presenting performance numbers. Preserve discarded attempts as SUPERSEDED with an explanation; never mix their outputs with corrected results.

**Standing instruction:** Be direct, rigorous, transparent, and conservative about claims. Do not make the user repeat known facts. Do not broaden scope. Do not change the active model without explicit authorization.

## Addendum — 2026-12-08 Challenger 4 absolute trend filter result

- User authorized one controlled test of a 10-month absolute trend filter as a replacement switching gate. This was **not** layered on Candidate A.
- Challenger 4 rule: at completed month-end, SPY and QQQ each qualify if adjusted close is strictly above its own 10-month SMA. Neither qualifies -> 75% IEF / 25% XLP; only SPY qualifies -> 100% SPY; only QQQ qualifies -> 100% QQQ; both qualify -> if QQQ 14-month monthly Wilder RSI > SPY RSI, hold 50% QQQ / 50% SPY, otherwise 100% SPY. Execute next common XNYS session open.
- Run 48083613241 succeeded; artifact 16178845638, ZIP SHA-256 c367888683616cf0cfa85d26041ba2dbee1fc9f1c316f414d422a9971a23bb14. Script commit 8fc21bef8ccf0971ef397ae1e1bd1834634adcaa; workflow commit 71d20c7192fa06c07406f8c34a944d763e59ec40.
- 5,012 sessions 2007-01-03–2026-12-03; 5 bps per traded side; $100,000 start; five tickers passed exact XNYS calendar and data checks. Candidate A paired control reproduced.
- Results: A $886,913.76 / 11.5825% CAGR / -17.3093% max DD / 12.2837% vol / Sharpe 0.9553. Challenger 1 100% QQQ $1,024,723.30 / 12.3947% / -19.0680% / 14.1878% / 0.8961. Challenger 2 25% QQQ $924,614.77 / 11.8160% / -16.5447% / 12.5833% / 0.9522. Challenger 3 50% QQQ $960,378.61 / 12.0293% / -17.1934% / 13.0086% / 0.9399. Challenger 4 $484,391.55 / 8.2445% / -30.7095% / 15.7734% / 0.5823.
- Challenger 4 average defensive weight was only 17.14%, versus 37.51% in A; turnover 97, allocation changes 63. It was worse in 6/11 correction windows, better in 2, unchanged in 3; GFC -23.17%, COVID -27.95%, 2022 -27.80%.
- Decision: reject this exact replacement-gate implementation. It is not evidence against every possible trend filter, but do not imply that a filter layered over Candidate A has been tested. Candidate A and prior challengers remain unchanged.
- Caveat: adjusted-open proxy (raw open × adjusted close / raw close), not explicit distribution cashflow accounting. Full report: research/CHALLENGER_4_ABSOLUTE_TREND_FILTER_REPORT_2026-12-08.md.


# Current continuation addendum — 2026-12-08

## Current authoritative state

- Leading Candidate A remains frozen: month-end SPY/XLU adjusted-close ratio versus 10 completed months earlier; strictly higher = 100% SPY, equal/lower = 75% IEF / 25% XLP; next common XNYS session open.
- User approved the common exit-overlay testing framework: supplemental signals may force the defensive sleeve only when Candidate A is risk-on; supplemental signals cannot reenter; remain defensive until Candidate A itself generates a defensive month; a later Candidate A risk-on signal reenters. This is a testing protocol only, not a live model change.
- Apply 5 bps per traded side, $100,000 starting capital, completed-period signals, next common XNYS open, matched baseline and challenger, one theory at a time.
- Theory 1 (negative one-month SPY/XLU relative momentum as exit-only overlay) has now been tested on the actual portfolio. It is **EXCLUDED in the tested form**. Control reproduced $886,913.76. Overlay ended $370,002.36; CAGR 6.79% versus 11.58%; max DD -17.12% versus -17.31%; vol 8.20% versus 12.28%; Sharpe 0.844 versus 0.955. It fired 13 exits and remained latched for 100 monthly decisions while Candidate A was risk-on; defensive sessions rose from 1,880 to 4,233. This is a major wealth/CAGR sacrifice for only 0.18 pp max-DD improvement.
- Do not reopen Theory 1, optimize alternate thresholds, or invent a new reentry rule without user authorization. The initial event study's provisional include recommendation is superseded by the portfolio backtest.
- Caveat: test uses matched adjusted-open proxy accounting, not explicit issuer-distribution cashflow accounting. Control exactly reproduces prior proxy result. Keep this caveat visible.

## Reproducibility

- Report: research/SHORT_TERM_RELATIVE_MOMENTUM_EXIT_OVERLAY_REPORT_2026-12-08.md
- Script: research/short_term_relative_momentum_exit_overlay.py
- Script commit: 6e08bb7fa2e4f17027019a143d50b7ab260f939e
- Workflow: .github/workflows/short-term-relative-momentum-exit-overlay.yml
- Workflow commit: 1de5d8bd7c93debc586304ca28d7194d8f826f9c
- Run: 48103612368
- Artifact: 16188195515, ZIP SHA-256 30022de26c91ffe773aaf1eed9afa71f82be8cc8d12c7042aaf32fe0b8e3bb3e, 238,784 bytes, expires 2027-03-08.
- Library report and ZIP plus summary, daily equity, event-window, and monthly-decision CSVs are under /Investment_Research/.

## Next step

Await the user's confirmation to mark Theory 1 excluded and proceed to Theory 2: market-breadth deterioration. Use the standardized exit-overlay framework and inspect existing point-in-time breadth datasets and their known quality issues before any retrieval. Do not begin Theory 2 until approved.


# Theory 2 continuation addendum — 2026-12-08

- Theory 1 short-term relative momentum is archived as excluded. Preserve its report/artifact; do not reopen without explicit instruction.
- Theory 2 market breadth is now tested and excluded in its current form. Current point-in-time breadth was rebuilt from the current canonical price snapshot (prices SHA-256 2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d; membership SHA-256 bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa; breadth CSV SHA-256 fb451988f0b1784f2ff5f1741d31c02903ec600b8fe2f8cd930fda7af5930d1e).
- Breadth quality: 5,012 sessions 2007-01-03–2026-12-03, point-in-time membership, 50d/200d flags passed all dates; minimum coverage 98.80%/98.41%. Volume coverage 84.14%, so volume features excluded.
- Event study: 200d breadth level AUC .671, p=.018; below 50% before 5/14 exits and 10/124 controls; precision 33.3%, recall 35.7%, FPR 8.1%, Fisher p=.00857. 50d level, four-week changes and washout/rebound were weak. Multiple-comparison caveat.
- Portfolio overlay: prior month-end % above 200d <50%; exit-only and latched until Candidate A defensive. Control $886,913.76 reproduced. Overlay $416,527.90; CAGR 7.4272%; max DD -17.3093% (no improvement); vol 10.1216%; Sharpe .7597; 3,041 defensive sessions. Reduced ending wealth by $470,385.86 (53.04%) with no max drawdown benefit. Exclude; no threshold variants or new reentry rules.
- Report: research/BREADTH_200D_EXIT_OVERLAY_REPORT_2026-12-08.md. Script: research/breadth_200d_exit_overlay.py. Run 48106082874; artifact 16189120206; SHA-256 06d8c94e6759b1b06dbd16338fcc7e4c26b2b0e4d6a1b5057a5c31b7fc77daf9.
- Next theory in the user's approved sequence: volatility expansion. Primary predeclared trigger is weekly VIX 3-week increase >25%, only when weekly VIX close >=18. Diagnostics: weekly VIX level, 20-week SMA expansion, and acute spike (weekly VIX >=30 in prior 8 weeks or >=50% above 20-week SMA). Cross-check official CBOE daily VIX with FRED VIXCLS. Do not optimize thresholds.


# Theory 3 continuation addendum — 2026-12-08

- Theory 3 (weekly VIX expansion) is **EXCLUDED in tested form**. Candidate A remains frozen.
- CBOE VIX daily and FRED VIXCLS matched exactly over 9,332 overlapping observations (max abs diff 0.0); no missing VIX on 5,012 XNYS sessions in 2007-01-03–2026-12-03. 34 CBOE non-SPY dates after 2005 warmup were filtered using SPY session calendar.
- Primary trigger: weekly VIX 3-week percent increase >25%, only when weekly VIX close >=18. Event study: VIX close AUC .510/p=.455; 3-week change .470/p=.644; % above 20w SMA .590/p=.136. Primary trigger preceded 2/14 exits and 13/124 controls (precision 13.3%, recall 14.3%, FPR 10.5%, p=.467). Acute spike 4/14 vs20/124 controls (p=.207).
- Matched portfolio: control $886,913.76 reproduced; overlay $429,659.47; CAGR 7.5948%; max DD -17.3093% (no improvement); vol 10.2671%; Sharpe .7656; defensive sessions 3,018; five exits; 50 latched months. Lost $457,254.28 (51.56%) ending wealth. Exclude; no tuning.
- Report research/VIX_EXPANSION_EXIT_OVERLAY_REPORT_2026-12-08.md; script research/volatility_expansion_exit_overlay.py; run 48108330552; artifact 16189036801; SHA-256 631a0f7cbe9641fe5b88c213b266097fcb4fd21f715bb8f882a17a6ccf1a517a.
- Next theory: relative-strength slope, using RSP/SPY adjusted-close ratio and 20-/60-trading-session changes. Rising indicates equal-weight leadership broadening; falling indicates narrowing/concentration; stabilization means deterioration may be stopping but broadening is not yet confirmed. No precise threshold/trading rule was previously specified. Run event study only first; compare descriptively to 50d/200d breadth for redundancy. Do not invent an automatic portfolio trigger.


# Theory 4 continuation addendum — 2026-12-08

- Theory 4 RSP/SPY relative-strength slope is **EXCLUDED as an automatic exit/reentry signal**. No portfolio overlay run; Candidate A unchanged.
- Definition: RSP adjusted-close / SPY adjusted-close ratio; 20- and 60-XNYS-session percentage changes, measured at prior completed month-end M-1.
- Event results: 20d exit AUC .537/p=.325, 60d exit AUC .516/p=.426. Persistent deterioration (both negative) 8/14 exits vs42/124 controls (precision16%, recall57%, FPR34%, Fisher p=.0793). Persistent improvement/stabilization weak. Seven tests; none meet Bonferroni .00714.
- Moderate correlation with breadth: 20d vs50d breadth rho .344; 60d vs200d breadth rho .287. Not independent.
- Report research/RSP_SPY_RELATIVE_STRENGTH_SLOPE_EVENT_STUDY_2026-12-08.md; script research/relative_strength_slope_event_study.py; run48109432941; artifact16190955065; SHA-256 c1c322e56a49d57d2eff50ea6d88bdac54f957a8a78cdace7bead726f5f83abe.
- Next theory: weekly SPY 14-period RSI persistence/rollover. Previously discussed exploratory patterns: (A) RSI >65 for 3 consecutive weeks then 2 consecutive weekly declines; (B) RSI reaches 65 then falls >=10 points from preceding 8-week high; (C) RSI >60 for 3 weeks then crosses below 50. Reentry diagnostic only: RSI crosses above 40 from below and is rising. These are exploratory, not approved rules. Run event study first; no threshold optimization or portfolio overlay unless evidence is compelling and user authorizes.


# Theory 5 continuation addendum — 2026-12-08

- Weekly SPY RSI persistence/rollover is **EXCLUDED as an automatic exit/reentry signal**. Candidate A unchanged; no portfolio overlay.
- Tested 14-week Wilder RSI on weekly SPY adjusted closes, actual last SPY session of week; features measured at latest weekly close on/before prior completed month-end M-1.
- Continuous RSI level exit AUC .416/p=.849; RSI 2-week change exit AUC .577/p=.827. Pattern A (>65 for 3 weeks then 2 declines) 0/14 exits vs7/124 controls; Pattern B (10-point fall from prior 8-week high after >=65) 2/14 vs24/124 (precision7.7%, recall14.3%, FPR19.35%, p=.787); Pattern C (>60 for 3 weeks then <50) 0/14 vs0/124; reentry cross above40 1/15 vs5/75. Eight comparisons; no meaningful evidence.
- Report research/WEEKLY_SPY_RSI_PERSISTENCE_ROLLOVER_EVENT_STUDY_2026-12-08.md; script research/weekly_rsi_persistence_rollover_event_study.py; run48110235642; artifact16188533702; SHA-256565ef147cd176718fc577bd44bc46195c9fda0459638fd4eb12421eb24d59388.
- Next theory: weekly SPY MACD histogram. Use completed weekly observations based on actual last SPY session of week. Histogram = MACD line minus signal line; bearish zero-cross from >=0 to <0; bullish zero-cross from <=0 to >0. 12,26,9 was a prior backtester default/reference, not an explicitly adopted user rule; label it as an assumption. Event study first; no portfolio overlay unless evidence is compelling.


# Theory 6 continuation addendum — 2026-12-08

- Weekly SPY MACD histogram zero-cross event study is **EXCLUDED as an automatic exit/reentry signal**. Candidate A remains frozen.
- Used weekly SPY adjusted close, EMA12-EMA26 MACD line, EMA9 signal, histogram line-signal. 12,26,9 was prior backtester default/reference, not an explicit user rule. Weekly bars use actual last SPY session of week; features at prior completed month-end M-1.
- Results: histogram level exit AUC .584/p=.154; 2-week change .468/p=.655; bearish zero-cross before 0/14 exits vs5/124 controls; bullish zero-cross before 1/15 entries vs2/75 controls; histogram below zero before 8/14 exits vs51/124 controls (FPR41.1%, p=.194). No evidence; no portfolio overlay or parameter variants.
- Report research/WEEKLY_SPY_MACD_HISTOGRAM_EVENT_STUDY_2026-12-08.md; script research/weekly_macd_histogram_event_study.py; run48110827617; artifact16191420223; SHA-256512cbeee3a457890bcb053bf1d65e7949a94eeef2e7949be6b0a91afc2131ea9.
- **The pre-agreed six-theory sequence is complete**: short-term relative momentum, breadth, VIX expansion, RSP/SPY relative-strength slope, weekly RSI persistence/rollover, weekly MACD histogram. All six were excluded in the tested forms. Do not introduce further indicators or broaden scope without explicit user direction.
