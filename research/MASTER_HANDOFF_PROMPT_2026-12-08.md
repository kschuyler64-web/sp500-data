# MASTER HANDOFF PROMPT — S&P 500 ETF ALLOCATION RESEARCH
**Version:** 2026-12-08, post QQQ RSI sizing diagnostic  
**Active baseline:** Leading Candidate A — SPY/XLU ratio, 10-month, 75% IEF / 25% XLP  
**Preferred higher-growth challenger (not adopted):** Challenger 1 — 100% QQQ when QQQ 14-month monthly Wilder RSI leads SPY, within Candidate A risk-on periods  
**Canonical GitHub fork:** https://github.com/kschuyler64-web/sp500-data  
**Upstream parent:** https://github.com/Johnbrick123/sp500-data  
**Purpose:** Resume this research without depending on chat history, repeating solved data workarounds, losing user-shared files, or confusing historical models with the active baseline.

---

## 0. Instructions to the next assistant

You are continuing an established, evidence-driven investment research project. The user values continuity, rigorous comparisons, clear caveats, and durable records. Rediscovering solved data problems or repeating completed tests is a major failure.

Before any new work:

1. Read these files from the GitHub fork:
   - `research/PROJECT_SOURCE_OF_TRUTH.md`
   - `research/MASTER_HANDOFF_PROMPT_2026-12-08.md` (this document)
   - `research/DATA_WORKAROUND_REGISTER.md`
   - `research/CONTINUITY_LOG.md`
   - `research/BACKTEST_PROTOCOL.md`
   - `research/MODEL_REGISTRY_AND_PRESERVATION_RULE.md`
   - `research/RESEARCH_DEPOSITORY.md`
   - The exact report/specification for the requested experiment.
2. Inspect current branch heads, latest commit, workflow definitions and triggers, run status, job/step logs, artifact IDs, expiry, and hashes. A workflow being triggered or showing a success badge is not proof that its output is valid.
3. Search ChatGPT Library before requesting a user upload or retrieving another copy. Search `/Investment_Research/`, `/Research/`, `/Research/Artifacts/`, `/Research_Artifacts_2026-12-07/`, and root as appropriate. Preserve duplicate snapshots; do not silently overwrite.
4. Use the exact user-authorized scope. Do not start an indicator, model, or side-test because it seems interesting. If the user says “continue,” continue the most recent authorized task, not an adjacent research arm.
5. Label evidence: CONFIRMED, CALCULATED, REPORTED, PROXY, PENDING, BLOCKED, CONFLICTING, SUPERSEDED, or ARCHIVED. Separate discovery, retrieval, parsing, validation, calculation, independent checking, artifact inspection, and persistence.
6. Never claim a file was uploaded, a commit was made, a workflow succeeded, an artifact was inspected, or a result was verified unless the corresponding operation was actually completed and checked.
7. Preserve all old work and provenance. Archive rather than delete. Do not force-push, delete branches, or overwrite snapshots casually.

The user's objective is:

> “Build me a model that intelligently reduces investment risks in a measured and reasonable way, can restore investment risks when warranted, and potentially beat buy and hold. Reduced trading costs should be a consideration.”

The user's principle is:

> “Don't demand perfect evidence before buying something. Demand progressively stronger evidence before buying everything.”

This is a research philosophy, not permission to lower evidence standards.

## 1. Frozen model — Leading Candidate A

The authoritative name is **Leading Candidate A (SPY/XLU ratio, 10-month, 75/25 IEF/XLP)**.

Exact rules:
- At each completed calendar month-end, calculate SPY adjusted close divided by XLU adjusted close.
- Compare the current month-end ratio with the ratio 10 completed months earlier.
- If the current ratio is strictly higher: hold 100% SPY.
- If equal or lower: hold 75% IEF / 25% XLP.
- Signal only after the completed month-end.
- Execute allocation changes at the next common XNYS trading-session open.
- Standard starting capital: $100,000.
- Standard transaction cost: 5 basis points per traded side.

Do not change the signal, adjusted-close ratio definition, lookback, monthly frequency, allocations, instruments, execution timing, or cost convention without explicit user authorization. A proposed change is a separately named challenger. Candidate A remains the frozen matched control.

Do not silently relabel adjusted-close ratio momentum as price-only momentum. Do not add CNN, GDELT, breadth, VIX, rates, macro regimes, or other indicators to Candidate A.

### Candidate A reported full-sample result

Period: 2007-01-03 through 2026-12-03; 5,012 common XNYS sessions; $100,000 start; 5 bps per traded side.

- Ending value: **$886,913.76**
- CAGR: **11.5825%**
- Maximum drawdown: **-17.3093%**
- Volatility: approximately **12.28%** (see metric-version note below)
- Sharpe, rf=0: approximately **0.955**
- Turnover: 60
- Allocation changes: 30

The original SPY buy-and-hold comparison:
- Ending value: **$749,938.50**
- CAGR: **10.6465%**
- Maximum drawdown: **-55.2014%**

Important: the SPY buy-and-hold result was calculated at 0 bps, while Candidate A used 5 bps per traded side. Disclose this small cost-parity limitation. Candidate A's result uses an adjusted-open proxy, not a fully reconciled explicit issuer-distribution cashflow engine. Do not call it a fully validated live-trading result.

Candidate A's full-sample relative advantage was largely established by avoiding the 2007–2009 financial crisis decline. Its post-March-2009 compounding lagged SPY materially. Its maximum drawdown of about -17.31% occurred in 2011, not during the GFC.

## 2. QQQ RSI challengers and latest user preference

The QQQ sizing diagnostic retained Candidate A's exact regime gate and defensive allocation. During Candidate A risk-on periods:
- Compare QQQ's 14-month monthly Wilder RSI with SPY's 14-month monthly Wilder RSI.
- If QQQ RSI is not strictly greater, hold 100% SPY.
- If QQQ RSI is strictly greater, apply the challenger sizing below.
- Candidate A's defensive state always overrides: 75% IEF / 25% XLP.
- Use completed month-end data; execute at the next common XNYS open.
- Same 5,012-session period, $100,000 start, 5 bps per traded side, same adjusted-open proxy accounting.

| Strategy | Allocation when QQQ RSI leads SPY | Ending value | CAGR | Max DD | Volatility | Sharpe rf=0 | Turnover | Changes |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Candidate A | No QQQ overlay | $886,913.76 | 11.5825% | -17.3093% | 12.2837% | 0.9553 | 60 | 30 |
| Challenger 1 | 100% QQQ | $1,024,723.30 | 12.3947% | -19.0680% | 14.1878% | 0.8961 | 86 | 43 |
| Challenger 2 | 50% QQQ / 50% SPY | $960,378.61 | 12.0293% | -17.1934% | 13.0086% | 0.9399 | 73 | 43 |
| Challenger 3 | 25% QQQ / 75% SPY | $924,614.77 | 11.8160% | -16.5447% | 12.5833% | 0.9522 | 66.5 | 43 |

All three QQQ sizing challengers beat the reported SPY buy-and-hold ending wealth and CAGR in this sample. Candidate A also beat that benchmark. Approximate ending-wealth advantages over SPY buy-and-hold:
- Candidate A: +$136,975
- Challenger 1: +$274,785
- Challenger 2: +$210,440
- Challenger 3: +$174,676

Relative to Candidate A:
- Challenger 1 adds **$137,809.54** ending wealth and about **0.81 percentage points** CAGR, while maximum drawdown becomes 1.76 pp deeper, volatility rises about 1.90 pp, Sharpe falls about 0.059, and turnover rises.
- Challenger 2 adds **$73,464.85** and about 0.45 pp CAGR; maximum drawdown is only 0.12 pp shallower, volatility rises, and Sharpe falls slightly.
- Challenger 3 adds **$37,701.01** and about 0.23 pp CAGR; maximum drawdown is 0.76 pp shallower, volatility rises modestly, and Sharpe is nearly unchanged.

**Latest user preference (2026-12-08):** The user believes Challenger 1's additional growth makes its slightly higher drawdown palatable. Record this as a preference for the higher-growth tradeoff and a reason to give Challenger 1 serious consideration. It is **not** authorization to modify Candidate A or an adoption decision. Candidate A remains frozen; Challenger 1 remains a challenger/preferred higher-growth alternative pending stronger validation.

Metric-version caution: the latest QQQ sizing diagnostic screenshot/report uses Candidate A volatility 12.2837%, Sharpe .9553; some earlier QQQ Restore Point notes show 12.2825%, Sharpe .9552. Use the exact QQQ sizing diagnostic values for that comparison, and preserve the older report's values as its own run/version rather than silently blending them.

Latest sizing diagnostic provenance:
- GitHub Actions run `48073029405`
- Artifact `16173965560`
- ZIP SHA-256 `c116d5b11ad01f18412288dd22c02b37d38bdd62709a0c602371d9ca1a303fb2`
- Artifact size 479,083 bytes
- Report: `research/QQQ_RSI_SIZING_DIAGNOSTIC_REPORT_2026-12-08.md`
- Library files under `/Investment_Research/` include `qqq-rsi-sizing-diagnostic.zip`, `qqq-rsi-sizing-summary.csv`, `qqq-rsi-sizing-daily-equity.csv`, `qqq-rsi-sizing-monthly-signals.csv`, `qqq-rsi-sizing-event-windows.csv`, and the report.
- The initial run `48072566012` failed only during JSON serialization of tuple-keyed methodology metadata; fix commit `6600442d56bb140f41e6b9bdfa26bfe96a858815`. The corrected run above is the one to use.

No QQQ weight is adopted. Do not optimize more QQQ weights on this same sample. The next useful validation, if authorized, is to reconcile official issuer distributions and run an apples-to-apples explicit-cashflow accounting comparison, then assess robustness/out-of-sample without changing the frozen rules. The user has not yet authorized that work.

## 3. Other QQQ Restore Point diagnostic

A prior challenger held 100% QQQ during Candidate A risk-on months when QQQ's 14-month monthly Wilder RSI was strictly above SPY's; otherwise it restored 100% SPY. Candidate A defensive 75/25 IEF/XLP state overrode the overlay.

Corrected paired run:
- Run `47927686642`; artifact `16108861549`
- ZIP SHA-256 `74f8b4149e0fd8d219b4404f19042b481cf94e478f82268aa492e81633844ee5`
- 5,012 sessions, 2007-01-03–2026-12-03, 5 bps per side.
- Candidate A exactly reproduced.
- QQQ Restore Point: $1,024,723.30 ending; 12.3947% CAGR; -19.0680% max DD; 14.1864% vol; Sharpe .8960; turnover 86; 43 allocation changes.
- Higher growth but worse drawdown, volatility, Sharpe and turnover. In ten selected 9%+ declines, QQQ was better in two, worse in three, unchanged in five; notably worse in 2018 Q4 and 2022.
- This is the same broad 100% QQQ risk-on alternative as Challenger 1 sizing diagnostic; keep the separate report provenance and metric versions.
- First run `47927170222` / artifact `16106773201` is discarded because pre-start SPY/XLU history incorrectly initialized Candidate A's in-sample signal. Never quote it.

## 4. Rejected Challenger 4 — absolute trend filter

User later explicitly instructed: “Discard any further work on this challenger and wait for instructions.” Do not resume it.

Definition: SPY and QQQ each qualify only if adjusted close is strictly above own 10-month SMA. Neither qualifies -> 75% IEF/25% XLP; only one qualifies -> 100% of that ETF; both qualify -> compare 14-month monthly Wilder RSI and allocate 50/50 QQQ/SPY if QQQ leads, otherwise 100% SPY. This replaced Candidate A's gate rather than overlaying it.

Reported results: $484,391.55 ending; 8.2445% CAGR; -30.7095% max DD; 15.7734% volatility; Sharpe .5823; turnover 97; 63 changes. Worse in 6/11 selected correction windows, better in 2, unchanged in 3. Rejected; no variants or optimization.
Report: `research/CHALLENGER_4_ABSOLUTE_TREND_FILTER_REPORT_2026-12-08.md`.

## 5. Six sequential supplemental indicator tests — all excluded

The user authorized a fixed six-theory sequence. All six are now complete and excluded in the tested forms. Do not invent a seventh theory or resume a rejected theory without explicit direction.

Common framework:
- Candidate A unchanged as matched control.
- Supplemental indicator may force defensive 75% IEF / 25% XLP only while Candidate A is risk-on.
- Supplemental indicator has no reentry authority.
- After supplemental exit, remain defensive until Candidate A itself signals defensive; only a later Candidate A risk-on signal reenters.
- Completed period observations; execute next common XNYS open.
- $100,000; 5 bps per traded side; same data, calendar, execution and accounting.
- Adjusted-open proxy, not explicit distribution cashflow accounting.

### Theory 1 — short-term SPY/XLU relative momentum
Rule: negative one-month SPY/XLU adjusted-close ratio return at completed month-end triggers exit-only overlay.
- Candidate A $886,913.76 / 11.58% CAGR / -17.31% max DD.
- Overlay $370,002.36 / 6.79% CAGR / -17.12% max DD.
- 13 exits; 100 latched monthly decisions; defensive sessions 4,233 vs 1,880.
- Max DD improved only 0.18 pp while wealth fell $516,911 (58.28%) and CAGR fell 4.79 pp.
- Better in 6/11 selected correction windows, worse in 1, unchanged in 4.
- **Exclude.**
- Report `research/SHORT_TERM_RELATIVE_MOMENTUM_EXIT_OVERLAY_REPORT_2026-12-08.md`; run `48103612368`; artifact `16188195515`; ZIP SHA `30022de26c91ffe773aaf1eed9afa71f82be8cc8d12c7042aaf32fe0b8e3bb3e`.

### Theory 2 — point-in-time 200-day breadth deterioration
Data rebuilt using current canonical price archive and point-in-time membership:
- Prices SHA `2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`
- Membership SHA `bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa`
- Daily breadth SHA `fb451988f0b1784f2ff5f1741d31c02903ec600b8fe2f8cd930fda7af5930d1e`
- 5,012 XNYS sessions; point-in-time membership; 498–508 active names; min price coverage 99.60%, 50d 98.80%, 200d 98.41%; volume coverage only 84.14%, so volume features excluded.
Event study: 200d breadth exit AUC .671, unadjusted p=.018; below 50% before 5/14 exits vs 10/124 controls (33.3% precision, 35.7% recall, 8.1% FPR, OR 6.33, unadjusted Fisher p=.00857). Small sample/multiple comparisons caution.
Portfolio overlay: $416,527.90 ending; 7.4272% CAGR; -17.3093% max DD (no improvement); 10.1216% vol; Sharpe .7597; 3,041 defensive sessions; 7 trigger exits; 49 latched decisions. Wealth loss $470,385.86 (53.04%); CAGR down 4.16 pp. Better in 4/11 corrections, worse in 1, unchanged 6.
- **Exclude.**
- Report `research/BREADTH_200D_EXIT_OVERLAY_REPORT_2026-12-08.md`; run `48106082874`; artifact `16189120206`; ZIP SHA `06d8c94e6759b1b06dbd16338fcc7e4c26b2b0e4d6a1b5057a5c31b7fc77daf9`.

### Theory 3 — weekly VIX expansion
CBOE primary / FRED VIXCLS cross-check: 9,332 overlap observations matched exactly; no missing VIX on the 5,012 test XNYS sessions. CBOE holiday/non-SPY dates were filtered using actual SPY sessions.
Primary predeclared trigger: weekly VIX 3-week increase >25% and weekly close >=18. Diagnostics: VIX level, % above 20-week SMA, acute spike (weekly close >=30 or >=50% above 20-week SMA within prior 8 weeks), two consecutive weekly declines.
Event study weak: primary trigger before 2/14 exits vs13/124 controls; AUCs .470–.590; p-values not compelling.
Overlay: $429,659.47 ending; 7.5948% CAGR; -17.3093% max DD (unchanged); 10.2671% vol; Sharpe .7656; 5 trigger exits; 50 latched months; 3,018 defensive sessions. Lost $457,254.28 (51.56%) ending wealth and 3.99 pp CAGR. Better in 1/11 corrections, worse in 1, unchanged 9.
- **Exclude.**
- Report `research/VIX_EXPANSION_EXIT_OVERLAY_REPORT_2026-12-08.md`; run `48108330552`; artifact `16189036801`; ZIP SHA `631a0f7cbe9641fe5b88c213b266097fcb4fd21f715bb8f882a17a6ccf1a517a`.

### Theory 4 — RSP/SPY relative-strength slope
RSP adjusted-close / SPY adjusted-close ratio; 20- and 60-XNYS-session percentage changes. Event study only; no trading rule had been specified.
- 20d exit AUC .537 (p=.325); 60d exit AUC .516 (p=.426).
- Persistent deterioration before 8/14 exits vs42/124 controls; precision16%, recall57.1%, FPR33.9%, OR2.60, p=.0793.
- Moderate overlap with breadth (Spearman correlations .211–.344); not an independent clear signal.
- No comparison met Bonferroni .00714.
- **Exclude as automatic exit/reentry signal.**
- Report `research/RSP_SPY_RELATIVE_STRENGTH_SLOPE_EVENT_STUDY_2026-12-08.md`; run `48109432941`; artifact `16190955065`; ZIP SHA `c1c322e56a49d57d2eff50ea6d88bdac54f957a8a78cdace7bead726f5f83abe`.

### Theory 5 — weekly SPY RSI persistence/rollover
14-week Wilder RSI on weekly SPY adjusted close, actual last SPY session of each W-FRI week. Tested patterns: >65 for 3 weeks then two declines; >=10-point drop from prior 8-week high after reaching 65; >60 for 3 weeks then below 50. Reentry diagnostic: cross above 40 from below and rising.
- RSI level exit AUC .416 (p=.849); 2-week change AUC .577 (p=.827).
- Pattern A: 0/14 exits vs7/124 controls; B: 2/14 vs24/124 (precision7.7%, recall14.3%, FPR19.35%, p=.787); C: 0/14 vs0/124; reentry 1/15 vs5/75.
- None of eight comparisons met Bonferroni .00625.
- **Exclude; no portfolio overlay or tuning.**
- Report `research/WEEKLY_SPY_RSI_PERSISTENCE_ROLLOVER_EVENT_STUDY_2026-12-08.md`; run `48110235642`; artifact `16188533702`; ZIP SHA `565ef147cd176718fc577bd44bc46195c9fda0459638fd4eb12421eb24d59388`.

### Theory 6 — weekly SPY MACD histogram
Weekly SPY adjusted close; EMA12-EMA26 MACD line, EMA9 signal line, histogram = MACD minus signal. 12,26,9 is a diagnostic/backtester default, not an explicitly adopted user rule. Bearish zero-cross prior >=0/current <0; bullish prior <=0/current >0.
- Histogram level exit AUC .584 (p=.154); 2-week change .468 (p=.655).
- Bearish cross before 0/14 exits vs5/124 controls; bullish cross before1/15 entries vs2/75.
- Histogram below zero before8/14 exits vs51/124 controls (FPR41.1%, p=.194).
- None of eight comparisons met Bonferroni .00625.
- **Exclude; no portfolio overlay, threshold, or persistence variants.**
- Report `research/WEEKLY_SPY_MACD_HISTOGRAM_EVENT_STUDY_2026-12-08.md`; run `48110827617`; artifact `16191420223`; ZIP SHA `512cbeee3a457890bcb053bf1d65e7949a94eeef2e7949be6b0a91afc2131ea9`.

The six-item sequence is complete. Do not create a seventh indicator test without the user's explicit direction.

## 6. Permanent data repository and project governance

There are two required durable stores:

### GitHub — version-controlled project source
User fork: https://github.com/kschuyler64-web/sp500-data  
Upstream parent: https://github.com/Johnbrick123/sp500-data

GitHub is for:
- Model specifications and model registry.
- Source-of-truth, master handoff, continuity log, data workaround register, backtest protocol and depository index.
- Scripts, tests, workflow definitions, documentation, manifests.
- Input/output hashes, source URLs, run IDs, artifact IDs, commit SHAs.
- Archived branches and provenance.

### ChatGPT Library — persistent source and artifact archive
Primary research folder: `/Investment_Research/`; other historic folders include `/Research/`, `/Research/Artifacts/`, `/Research_Artifacts_2026-12-07/`, and root.

Library is for:
- Canonical handoff, source of truth, continuity log, workaround register, protocol and depository.
- All user-uploaded/shared files.
- Immutable raw source snapshots, issuer distribution ledgers, membership files, price data, scripts, manifests, reports, CSV/JSON outputs and result ZIPs.

**Neither store substitutes for the other.** Chat history and model memory are not the permanent repository.

At the end of every substantive session:
1. Append a dated entry to `research/CONTINUITY_LOG.md`.
2. Update `PROJECT_SOURCE_OF_TRUTH.md` if model status/findings changed.
3. Update this master handoff when state materially changes.
4. Update `DATA_WORKAROUND_REGISTER.md` when sources, discrepancies, hashes, or workarounds change.
5. Update `RESEARCH_DEPOSITORY.md` and model registry when relevant.
6. Commit scripts, tests, specs, reports and manifests to the correct branch.
7. Preserve important workflow artifacts and outputs in Library.
8. Record exact Library path, file ID, Library file ID, version, size, SHA-256, GitHub commit, workflow run and artifact ID.
9. Verify GitHub branch head/commit after writing.
10. Verify Library upload/path/version independently. Never say both were updated if only one was.

Use immutable dated snapshots when provenance differs. Do not overwrite conflicting historical data. Use optimistic concurrency/version checking for Library replacements.

## 7. Repository and branch inventory

Connected GitHub repository inventory at the latest checked session:
- One user-owned fork: `kschuyler64-web/sp500-data`
- Parent/source: `Johnbrick123/sp500-data`
- Fork created 2026-12-05T00:16:46Z.
- Latest observed push: 2026-12-08T16:51:31Z.
- Default branch: `main`.
- Latest inspected main head: `4bfd466e80e0e78e61360435fb6adafeb21096c9`.

Branches observed (preserve all; recheck head before use):
- `main` — `4bfd466e80e0e78e61360435fb6adafeb21096c9`
- `cnn-leading-candidate-one` — `9bc67446815430e494a352f0688f8f5a46e619f8`
- `research/frozen-ae-input-validation` — `0d5419837b90d5885a44622db86b2feee9e89392`
- `research/isolated-breadth-v21` — `ea378447455e28725ddd01d9e9b831dec245713d`
- `research/public-sentiment-prototype` — `2f8059701e9fdc317cf91b274375695a9b3beff9`
- `xlu-research-test` — `8b4a486c766da9ddf3b7e6e5df9423ffcce84d5c`

These are branches in the user's fork, not separate forks. Preserve them. Do not delete, force-push, or merge unrelated experiments into main without need. Historical Dec 6 inventory had older heads; current head values above supersede those historical heads.

## 8. Canonical market data and solved Parquet access path

Upstream data repository:
https://github.com/Johnbrick123/sp500-data

Canonical release:
https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet

Documented schema:
`date,ticker,open,high,low,close,volume,adj_close,dividends,stock_splits,source`

Upstream documentation reports:
- 12,285,625 rows; 1,895 tickers.
- 1,742 historical S&P 500 constituents.
- About 3,019 no-trade/suspended/missing constituent-days explicitly identified.
- Approximately 99.990% agreement with CRSP within 0.5 percentage points over roughly 6.94m member-days.
- 17 recycled tickers identified.
- Membership provenance differs by era; 2019 onward membership was bridged/reconstructed from Wikipedia change logs. Do not treat all historical eras as equally verified.

**Critical resolved workaround:** Local Parquet reader installation failed due DNS/network restrictions. Do not retry local pip installs or ask user to install Python. Use GitHub Actions hosted runners with DuckDB:
1. Download the public Parquet release directly with `curl`/`wget` from the release URL.
2. Do not rely on `gh release download` when GitHub API rate limits/403 occur.
3. Query/filter Parquet on hosted runner using DuckDB.
4. Export required slices to CSV/JSON and generate SHA-256 manifest.
5. Upload Actions artifact.
6. Download and inspect actual artifact; verify hashes and contents.
7. Preserve ZIP, raw inputs, extracted CSVs and manifests in Library.

Important Parquet snapshot discrepancy:
- Earlier documented/Library snapshot SHA: `d078a56d7b1c36ebe5119023adc65dbce778eabf29304529607d8be417e6b395` (236,762,845 bytes, earlier historical record).
- Current release used for Dec 8 theories: `2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`.
- Do not conflate snapshots or assume same bytes. Record exact hash for every run.

Point-in-time breadth inputs:
- Prices SHA `2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`
- Membership SHA `bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa`
- Daily breadth CSV SHA `fb451988f0b1784f2ff5f1741d31c02903ec600b8fe2f8cd930fda7af5930d1e`
- 8,036 rows through 2026-12-07; test slice 5,012 sessions through 2026-12-03.
- One primary source per 1,898 ticker: CRSP 878, Yahoo 792, Tiingo 169, WIKI 55, Kaggle 3, archive-tsaustin 1; supplemental patches/splices merged with duplicate checks.
- Min price coverage 99.60%; 50d 98.80%; 200d 98.41%; flags passed all test sessions.
- Volume coverage 84.14%, insufficient for full-period volume features.

## 9. Data inconsistency and successful workaround register

Do not rediscover these. Inspect `research/DATA_WORKAROUND_REGISTER.md` for the fuller historical record before touching data.

### A. Yahoo split adjustment / recycled tickers / adjusted-close revisions
- Yahoo `Close` is already split-adjusted for Yahoo-sourced rows. Double-applying splits caused extreme false returns (historical AAPL example was off by 56x and produced phantom basket alpha).
- Use `source` and corporate-action metadata. Do not apply Yahoo splits twice; restate as-traded sources only once.
- Yahoo Adj Close can be restated after later dividends. Preserve raw OHLC, dated issuer distribution/corporate-action ledger, immutable data snapshot and hashes.
- Use point-in-time membership, recycled ticker checks, delisted history, no-trade/exit-gap files. Never carry today's constituents backward.

### B. Adjusted-open proxy versus explicit cashflow
- Historical Candidate A and QQQ comparisons use `adjusted_open = raw_open * adjusted_close / raw_close` as an adjusted-open proxy.
- This is approximate. On ex-date, prior-close holders own the distribution receivable; a new buyer at open does not.
- Audited maximum existing-holder opening-value proxy error: SPY 3.46 bps, XLU 5.00 bps, BIL 0.16 bps.
- Preferred explicit cashflow method: dividend-excluded split-adjusted raw OHLC for execution/marking; credit official cash distributions to prior-close holders before opening NAV; reinvest distributions at close on non-rebalance days.
- Never mix proxy and explicit-cashflow results without clearly labeling them.
- The explicit engine `three_asset_monthly_explicit.py` was validated for a different SPY/XLU/BIL experiment with 10 synthetic tests. It is NOT automatically validated for active Candidate A's SPY/XLU + IEF/XLP allocation.

### C. SPY and XLU input audit
- SPY: 8,034 rows, 1995-01-03–2026-12-03.
- XLU: 7,030 rows, 1998-12-22–2026-12-03.
- Both from canonical Parquet/Yahoo; audited expected sessions, no missing/unexpected dates or null/nonpositive prices.
- SPY 128 dividend rows, no split event in audited data.
- XLU 112 dividend rows and 2-for-1 split effective 2025-12-05.
- Yahoo close already split-adjusted; do not double apply split.
- Audit run `47834218285`; artifact `16064529445`; ZIP SHA `cd243048c006c1945358e428fa2f03408169ea08b1fb1d58827952d1c8c98efe`; script commit `d3a47171623873739ad4a497e1951f4a05d4efc5`; workflow commit `6301f2ef08c83e467c8a14ec44e55fbb31c2ab48`.

### D. IEF distribution discrepancy
- Official iShares/BlackRock records: 235 events from 2007-05-30 through 2026-12-03.
- Yahoo had 234 and omitted 2026-12-01 distribution of $0.305785.
- Use official issuer value.
- Audit commit `a734e020cb2e3187b362147eabb27941743dd1a4`; run `47865237543`; artifact `16079068690`.

### E. XLP distribution discrepancy
- State Street official API and workbook each contain 111 records; dates/totals match each other and ex-dates match Yahoo.
- Conflict 2009-12-18: official SSGA $0.171410 vs Yahoo $0.249.
- Use official issuer value; preserve discrepancy. None of the tested portfolios held XLP that date.
- Commit `fc436261a79c22d6ef757ef68b6e0a167013f0d2`; run `47878229880`; artifact `16084574572`; ZIP SHA `294696975b075e8678c6ed40884a548e4963a7d1fefc07dcf16287394053a743`.

### F. BIL historical ledger (not active Candidate A)
- Yahoo dividend-excluded split-adjusted OHLC 2007-05-30–2026-12-04, 4,912 rows.
- Official SSGA workbook: 234 ex-date rows.
- Reverse split 1-for-2 effective 2017-11-30; double pre-split distribution amounts to current-share basis.
- SSGA workbook shows zero on 2022-03-01 while Yahoo and DivTrkr show $0.022. Reconciled ledger adds $0.022 and flags override; corrected 2022 total $1.235786 across nine payments.
- SSGA has $0.29709 on 2026-12-01 absent from Yahoo dividend action; use issuer.
- Marilux BIL adjusted OHLC is cross-check only; not primary execution ledger.
- BIL is not part of active Candidate A. User previously explicitly said not to include BIL in current work.

### G. SPY official SSGA distribution endpoint
Endpoint:
`https://www.ssga.com/bin/v1/ssmp/fund/dividend-distribution?country=us&language=en&role=intermediary&product=etfs&ticker=SPY`
- Probe run `48077013864`; artifact `16174812522`.
- 136 unique events, 1993-03-19 through 2026-09-18.
- Fields: exDate, recordDate, dividend, payableDate, `shortTeamCapital`, `longTeamCapital` (preserve issuer's `shortTeamCapital` spelling).
- Keep capital gains separate; do not add to dividend.
- Raw SHA `885ef8f37a93f79e21f1c752126981787ceb62c9c161bfff2bbdb45d34323051`; normalized CSV SHA `4f273344ea5f183ce460f934e1a3afa6c072a02dfb7f61e2d4e219e8509e4c94`; manifest SHA `26647540375f979472fa93ebb8023098b5d035f5b400aeb7d99033b96278a9f9`; ZIP SHA `0e9f6d8e4688ceb9cab7f22e97f7a159348e8b6467390eaebcf2e2dc5d18ef63`.
- Full-ledger workflow existed but was not confirmed complete in the prior record. Do not claim it was run unless newly verified.

### H. QQQ official Invesco distribution endpoint and HTTP 406 workaround
- CUSIP `46090E103`; API host `https://dng-api.invesco.com`.
- Route `/cache/v1/accounts/en_US/shareclasses/{CUSIP}/distribution?idType=cusip&productType=ETF&loadType=initial`.
- First two runs `48075758477`, `48075798753` failed 406 before reaching distribution endpoint.
- Successful workaround: identifying non-browser User-Agent (not spoofed Chrome UA), Referer `https://www.invesco.com/`, JSON Accept header, rotate query parameter order after 406 to avoid poisoned CDN cache key, retry transient 5xx.
- Fix commit `74acd55b2cf3040c857dcc138a63d234bae6f917`.
- Successful runs `48076265340`, `48076306870`; artifact `16173488564`.
- 89 unique distributions 2003-12-24 through 2026-09-21.
- CSV SHA `c10b971789727aba9001831e3c053b16d6b6b7d4811574226914a6cad69cfd05`; raw JSON SHA `25807607a7def041ee754a1ba9bce47cad78197213ad115095226712cd9a9ea7`; manifest SHA `fd41ba12ad247a6c0bb68464c3c1ac5233d794a31a4d135bf21d2679c08c4132`; ZIP SHA `069c6f0e91068810da42e14b862b8e0d2da684f12af34d24f2ee6104348900bc`.
- 2023-12-27 total $0.21584 tax-character anomaly retained as issuer total; do not infer classification.
- Ledger/raw/manifest/ZIP are in Library `/Investment_Research/`.

### I. CBOE VIX and FRED cross-check
- CBOE primary: `https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv`
- FRED secondary: `https://fred.stlouisfed.org/graph/fredgraph.csv?id=VIXCLS`
- 9,332 overlapping observations matched exactly; max/median absolute difference 0; no differences >0.01.
- No missing CBOE observations on 5,012 XNYS sessions 2007-01-03–2026-12-03.
- 34 CBOE rows after warm-up not on SPY calendar (mostly holidays) excluded from weekly features. Use actual SPY sessions for week-end.
- CBOE SHA `ed206c6bbe61fbb2fb21c634110d6da2914536db1855611ca3ffb1f08f44402a`; FRED SHA `03fa53d5fd67a71b5da09d9d00ad3168bbdb7c3cf75ca0ab7c02d1a2a96db3f4`.

### J. GDELT archive parser correction — archived
- Earlier parser expected 27 fields but read 11-column GDELT 1.0 daily compatibility archive and falsely reported zero records.
- Correct source is GDELT 2.1 15-minute GKG/document archives: `https://data.gdeltproject.org/gdeltv2/`; master list `https://data.gdeltproject.org/gdeltv2/masterfilelist.txt`.
- Corrected process verified official master-list MD5, byte size, 27-column schema, timestamp prefix.
- Runs `47919700656`, `47920137502`, `47920813521`, `47920955770` (last was reported in progress in earlier register; verify only if needed).
- Entire GDELT/ChatGPT sentiment work is ARCHIVED at user's direction; do not poll, extend or use in active model.

### K. Legacy engine/look-ahead defects
- Legacy `qbt/engine.py` used same-day close NAV to size orders then filled at same-day open; benchmark could initialize at adjusted close while strategy entered next open.
- Do not use legacy open-fill results without corrected engine.
- Use completed signals, next-session open fills, prior-known sizing information and aligned benchmark entry/valuation dates.
- Older `three_asset_monthly.py` trimmed SPY/XLU warm-up to first BIL date, conflated signal cutoff and valuation end, could reset non-positive NAV, and did not independently prove SPY calendar completeness.
- Corrected `three_asset_monthly_explicit.py` preserves SPY/XLU pre-BIL warm-up, separates signal cutoff and valuation end, requires independently supplied common-session calendar, fails on missing prices, raises on non-positive NAV. Ten synthetic tests passed. It remains scoped to historical SPY/XLU/BIL research, not proven for active IEF/XLP Candidate A.

### L. CNN benchmark compounding error
- Separate CNN diagnostic benchmark incorrectly multiplied two simple returns.
- Correct formula: `(1 + overnight_return) * (1 + intraday_return) - 1`.
- Strategy rows were reported unaffected, but benchmark row withdrawn. Corrected completed benchmark artifact was not confirmed. Do not quote invalid benchmark or claim correction without inspected artifact.

## 10. Other data sources already discovered

- Marilux cross-check pages: `https://marilux.dev/en/data/SPY/`, `/XLU/`, `/BIL/`. Cross-check only; do not claim official issuer ledger.
- State Street ETF distributions page: `https://www.ssga.com/us/en/individual/resources/documents/etf-dividend-distributions`; workbook `https://www.ssga.com/library-content/products/fund-data/etfs/us/spdr-etf-historical-distributions.xlsx`.
- BlackRock/iShares official IEF distribution records.
- Invesco QQQ product page: `https://www.invesco.com/us/en/financial-products/etfs/invesco-qqq-trust-series-1.html`.
- FRED DGS10/DGS2: retrospective attribution only, not active signals.
- CNN Fear & Greed CSV: `https://raw.githubusercontent.com/whit3rabbit/fear-greed-data/main/datasets/cnn_fear_greed.csv`; diagnostic only, no adoption.
- Do not download duplicate data unless existing snapshot cannot satisfy the task or a new source/version is specifically needed.

## 11. User-shared/downloaded Library inventory

The Library inventory is large and can contain duplicates across root, `/Research/`, `/Research/Artifacts/`, `/Research_Artifacts_2026-12-07/`, and `/Investment_Research/`. This section is a known index, not a guarantee every file is in one folder. Search by exact name/topic before asking for another upload. Record actual Library path, file ID, Library file ID, version, size and hash before use.

### Canonical docs
- `PROJECT_SOURCE_OF_TRUTH.md`
- `MASTER_HANDOFF_PROMPT_2026-12-08.md` (this handoff)
- `PROJECT_HANDOFF_PROMPT_2026-12-07.md`
- `RESEARCH_HANDOFF_PROMPT_2026-12-07.md` and legacy version
- `RESEARCH_DEPOSITORY.md`
- `DATA_WORKAROUND_REGISTER.md`
- `CONTINUITY_LOG.md`
- `BACKTEST_PROTOCOL.md`
- `MODEL_REGISTRY_AND_PRESERVATION_RULE.md`
- Dec 6/7 addenda, handoffs, `Pasted text(1).txt` through later pasted handoff/source notes.

### Active Candidate A and QQQ
- `xlu-ratio-momentum-results.zip`
- `xlu-ratio-momentum-results_2026-12-06.zip`
- `QQQ_RSI_RESTORE_POINT_RESULTS_2026-12-07.zip`
- `QQQ_RSI_SIZING_DIAGNOSTIC_REPORT_2026-12-08.md`
- `qqq-rsi-sizing-diagnostic.zip`
- `qqq-rsi-sizing-summary.csv`
- `qqq-rsi-sizing-daily-equity.csv`
- `qqq-rsi-sizing-monthly-signals.csv`
- `qqq-rsi-sizing-event-windows.csv`
- QQQ Invesco official ledger files: `QQQ_Invesco_official_distributions.csv`, `QQQ_Invesco_distribution_manifest.json`, `QQQ_Invesco_raw_distribution_response.json`, `qqq-invesco-official-distribution-audit.zip`.
- SPY issuer files: `SPY_SSGA_official_distributions.csv`, `SPY_SSGA_distribution_manifest.json`, `SPY_SSGA_raw_distribution_response.json`, `spy-ssga-distribution-schema-probe.zip`.

### ETF price/corporate-action inputs and ledgers
- `BIL_day_adj_2007-05-30_2026-12-04.csv`
- `BIL_official_SSGA_distribution_ledger_2007-2026.csv`
- `BIL_distribution_ledger_reconciled_2026-12-07.csv`
- `BIL_reconstructed_price_and_explicit_TR_validation_2026-12-07.csv`
- `BIL_reconstruction_validation_manifest_2026-12-07.json`
- `SPY_XLU_BIL_explicit_cashflow_inputs_2007-05-30_2026-12-03.csv`
- `SPY_XLU_BIL_explicit_cashflow_manifest_2026-12-07.json`
- `IEF_vs_BIL_rotation_research_package_2026-12-07.zip`, report, manifest.
- `SIDE_TEST_B_XLP_RESEARCH_PACKAGE_2026-12-07.zip`, report and preliminary package/report.
- `REGIME_CHANGE_ONLY_EXECUTION_PACKAGE_2026-12-07.zip`, report.
- `FROZEN_A_E_EXPLICIT_PACKAGE_2026-12-07.zip` and report (historical different model, not active Candidate A).

### Historical tests and outputs
- `SPY_BIL_backtest_run8_results.zip`
- `sp500-breadth-research-run2.zip`, `sp500-breadth-research-run8.zip`, `sp500_breadth_v21.csv`
- `breadth_weekly_jump_quality_audit.csv`, `breadth_jump_crosscheck.csv`
- `asymmetric_turning_point_events.csv`, `asymmetric_continuous_quintiles.csv`, `asymmetric_episode_turning_point_audit.csv`, `asymmetric_signal_event_summary.csv`
- `three_asset_xlu_engine.zip`, `sp500_backtest_stage_v22.zip`
- `FLAWED_PROTOCOL_FULL_XLU_CANDIDATE_MATRIX_2026-12-07.csv`, summary CSV, report, addendum, defensive episode returns/followup.
- `prepare_spy_bil_data*.py`, `spy_bil_backtest_harness*.py`, `generate_provisional_signals*.py`, `run_benchmark_controls*.py`, `build_sp500_breadth*.py`, `inspect_uploaded_parquet.py`, `three_asset_monthly_explicit.py`, tests and manifests.
- Membership files previously named `membership_intervals.parquet` and `membership_intervals(1).parquet`; verify presence before relying on them.

### User-provided workbook/images and archived materials
- User-shared `sentiment.xls` (archive only; not active input).
- User-shared images/screenshots: `image(1).png` through `image(10).png`, `image(20261207-174137).png`, `image(20261207-183624).png`, `image(20261207-190522).png`, `download.png`, plus other screenshots in the Library. Inspect only if a future task specifically depends on them.
- Historical hybrid packages: `AUDITED_HYBRID_AUTOMATIC_REDEPLOYMENT_2026-12-07.zip` and report.
- Older docs: `HISTORICAL_DATA_PIPELINE_AUDIT_2026-12-04.md`, `INDICATOR_ROLE_AND_VALIDATION_CHECKPOINT.md`, `MOMENTUM_FAMILY_DEFINITION_AUDIT.md`, `EXPLORATORY_SPY_XLU_SHY_SCREEN.md`, `ENGINE_AUDIT_2026-12-07.md`.
- Old artifacts are records, not an active queue. Do not resurrect them without instruction.

## 12. Archived research arms and exclusions

Do not reopen without explicit user authorization:
- Old weekly SPY/BIL staged exits/reentries, Audited Hybrid V2, V5, E4/S0.
- Old SPY 10-month SMA/BIL or IEF models.
- SPY/XLU/BIL A–E studies and other defensive mixes.
- CNN Fear & Greed overlay.
- GDELT/ChatGPT Sentiment Indicator.
- Environment tags (user rejected).
- Historical broad market-timing, Tides/Cabot, breadth, VIX, rates and sentiment studies except completed tests preserved above.
- PPO relative rotation, old XLP/XLU/XLV/IEF screens, BIL cash proxy.
- Challenger 4 absolute trend filter.
- Any rejected theory above in a different threshold/persistence/reentry form.

Preserve scripts, workflow files, branches, artifacts, and conclusions. Mark ARCHIVED/EXCLUDED; do not delete.

## 13. Backtest and reporting protocol

Unless user explicitly changes it:
- Use 5 bps per traded side.
- $100,000 starting capital.
- Same exact date range and common XNYS calendar for baseline/challenger.
- Completed month-end/weekly data only; execute next common session open.
- No look-ahead, same-day close sizing, forward-fill missing bars, or partial final-period signals.
- Clearly identify signal price series versus total-return performance series.
- Explicitly state whether returns use raw prices plus issuer distributions, adjusted close, adjusted-open proxy, or an estimated dividend.
- When actual dividend/distribution total-return data are unavailable for preliminary comparisons, use an explicitly labeled estimate only if appropriate; revisit narrowed candidates with official actual issuer distributions before final validation.
- Avoid survivorship bias: use point-in-time membership and disclose era-specific provenance.
- No parameter mining or weight optimization on the same fixed sample after observing results.
- Compare ending wealth, CAGR, maximum drawdown, volatility, Sharpe, turnover, costs, drawdown duration/recovery, event windows and upside/downside participation where data support it.
- Do not conflate event studies with portfolio backtests.
- Do not overstate statistical significance; account for small event counts and multiple comparisons.
- Benchmark cost basis and entry/valuation dates must match; if not, disclose.
- Never invent data or silently fill missing prices, distributions, membership or signals.

The user previously froze a separate protocol as “Flawed testing protocol” for a historical candidate matrix. Preserve that historical protocol and its files; do not alter or apply it to current Candidate A unless explicitly instructed. The current standard rules above govern active Candidate A comparisons.

## 14. Unresolved items and next steps

1. **Explicit cashflow validation:** Candidate A and all QQQ sizing rows remain adjusted-open proxy calculations. SPY official SSGA distribution retrieval through 2026-09-18 and QQQ Invesco ledger through 2026-09-21 are known. IEF and XLP official distribution ledgers are available with the discrepancies noted above. Validate date/amount/share-basis alignment against canonical Parquet and the actual test window before building an explicit-cashflow engine for SPY, QQQ, IEF and XLP. The old SPY/XLU/BIL engine is not automatically validated for this four-asset model.
2. **SPY/QQQ issuer-Parquet reconciliation:** a combined workflow/script was created:
   - `.github/workflows/spy_qqq_issuer_parquet_reconciliation.yml`
   - `research/spy_qqq_issuer_parquet_reconciliation.py`
   - script commit `ec0bb4bd34a9d0c809443097ba1193cc5171d56a`
   - workflow commit `9fee9013c9827e39396f147655f8111ac86c92ce`
   - Prior record said user needed to dispatch manually. Check current workflow status before assuming complete.
3. **SPY full-ledger workflow:** a full-ledger retrieval/normalization workflow was added after the successful schema probe; prior record did not confirm dispatch/completion. Inspect current run and artifact.
4. **Out-of-sample robustness:** not yet established. Any test design must be predeclared and avoid optimizing the fixed sample. Keep Candidate A and QQQ challenger definitions unchanged.
5. **Consolidated six-theory review:** the six approved indicator experiments are complete and excluded. A useful documentation task is a single comparison report summarizing why each failed and what the evidence says about Candidate A's weaknesses. Do this only when requested; do not interpret it as permission for another indicator test.
6. **No live adoption decision:** none of these historical tests constitutes a live-trading approval. User has expressed a preference for Challenger 1's growth/drawdown tradeoff, but no explicit adoption instruction has been given.

## 15. Workflow and artifact provenance index

Known successful runs/artifacts:
- Main ratio momentum: run `47709090615`, artifact `16012188418`, SHA `c17ba0ba537facd9bd73d2e6c98dd9fddaf7ffa2669252b10df1ee1e270eba37`.
- SPY/XLU input audit: run `47834218285`, artifact `16064529445`, SHA `cd243048c006c1945358e428fa2f03408169ea08b1fb1d58827952d1c8c98efe`.
- IEF input audit: run `47865237543`, artifact `16079068690`.
- XLP audit: run `47878229880`, artifact `16084574572`, SHA `294696975b075e8678c6ed40884a548e4963a7d1fefc07dcf16287394053a743`.
- QQQ Restore Point: run `47927686642`, artifact `16108861549`, SHA `74f8b4149e0fd8d219b4404f19042b481cf94e478f82268aa492e81633844ee5`.
- QQQ Invesco distributions: runs `48076265340`, `48076306870`, artifact `16173488564`, ZIP SHA `069c6f0e91068810da42e14b862b8e0d2da684f12af34d24f2ee6104348900bc`.
- SPY SSGA schema probe: run `48077013864`, artifact `16174812522`, ZIP SHA `0e9f6d8e4688ceb9cab7f22e97f7a159348e8b6467390eaebcf2e2dc5d18ef63`.
- Challenger 4: run `48083613241`, artifact `16178845638`, ZIP SHA `c367888683616cf0cfa85d26041ba2dbee1fc9f1c316f414d422a9971a23bb14`.
- Theory 1 short-term momentum: run `48103612368`, artifact `16188195515`, ZIP SHA `30022de26c91ffe773aaf1eed9afa71f82be8cc8d12c7042aaf32fe0b8e3bb3e`.
- Theory 2 breadth: run `48106082874`, artifact `16189120206`, ZIP SHA `06d8c94e6759b1b06dbd16338fcc7e4c26b2b0e4d6a1b5057a5c31b7fc77daf9`.
- Theory 3 VIX: run `48108330552`, artifact `16189036801`, ZIP SHA `631a0f7cbe9641fe5b88c213b266097fcb4fd21f715bb8f882a17a6ccf1a517a`.
- Theory 4 RSP/SPY slope: run `48109432941`, artifact `16190955065`, ZIP SHA `c1c322e56a49d57d2eff50ea6d88bdac54f957a8a78cdace7bead726f5f83abe`.
- Theory 5 weekly RSI: run `48110235642`, artifact `16188533702`, ZIP SHA `565ef147cd176718fc577bd44bc46195c9fda0459638fd4eb12421eb24d59388`.
- Theory 6 weekly MACD: run `48110827617`, artifact `16191420223`, ZIP SHA `512cbeee3a457890bcb053bf1d65e7949a94eeef2e7949be6b0a91afc2131ea9`.

Artifacts may expire from GitHub Actions (several Dec 8 artifacts had expiry 2027-03-08). The Library copy is the durable archive. Verify current artifact availability rather than assuming.

## 16. Immediate operating instruction

The current active model remains frozen Candidate A. Challenger 1 is the user's preferred higher-growth challenger, not adopted. The six indicator theories are complete and excluded. Challenger 4 is explicitly abandoned. Do not start another theory or alter any model without user direction.

If the user asks to continue research, the most defensible next validation is the already identified issuer-ledger reconciliation and explicit-cashflow comparison for Candidate A and QQQ challengers, followed by predeclared out-of-sample robustness. If the user instead asks for a documentation task, consolidate the six rejected theories into a concise comparative report. Do not run either task without authorization.

Always finish each substantive session by updating and verifying both GitHub and the ChatGPT Library. The objective is to make this repository the durable memory of the project so data, conclusions, and workarounds never need to be rediscovered.


## Addendum — 2026-12-08 CNN Extreme Greed/BIL overlay test

The user authorized an independent 10% BIL sleeve overlay on all four current candidates. Trigger at CNN Fear & Greed score >=75 (Extreme Greed); move 10% of NAV pro-rata from the current candidate allocation to BIL at the next XNYS open. Reinvest only when CNN score reaches 45–55 inclusive (Neutral), returning the sleeve pro-rata to the candidate's then-current allocation. Do not alter any base candidate rules.

CNN data overlap is only 2021-02-01–2026-12-03 (1,468 XNYS valuation sessions). The test reset $100,000 at the 2021-02-01 close and charged 5 bps per traded side. Seven exits/seven re-entries; 207 return sessions in BIL. All four matched base simulations reproduced archived daily-equity results to within one cent when rebased to the overlap start.

Results: Candidate A $187,894.42 base vs $187,014.45 overlay (−$879.97); Challenger 1 $171,996.10 vs $172,124.44 (+$128.34); Challenger 2 $180,222.76 vs $179,849.35 (−$373.41); Challenger 3 $184,134.36 vs $183,507.69 (−$626.67). Maximum drawdown was unchanged for every candidate. Volatility and Sharpe improved slightly; the wealth differences were small and mostly negative. Decision: **exclude this overlay in tested form**. No threshold optimization or variants. Candidate A remains frozen and Challenger 1 remains a challenger, not adopted.

Full report: research/CNN_EXTREME_GREED_10PCT_BIL_OVERLAY_FOUR_CANDIDATES_REPORT_2026-12-08.md. Successful run 48116845176, artifact 16193343180, ZIP SHA 5f946977f841e4f10d0dccb7280fb6ca49b9588a0f56090f934a072fbc83f3fa. Input hashes and successful BIL/CNN workarounds are in research/DATA_WORKAROUND_REGISTER.md and the continuity log.
