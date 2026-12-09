# COMPLETE PROJECT HANDOFF — S&P 500 ALLOCATION RESEARCH
**As of:** December 9, 2026  
**Purpose:** Self-contained restart prompt. Preserve prior work, solved data paths, source conflicts, files, branches, tests, and current signals.  
**Canonical Library folder:** `/Investment_Research/`  
**GitHub fork:** https://github.com/kschuyler64-web/sp500-data  
**Upstream data repository:** https://github.com/Johnbrick123/sp500-data  
**Latest active research branch observed:** `research/bpbci-mprham-2026-12-09`  
**Latest verified branch head observed:** `394f6989c5edb8711e641623c929965cc139871a`

---

# 0. FIRST INSTRUCTIONS TO THE NEXT CHAT

You are continuing an established quantitative investment research project. Do not restart discovery, repeat solved data workarounds, ask for files already shared, silently change model rules, or mix historical strategies with the active model.

**Current immediate task completed in this handoff:** run the latest available completed-month signals for (1) frozen Leading Candidate A and (2) Candidate A with its existing 100% QQQ RSI leadership overlay. Latest complete monthly observation is **November 30, 2026**, because the available daily price file ends December 3, 2026; December is partial and must not be used as a monthly signal.

**Current signal result:** Candidate A is risk-on; QQQ does not lead SPY on 14-month monthly Wilder RSI. Therefore both variants currently call for **100% SPY**. The November 30 signal was executable at the next common session open, December 1, 2026. As of the latest supplied price data (December 3), the latest model allocation state remains 100% SPY. This is a model signal, not a recommendation to trade.

Before future work:
1. Search the ChatGPT Library for this handoff, source-of-truth, data workaround register, continuity log, backtest protocol, research depository, model registry, prior user handoffs, and exact experiment artifacts.
2. Search `/Investment_Research/`, `/Research/`, `/Research/Artifacts/`, `/Research_Artifacts_2026-12-07/`, and Library root as needed. Search by topic and exact filename. Preserve duplicates/snapshots; verify file IDs, versions, paths, sizes, and hashes.
3. Inspect GitHub fork branches and latest commit before modifying anything. Do not merge unrelated branches into `main`, force-push, delete branches, or overwrite source snapshots.
4. Use the exact user-authorized scope. A “continue” means advance the most recent authorized work, not start a new research arm.
5. Label evidence: CONFIRMED, CALCULATED, REPORTED, PROXY, PENDING, BLOCKED, CONFLICTING, SUPERSEDED, ARCHIVED.
6. Do not claim a calculation, artifact, upload, GitHub commit, or workflow is verified unless its actual output and status have been inspected.
7. At every substantive session's end, update the Library records and GitHub versioned records. Record hashes, run IDs, artifact IDs, branch, commit SHA, paths, and exact caveats.

The user's objective:
> Build a model that intelligently reduces investment risks in a measured and reasonable way, restores investment risk when warranted, considers reduced trading costs, and potentially beats buy and hold.

User's research principle:
> Don't demand perfect evidence before buying something. Demand progressively stronger evidence before buying everything.

This is not permission to relax validation or overfit.

# 1. ACTIVE MODEL REGISTRY — AUTHORITATIVE DEFINITIONS

## 1.1 Leading Candidate A — frozen control

This is the only active baseline named Leading Candidate A. It is **not** any older weekly SPY/BIL, SPY/IEF, or staged exit model.

- At each completed calendar month-end calculate `SPY adjusted close / XLU adjusted close`.
- Compare the current ratio with the ratio 10 completed calendar months earlier.
- If current ratio is strictly greater: allocate 100% SPY.
- If equal or lower: allocate 75% IEF / 25% XLP.
- Signal only after the calendar month is complete.
- Execute changes at the next common XNYS trading-session open.
- Rebalance on state transitions; preserve the original engine's allocation-change logic.
- Standard transaction cost: 5 bps per traded side.
- Standard initial capital: $100,000.

Do not change the adjusted-close ratio, monthly frequency, 10-month lookback, allocations, assets, execution timing, or cost convention without explicit user authorization. No CNN, GDELT, breadth, VIX, rates, regime labels, or additional indicators belong in the frozen baseline.

## 1.2 Candidate A + 100% QQQ RSI overlay — separate challenger, not adopted

- Candidate A remains the regime gate and defensive allocation authority.
- Only when Candidate A is risk-on, calculate 14-month monthly Wilder RSI for QQQ and SPY.
- If QQQ RSI is strictly greater than SPY RSI, hold 100% QQQ.
- Otherwise hold 100% SPY.
- When Candidate A is defensive, always hold 75% IEF / 25% XLP; QQQ overlay is inactive.
- Use completed monthly observations and execute at the next common XNYS session open.
- Same $100,000, 5 bps per traded side, same date/calendar/accounting basis as Candidate A.
- This 100% QQQ version is the user's preferred higher-growth challenger, but has not replaced Candidate A.

## 1.3 Fast reentry + whipsaw experiment — isolated challenger only

The user authorized testing the fast-reentry theory with the correct Candidate A constituents. Do not modify either frozen control.

- Normal Candidate A risk-on: 100% SPY.
- Normal Candidate A risk-off: 75% IEF / 25% XLP.
- Early entry: 50% SPY / 37.5% IEF / 12.5% XLP.
- Failed early entry returns to 75% IEF / 25% XLP.
- Normal monthly Candidate A risk-on confirmation restores the relevant normal risk-on allocation.
- In Candidate A + QQQ arm, early entry is still SPY-only. No early QQQ purchase. Existing QQQ RSI overlay may switch SPY to QQQ only after normal Candidate A risk-on is independently confirmed.

Triggers tested separately:
1. SPY completed daily close at least 3% above the running low during the current defensive phase.
2. SPY completed daily close crossing above its trailing 5-session SMA from at/below.

Reversal variants:
- None.
- Exact-fill reversal: completed close below actual next-session entry open triggers return to 0% SPY at next eligible open.
- 1% buffer reversal: completed close below 99% of actual entry open triggers return to 0% SPY at next eligible open.

Monday gap-up suspension, for Friday-close reversal signals only:
- If following Monday opens above Friday close, suspend that Friday sell/reversal; do not execute Monday.
- A subsequent completed daily close must independently re-trigger the same reversal condition; fresh signal executes next eligible open.
- If Monday opens equal to or below Friday close, execute at Monday open.
- Suspended signals do not automatically reactivate.
- This is not a general gap-up exception.

Rearming:
- After a failed 3% entry, require a fresh lower close to establish a new running low before another +3% trigger.
- After a failed SMA entry, require a fresh SMA reclaim cross.
- A normal monthly Candidate A risk-on state overrides early reentry and restores the normal allocation.

The experiment is exploratory and not adopted. The first continuous test is in Section 5.

# 2. LATEST CURRENT SIGNALS — CALCULATED FROM AVAILABLE SNAPSHOT

**Input:** `/Investment_Research/five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv` (materialized for calculation as `/mnt/data/fast_reentry_inputs/five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv`). It contains daily OHLCV, adjusted close, dividends, splits, and source fields for SPY, XLU, QQQ, IEF, XLP. Latest daily date: 2026-12-03.

Important month-end rule: December 2026 is incomplete in this snapshot. The latest valid signal month is **November 30, 2026**, not the partial December observation. November's signal execution date is December 1, 2026.

### Candidate A signal
- November 30, 2026 SPY adjusted close: 732.919983 (source file precision).
- November 30, 2026 XLU adjusted close: 43.560001.
- SPY/XLU ratio: **16.8255270846**.
- Ten completed months earlier (January 31, 2026) ratio: **16.2052554574**.
- 10-month ratio change: **+3.82759549%**.
- Strictly positive: **YES — risk-on**.
- Target allocation: **100% SPY, 0% IEF, 0% XLP**.
- Next common session after November 30: **December 1, 2026**.

### QQQ RSI overlay signal
- November 30, 2026 14-month monthly Wilder RSI, SPY: **66.45396167**.
- November 30, 2026 14-month monthly Wilder RSI, QQQ: **57.74996163**.
- QQQ RSI strictly greater than SPY RSI: **NO**.
- Since Candidate A is risk-on but QQQ does not lead, overlay target: **100% SPY**, not QQQ.
- Execution date: **December 1, 2026**.

### Current signal summary

| Model | Candidate A regime | RSI comparison | Current target |
|---|---|---|---|
| Leading Candidate A | Risk-on | Not applicable | **100% SPY** |
| Candidate A + 100% QQQ overlay | Risk-on | QQQ 57.75 < SPY 66.45 | **100% SPY** |

As-of Dec 3, 2026, both models' most recent executed allocation is 100% SPY, assuming the portfolio followed the December 1 next-session execution. The next signal is at December 31 month-end only after that month is complete; no December partial-month signal is allowed.

Reproduction detail: monthly series was constructed from adjusted closes; month-end rows were restricted to calendar month-ends strictly earlier than the latest available daily date's month. Wilder RSI used a 14-observation arithmetic seed followed by Wilder recursive smoothing. QQQ's RSI series must begin at QQQ's first valid monthly observation (March 31, 1999); do not seed it with pre-inception NaNs.

# 3. HISTORICAL BASELINE RESULTS AND CAVEATS

## 3.1 Leading Candidate A — reported historical result

Original package: `xlu-ratio-momentum-results_2026-12-06.zip`; SHA-256 `c17ba0ba537facd9bd73d2e6c98dd9fddaf7ffa2669252b10df1ee1e270eba37`; GitHub Actions run `47709090615`; artifact `16012188418`.

Period 2007-01-03 to 2026-12-03, 5,012 sessions, $100,000 start, 5 bps per traded side:
- Ending value: **$886,913.76**.
- CAGR: **11.5825%**.
- Maximum drawdown: **-17.3093%**.
- Volatility approximately 12.28%; Sharpe rf=0 approximately 0.955 (metric-version details differ slightly between reports; retain original report precision).
- Turnover 60; allocation changes 30.

At 10 bps: ending $860,662.70; CAGR 11.4143%; max DD -17.3093%. At 0 bps: $913,938.02; CAGR 11.7508%; max DD -17.3093%.

The original package's SPY buy-and-hold comparison is $749,938.50 ending, 10.6465% CAGR, -55.2014% max DD at **0 bps**, so it is not cost-matched to the 5-bps Candidate A. The result uses adjusted-close signals and adjusted-open approximation, not a fully reconciled explicit issuer-distribution cashflow engine. Treat as REPORTED/exploratory, not final live-trading validation.

## 3.2 QQQ 100% RSI leadership challenger

Correct paired run: workflow `47927686642`, artifact `16108861549`, SHA-256 `74f8b4149e0fd8d219b4404f19042b481cf94e478f82268aa492e81633844ee5`; 5,012 identical sessions, 2007-01-03–2026-12-03, 5 bps per side.
- Candidate A: $886,913.76; CAGR 11.5825%; max DD -17.3093%.
- QQQ 100% overlay: **$1,024,723.30**; CAGR **12.3947%**; max DD **-19.0680%**; volatility ~14.19%; Sharpe rf=0 ~0.896.
- Incremental ending wealth +$137,809.54 (+15.54%); CAGR +0.81 percentage points; max DD 1.76 pp deeper; volatility higher; Sharpe lower; turnover 86 vs 60; changes 43 vs 30.
- QQQ held 41.18% of sessions, SPY 21.31%, defensive 37.51%; QQQ led on 98 of 140 valid risk-on month-end observations.
- Growth-enhancing challenger, not established as risk-adjusted improvement. No adoption.

Separate sizing diagnostic (100%, 50%, 25% QQQ) is stored in Library; latest report lists: 100% QQQ $1,024,723.30 / 12.3947% / -19.0680%; 50% QQQ $960,378.61 / 12.0293% / -17.1934%; 25% QQQ $924,614.77 / 11.8160% / -16.5447%. Do not optimize additional QQQ weights on the same sample unless explicitly requested.

# 4. CURRENT FAST REENTRY + WHIPSAW FIRST CONTINUOUS TEST

Report: `FAST_REENTRY_WHIPSAW_CONTINUOUS_FIRST_TEST_2026-12-09.md`. Output package: `fast_reentry_portfolio_package_v1.zip`. The full output includes summary, daily equity paths, trade ledger, script, manifest. Stored in Library `/Investment_Research/` as of Dec 9.

Period 2007-01-03–2026-12-03; 5,012 sessions; $100,000 start; 5 bps per traded side. Same adjusted-open proxy accounting as the QQQ audited control. Both unchanged controls reproduced to sub-cent precision:
- A: $886,913.756623; CAGR 11.58249%; max DD -17.30931%.
- A + QQQ100: $1,024,723.297392; CAGR 12.39466%; max DD -19.06797%.

Best observed challenger in both model arms: +3% from running low, 1% buffer reversal, no Monday suspension:
- Candidate A arm: $1,046,279; CAGR 12.512%; max DD -21.84%; 45 early entries, 32 reversals.
- A + QQQ100 arm: $1,203,419; CAGR 13.306%; max DD -22.94%; 45 early entries, 32 reversals.

Other selected findings:
- +3% running-low trigger was materially stronger than 5-day SMA reclaim. All 5-day SMA configurations trailed their own frozen controls on ending wealth/CAGR.
- No-reversal early-entry versions produced much deeper drawdowns (~-34%) and lower ending wealth than controls.
- Exact-fill stop was inferior to 1% buffer on ending wealth for +3% trigger.
- Monday suspension did not help continuous portfolio results in the +3% / 1% buffer case: A with Monday rule $1,023,087 vs $1,046,279 without; A+QQQ $1,176,744 vs $1,203,419 without. Drawdown also became deeper in A with Monday rule; A+QQQ max DD -23.54% vs -22.94%.
- These gains are higher participation/wealth with worse drawdown; not a demonstrated risk-adjusted improvement.
- Event-window screening earlier used 38 episodes and was not a portfolio test; the later defensive sleeve event test used adjusted close-to-close approximations. Do not treat either as continuous portfolio evidence.

Do not adopt this overlay. Next required work before interpretation/adoption: independently audit the continuous state machine, rearm conditions, actual entry fill stop comparisons, Monday suspension handling, turnover/cost ledger, and event-specific behavior (especially 2008, 2020, 2022). Inspect the full trade ledger and daily paths. The current engine still uses adjusted-open proxy accounting.

# 5. DATA SOURCES AND SUCCESSFUL WORKAROUND PATHS — DO NOT REDISCOVER

## 5.1 Canonical broad-market/ETF Parquet source

Upstream: https://github.com/Johnbrick123/sp500-data  
Fork: https://github.com/kschuyler64-web/sp500-data  
Release asset: https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet  
Fields: `date,ticker,open,high,low,close,volume,adj_close,dividends,stock_splits,source`.

Documented upstream scale: 12,285,625 records, 1,895 tickers, 1,742 historical S&P 500 members; about 3,019 suspended/missing/no-trade constituent-days identified. CRSP comparison reports 99.990% of ~6.94m member-days within 0.5 percentage points. Membership provenance differs by era; 2019 onward reconstructed from Wikipedia change logs. Do not treat all eras equally verified.

**Successful access workaround:** local Parquet reader installation failed because DNS/network restrictions prevented package installation. Do not retry pip installs or ask the user to install software. Use connected GitHub Actions with DuckDB `INSTALL httpfs; LOAD httpfs;` and query the public release Parquet directly. Write CSV/JSON outputs, upload workflow artifact, download/inspect it, preserve ZIP and hashes in Library. This is the proven path.

A current local snapshot also exists in Library: `five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv`, 4,857,148 bytes, five tickers SPY/XLU/QQQ/IEF/XLP, daily OHLCV, adjusted close, dividends, splits, source. Materialized Dec 9 as `/mnt/data/fast_reentry_inputs/five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv`. This is the exact data used for current signals and fast-reentry work; latest date Dec 3, 2026.

## 5.2 SPY and XLU

- Canonical source: upstream Parquet via hosted Actions.
- Audited SPY 8,034 rows (1995-01-03–2026-12-03); XLU 7,030 rows (1998-12-22–2026-12-03), Yahoo source; zero missing expected NYSE sessions, unexpected dates, null/nonpositive prices in audited range.
- Yahoo close already split-adjusted for these series. Do not apply split factors twice.
- `adj_close` arithmetic internally matched `(close + dividends) / prior_close - 1` to floating-point tolerance in audited rows; this confirms internal consistency, not every underlying distribution's external truth.
- XLU source audit records one 2-for-1 split dated 2025-12-05; preserve source basis metadata.
- Input audit run `47834218285`, artifact `16064529445`, SHA-256 `cd243048c006c1945358e428fa2f03408169ea08b1fb1d58827952d1c8c98efe`.

## 5.3 IEF

- Extracted from canonical upstream Parquet via Actions.
- Official iShares/BlackRock distributions reconciled to Yahoo. From 2007-05-30 to 2026-12-03, 235 official events vs 234 Yahoo; Yahoo omitted 2026-12-01 distribution **$0.305785**. Use issuer value, not rounded Yahoo value.
- Audit commit `a734e020cb2e3187b362147eabb27941743dd1a4`; run `47865237543`; artifact `16079068690`.

## 5.4 XLP

- Canonical Parquet/Yahoo daily prices; 7,030 rows, 1998-12-22–2026-12-03; 4,911 expected sessions in aligned portfolio window; no missing bars in audited window.
- State Street official API and official historical workbook each 111 rows; dates and totals match across all 111; ex-dates match Yahoo event dates.
- Conflict: 2009-12-18 SSGA official **$0.171410** vs Yahoo **$0.249**. Use issuer amount and preserve conflict. None of the tested rotation portfolios held XLP that date.
- Commit `fc436261a79c22d6ef757ef68b6e0a167013f0d2`; run `47878229880`; artifact `16084574572`; SHA-256 `294696975b075e8678c6ed40884a548e4963a7d1fefc07dcf16287394053a743`.

## 5.5 BIL — historical only, not current Candidate A

- Yahoo split-adjusted, dividend-excluded OHLC 2007-05-30–2026-12-04, 4,912 rows; common portfolio calendar to 2026-12-03 (4,911 sessions).
- Official SSGA workbook 234 ex-date rows.
- Reverse split 1-for-2 effective 2017-11-30; double pre-split distribution amounts to align to current-share Yahoo price basis.
- SSGA workbook has zero on 2022-03-01 while Yahoo and DivTrkr list $0.022. Reconciled ledger adds $0.022 and flags override; corrected 2022 total $1.235786 across nine payments, consistent with DivTrkr rounded $1.24.
- SSGA records $0.29709 on 2026-12-01, absent from Yahoo dividend action field. Use issuer ledger.
- Marilux reconstructed close within 1.13 bps max absolute error of Yahoo close; open within 6.53 bps. Cross-check only; not equivalent by definition to explicit-cashflow total return.

Known BIL files: `BIL_day_adj_2007-05-30_2026-12-04.csv`, `BIL_official_SSGA_distribution_ledger_2007-2026.csv`, `BIL_distribution_ledger_reconciled_2026-12-07.csv`, `BIL_reconstructed_price_and_explicit_TR_validation_2026-12-07.csv`, `BIL_reconstruction_validation_manifest_2026-12-07.json`.

## 5.6 Other already-discovered sources

- Marilux daily ETF pages (cross-check only unless adjustment convention reconciled): https://marilux.dev/en/data/SPY/ ; `/XLU/` ; `/BIL/`.
- State Street distributions: https://www.ssga.com/us/en/individual/resources/documents/etf-dividend-distributions ; workbook https://www.ssga.com/library-content/products/fund-data/etfs/us/spdr-etf-historical-distributions.xlsx .
- BlackRock/iShares official IEF distribution history.
- FRED DGS10/DGS2: descriptive historical rate attribution only, not active signal.
- CNN Fear & Greed CSV: https://raw.githubusercontent.com/whit3rabbit/fear-greed-data/main/datasets/cnn_fear_greed.csv ; diagnostic only, no adoption.
- GDELT 2.1 archives: https://data.gdeltproject.org/gdeltv2/ and https://data.gdeltproject.org/gdeltv2/masterfilelist.txt ; archived research only.

# 6. SOLVED DATA / ENGINE INCONSISTENCIES — EXACT RULES TO PRESERVE

1. **Parquet local read failure:** DNS/network prevented local reader installation. Work around with GitHub Actions + DuckDB remote Parquet; do not repeat failed local setup.
2. **Yahoo double split adjustment:** Yahoo close already split-adjusted for SPY/XLU; double-adjustment caused severe false returns (example AAPL 56x error/phantom alpha). Inspect `source`; adjust as-traded sources only once.
3. **Yahoo adjusted-close restatement:** Yahoo Adj Close may be restated after distributions. Preserve immutable raw OHLC, dated corporate-action ledger, input snapshot and SHA-256.
4. **Ticker recycling/survivorship:** use point-in-time membership, recycled ticker checks, delisted history, `no_trade_days.csv`, `exit_gaps.csv`; upstream identifies 17 recycled symbols. Never carry today's membership backward. Membership quality differs by era.
5. **Look-ahead sizing bug:** legacy `qbt/engine.py` sized same-day open fills from same-day close NAV. Use next-session open and only information available at execution; align benchmark first investment/valuation dates.
6. **Adjusted-open approximation:** `adjusted_open = raw_open * adjusted_close / raw_close` is only a proxy. On ex-date, previous-close holders own distribution receivable; open buyers do not. Audited max opening-value proxy errors: SPY 3.46 bps, XLU 5.00 bps, BIL 0.16 bps. Preferred exact method: split-adjusted dividend-excluded raw OHLC; credit official distribution to prior-close holders before opening NAV; reinvest at close on non-rebalance days. Never mix proxy and explicit cashflow results silently.
7. **Old monthly engine defects:** `three_asset_monthly.py` trimmed SPY/XLU warm-up to first common BIL date (lost ten valid 10-month signals), conflated signal cutoff and valuation end, could reset nonpositive NAV, and did not prove calendar completeness.
8. **Corrected explicit engine scope limitation:** `three_asset_monthly_explicit.py` preserves pre-BIL warmup, separates `signal_cutoff_month` from `valuation_end_date`, validates expected common sessions, fails on missing prices and nonpositive NAV; first valid signal 2007-04-30, executed 2007-05-30; 236 signals to 2026-11-30; 10 synthetic tests passed. But this engine was built for a separate SPY/XLU/BIL Candidate A/E study, **not validated as canonical for active A's IEF/XLP sleeve**. Do not silently substitute it.
9. **Distribution discrepancies:** BIL reverse split 2017; BIL $0.022 2022-03-01 override; BIL $0.29709 2026-12-01 absent Yahoo; IEF $0.305785 2026-12-01 absent Yahoo; XLP 2009-12-18 SSGA $0.171410 vs Yahoo $0.249. Prefer issuer data and preserve conflicts.
10. **CNN benchmark return composition error:** a benchmark multiplied two simple returns. Correct overnight/intraday compounding is `(1 + overnight_return) * (1 + intraday_return) - 1`. CNN strategy rows were reported unaffected; invalid benchmark row withdrawn; no corrected artifact confirmed. Do not quote invalid benchmark.
11. **GDELT archive parser error:** parser expected 27 columns but read GDELT 1.0 11-column daily compatibility archives and returned zero. These were parser failures, not no data. Correct path was GDELT 2.1 15-minute GKG/document archives; validate official master list MD5, byte size, 27-column schema, timestamp prefix. Historical runs `47919700656`, `47920137502`; current snapshot `47920813521`; matched-time `47920955770` last recorded in progress. GDELT is ARCHIVED at user instruction; do not poll or continue.
12. **QQQ RSI warmup:** calculate Wilder RSI only after removing pre-inception NaNs from each ticker's monthly series. QQQ starts March 1999; do not seed 14-month RSI with NaN rows from 1995.
13. **Partial month leakage:** never use an incomplete month-end bucket as a signal. With daily file through Dec 3, 2026, latest completed month is Nov 30. A `resample('ME').last()` output may contain a partial December 3 bucket labeled Dec 31; explicitly exclude it.
14. **Early reentry state machine:** failed +3% entries need a fresh lower close before rearming; failed SMA entries need a fresh cross; compare close to actual next-session entry open for stops; Monday suspension requires a fresh completed-close re-trigger. Do not reuse stale signals.
15. **Earlier unsupported reconstruction:** a prior claimed $919,773 / 11.7865% / -17.3093% Candidate A reproduction had no reproducible calculation; it is withdrawn. Preliminary independent adjusted-open/close reconstructions ($872,268 / $862,426) also did not reconcile to original artifact and are diagnostics only. Use the original audited artifact and corrected paired reproduction as reported controls; resolve accounting discrepancies before claiming an exact-cashflow baseline.
16. **Earlier first assistant fast-reentry summary error:** one response loosely summarized event-level means and the continuous portfolio. Use the report and CSV in `fast_reentry_portfolio_package_v1.zip` as the authoritative first continuous portfolio test; it shows A + 3%/1% buffer/no Monday = $1,046,279, and A+QQQ100 equivalent = $1,203,419. Do not confuse with episode-only mean returns.

# 7. RESEARCH HISTORY / EXCLUSIONS / MODEL-NAME CONFLICTS

- Older weekly SPY/BIL staged exit/reentry systems (Original V2, V5, E4/S0 and variants) are historical, not current Leading Candidate A.
- Older SPY/IEF timing and SPY 10-month SMA models are historical.
- SPY/XLU/BIL Candidate A–E matrices and other defensive sleeves (BIL, 100% IEF, XLP/IEF variations, XLU, SHY) are historical experiments.
- CNN Fear & Greed filter diagnostic: completed, no adoption; do not resume unless asked.
- GDELT/ChatGPT Sentiment Indicator: archived because it lagged rather than led; do not poll, extend, or integrate.
- Historical breadth, Tides, Cabot, VIX, rates, weekly RSI/MACD, RSP/SPY slope, and other timing research are archived/excluded unless explicitly requested.
- A pre-agreed 6-theory exit overlay sequence (short-term SPY/XLU momentum, breadth, VIX expansion, RSP/SPY slope, weekly RSI, weekly MACD) was completed and each tested version excluded. Do not restart these tests.
- User's broader scope had shifted away from searching for a holy-grail timing indicator toward measured asset allocation shifts. Current active branch is Leading Candidate A research plus user-authorized challenger tests, not a return to generic indicator mining.

# 8. USER-SHARED / DOWNLOADED FILE INVENTORY — SEARCH FIRST

Known inventory, not necessarily exhaustive. Files may exist as duplicate snapshots in Library root, `/Research/`, `/Research/Artifacts/`, `/Research_Artifacts_2026-12-07/`, and `/Investment_Research/`. Never ask for a known file before searching. Preserve duplicate versions and record exact IDs/hashes.

## Canonical project documents
- `PROJECT_SOURCE_OF_TRUTH.md`
- `MASTER_HANDOFF_PROMPT_2026-12-08.md`
- `PROJECT_HANDOFF_PROMPT_2026-12-07.md`
- `RESEARCH_HANDOFF_PROMPT_2026-12-07.md` and legacy version
- `RESEARCH_DEPOSITORY.md`
- `DATA_WORKAROUND_REGISTER.md`
- `CONTINUITY_LOG.md`
- `BACKTEST_PROTOCOL.md`
- `MODEL_REGISTRY_AND_PRESERVATION_RULE.md`
- `HISTORICAL_DATA_PIPELINE_AUDIT_2026-12-04.md`
- `INDICATOR_ROLE_AND_VALIDATION_CHECKPOINT.md`
- `MOMENTUM_FAMILY_DEFINITION_AUDIT.md`
- `EXPLORATORY_SPY_XLU_SHY_SCREEN.md`
- `ENGINE_AUDIT_2026-12-07.md`
- `BPBCI_CONVERSATION_RESTORE_POINT_2026-12-08.md`
- Dec 6–9 addenda, continuity records, reports, and `Pasted text(1).txt` through later numbered handoff/source notes. Dec 7 `Pasted text(7).txt` is user-provided handoff resolving the active model-name conflict.

## Active Candidate A / QQQ files
- `xlu-ratio-momentum-results.zip`
- `xlu-ratio-momentum-results_2026-12-06.zip`
- `QQQ_RSI_RESTORE_POINT_RESULTS_2026-12-07.zip`
- `QQQ_RSI_SIZING_DIAGNOSTIC_REPORT_2026-12-08.md`
- `qqq-rsi-sizing-diagnostic.zip`
- `qqq-rsi-sizing-summary.csv`
- `qqq-rsi-sizing-daily-equity.csv`
- `qqq-rsi-sizing-monthly-signals.csv`
- `qqq-rsi-sizing-event-windows.csv`
- `QQQ_Invesco_official_distributions.csv`, `QQQ_Invesco_distribution_manifest.json`, `QQQ_Invesco_raw_distribution_response.json`, `qqq-invesco-official-distribution-audit.zip`
- `SPY_SSGA_official_distributions.csv`, `SPY_SSGA_distribution_manifest.json`, `SPY_SSGA_raw_distribution_response.json`, `spy-ssga-distribution-schema-probe.zip`

## Fast reentry / whipsaw files (Dec 9)
- `WHIPSAW_REENTRY_SPY_ONLY_EXPERIMENT_SPEC_2026-12-09.md`
- `early_reentry_monday_gapup_event_study_v1.py`
- `early_reentry_monday_gapup_event_results_v1.csv`
- `early_reentry_monday_gapup_summary_v1.csv`
- `early_reentry_monday_gapup_trade_ledger_v1.csv`
- `early_reentry_defensive_portfolio_event_results_v2.csv`
- `early_reentry_defensive_portfolio_summary_v2.csv`
- `FAST_REENTRY_WHIPSAW_CONTINUOUS_FIRST_TEST_2026-12-09.md`
- `fast_reentry_portfolio_package_v1.zip`
- `fast_reentry_portfolio_summary_v1.csv`
- `fast_reentry_portfolio_daily_v1.csv`
- `fast_reentry_portfolio_trade_ledger_v1.csv`
- `run_fast_reentry_portfolio.py`
- `five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv`

## ETF data / distribution packages
- `BIL_day_adj_2007-05-30_2026-12-04.csv`
- `BIL_official_SSGA_distribution_ledger_2007-2026.csv`
- `BIL_distribution_ledger_reconciled_2026-12-07.csv`
- `BIL_reconstructed_price_and_explicit_TR_validation_2026-12-07.csv`
- `BIL_reconstruction_validation_manifest_2026-12-07.json`
- `SPY_XLU_BIL_explicit_cashflow_inputs_2007-05-30_2026-12-03.csv`
- `SPY_XLU_BIL_explicit_cashflow_manifest_2026-12-07.json`
- `IEF_vs_BIL_rotation_research_package_2026-12-07.zip`, report, manifest
- `SIDE_TEST_B_PRELIMINARY_PACKAGE_2026-12-07.zip`, report, XLP research package and results report
- `REGIME_CHANGE_ONLY_EXECUTION_PACKAGE_2026-12-07.zip`, report
- `FROZEN_A_E_EXPLICIT_PACKAGE_2026-12-07.zip` and report (historical different model)

## Older research / user-provided materials
- `FLAWED_PROTOCOL_FULL_XLU_CANDIDATE_MATRIX_2026-12-07.csv`, summary, report, addendum, defensive episode returns/follow-up. Historical flawed protocol; do not treat as validated evidence.
- `AUDITED_HYBRID_AUTOMATIC_REDEPLOYMENT_2026-12-07.zip` and report.
- `SPY_BIL_backtest_run8_results.zip`
- `sp500-breadth-research-run2.zip`, `sp500-breadth-research-run8.zip`, `sp500_breadth_v21.csv`
- `breadth_weekly_jump_quality_audit.csv`, `breadth_jump_crosscheck.csv`
- `asymmetric_turning_point_events.csv`, `asymmetric_continuous_quintiles.csv`, `asymmetric_episode_turning_point_audit.csv`, `asymmetric_signal_event_summary.csv`
- `three_asset_xlu_engine.zip`, `sp500_backtest_stage_v22.zip`
- `prepare_spy_bil_data*.py`, `spy_bil_backtest_harness*.py`, `generate_provisional_signals*.py`, `run_benchmark_controls*.py`, `build_sp500_breadth*.py`, `inspect_uploaded_parquet.py`, `three_asset_monthly_explicit.py`
- `membership_intervals.parquet` and `membership_intervals(1).parquet` (verify Library presence before use)
- User-shared `sentiment.xls` and images `image(1).png` through `image(10).png`, `image(20261207-174137).png`, `image(20261207-183624).png`, `image(20261207-190522).png`, `download.png`. Preserve as historical context; sentiment workbook is not an active A input.

# 9. GITHUB FORK / BRANCHES / WORKFLOW HISTORY

Verified repository: one connected user-owned fork `kschuyler64-web/sp500-data`, upstream parent `Johnbrick123/sp500-data`. These are branches within one fork, **not separate forks**.

Branches observed Dec 9 with heads:
- `cnn-leading-candidate-one` — `9bc67446815430e494a352f0688f8f5a46e619f8`
- `main` — `a2281cefb27102e30d40f2d24c3ab5cdbffc20b0`
- `research/bpbci-mprham-2026-12-09` — `394f6989c5edb8711e641623c929965cc139871a`
- `research/daily-weekly-ratio-timing-2026-12-08` — `e60712b88d8e84371b580ba551cd6abc4a0b3d51`
- `research/frozen-ae-input-validation` — `0d5419837b90d5885a44622db86b2feee9e89392`
- `research/isolated-breadth-v21` — `ea378447455e28725ddd01d9e9b831dec245713d`
- `research/public-sentiment-prototype` — `2f8059701e9fdc317cf91b274375695a9b3beff9`
- `xlu-research-test` — `8b4a486c766da9ddf3b7e6e5df9423ffcce84d5c`

Preserve all branches and commit history. Do not merge to main without explicit reason/authorization. Inspect workflow triggers: `.github/workflows/xlu_ratio_momentum.yml` historically runs a suite of historical/diagnostic jobs and checks out `xlu-research-test`; pushing to main may trigger unnecessary runs. A workflow trigger or success badge is not proof; inspect jobs, logs, artifact contents, hashes.

Important workflow provenance:
- Main SPY/XLU ratio run `47709090615`, artifact `16012188418`.
- SPY/XLU input audit run `47834218285`, artifact `16064529445`.
- IEF input audit run `47865237543`, artifact `16079068690`.
- XLP retrieval/audit run `47878229880`, artifact `16084574572`.
- CNN diagnostic run `47899479198`, artifact `16096117064` (no adoption; persistence historically uncertain).
- QQQ first discarded run `47927170222`, artifact `16106773201` — do not quote.
- QQQ corrected run `47927686642`, artifact `16108861549`.
- GDELT runs `47919700656`, `47920137502`, `47920813521`, `47920955770` — archived; do not poll.
- QQQ sizing diagnostic run `48073029405`, artifact `16173965560`, ZIP SHA-256 `c116d5b11ad01f18412288dd22c02b37d38bdd62709a0c602371d9ca1a303fb2`; initial failed run `48072566012` was JSON serialization only; corrected by commit `6600442d56bb140f41e6b9bdfa26bfe96a858815`.
- Fast reentry continuous portfolio test files are in Library; no verified GitHub commit/run for this Dec 9 package is recorded here. Do not invent one.
- BPBCI/MPRHAM artifacts and the Dec 9 fast-reentry artifacts are Library-preserved; the Dec 8 BPBCI handoff says no GitHub commits for those new artifacts were confirmed at that point. Verify before asserting otherwise.

# 10. PERMANENT REPOSITORY — MANDATORY SESSION PRACTICE

Use a two-part permanent system, not chat memory alone:

**GitHub fork** is the version-controlled source of truth for model definitions, source docs, workaround register, backtest protocol, scripts, tests, workflow definitions, data dictionary, manifests, commit hashes, workflow run IDs, artifact IDs, and reports.

**ChatGPT Library `/Investment_Research/`** is the durable archive for canonical handoff, source-of-truth, continuity log, workaround register, research depository, user-shared raw files, official distribution ledgers, immutable snapshots, and downloadable output packages/reports.

At every substantive session:
1. Update `CONTINUITY_LOG.md` with dated work and next step.
2. Update `PROJECT_SOURCE_OF_TRUTH.md` if active status/findings changed.
3. Update the current handoff or create a dated handoff when state materially changes.
4. Update `DATA_WORKAROUND_REGISTER.md` only when a new source, resolved issue, conflict, or workaround changes.
5. Update `RESEARCH_DEPOSITORY.md` and `MODEL_REGISTRY_AND_PRESERVATION_RULE.md` when project structure/model status changes.
6. Commit scripts/specs/reports/manifests to the correct branch, not automatically main.
7. Preserve outputs in workflow artifacts and Library. Record exact path, Library file ID, version, size, SHA-256, run ID, artifact ID, and commit SHA.
8. Verify commit and branch head after writing; verify Library upload/version/path after upload.
9. Do not say both repositories updated unless both were actually updated.
10. Keep raw evidence immutable; archive or supersede rather than delete.

The Library and GitHub fork should cross-reference one another. Do not rely on conversation history, remembered snippets, or stale handoff alone. Re-open canonical records before each new test.

# 11. CURRENT OPEN QUESTIONS / NEXT STEPS

1. Audit the Dec 9 fast-reentry continuous state machine and trade ledger before interpreting or adopting any fast-reentry result. Verify actual fill basis, rearming, stop behavior, Monday suspension, state resets, transaction costs, and all daily weights. Focus on 2008, 2020, and 2022 sequences.
2. Resolve the adjusted-open proxy limitation for active Candidate A's IEF/XLP sleeve. The explicit cashflow engine already built for SPY/XLU/BIL is not yet validated for active A; adapt only with a dedicated test suite and paired reconciliation. Keep proxy and explicit cashflow results separate.
3. Maintain Candidate A and A+QQQ100 as unchanged controls. The latest signal on 2026-11-30 is risk-on 100% SPY for both; QQQ RSI does not lead.
4. Do not resume CNN, GDELT, breadth, VIX, weekly RSI/MACD, RSP/SPY, or other excluded tests unless the user specifically authorizes them.
5. Do not expand QQQ sizing weights or optimize fast-reentry thresholds on the same historical sample. Avoid hindsight selection.
6. If newer daily data arrive, recalculate signals only after a full calendar month closes; do not use partial month bars.
7. Report every new result against unchanged controls with identical dates, inputs, cost convention, and accounting. Distinguish proxy from explicit total-return accounting.

# 12. REPORTING / VALIDATION STANDARD

For each result state whether source was discovered, retrieved, parsed, validated, calculated, independently checked, artifact-inspected, and persisted. Preserve:
- Data source URL and exact snapshot/file ID/version/hash.
- Per-ticker row counts, first/last dates, expected calendar checks, missing/extra dates, duplicates, null/nonpositive values.
- Corporate-action/distribution ledger provenance and unresolved conflicts.
- Signal definitions, warmup, signal cutoffs, execution date/price, and all allocations.
- Transaction-cost formula, turnover, benchmark alignment, and return accounting.
- Script path, tests, commit SHA, workflow run, artifact ID, ZIP hash, output hashes.
- Daily equity, allocation path, trade ledger, summary metrics, and event windows.

A successful workflow is not proof of valid calculations; a valid calculation is not proof of complete inputs; an exploratory backtest is not live-trading validation. Do not silently fill missing prices, distributions, or memberships. No result from the “Flawed testing protocol” may be represented as valid evidence; preserve it as explicitly flawed historical work.

**Standing instruction:** Preserve the user's settled rules, do not make them repeat known details, do not restart solved data retrieval, do not invent results or provenance, and update the permanent repository every substantive session.