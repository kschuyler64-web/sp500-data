# Independent Audit Readiness — Leading Candidate A with 100% QQQ Overlay

**Audit opened:** 2026-12-08  
**Status:** Phase 2B official-only run passed automated checks, independent ledger reconstruction, and a second full-engine reproduction; final audit review remains open  
**Subject:** Frozen Leading Candidate A with the 100% QQQ-when-leading risk-on overlay  
**Portfolio window:** 2007-01-03 through 2026-12-03  
**Initial capital:** $100,000  
**Trading cost:** 5 basis points per traded side on every trade, including the initial purchase  
**Scope restriction:** No alternative strategies, indicators, parameter optimization, or higher-cost sensitivity cases.


## Current authoritative status — official-only QQQ input correction

**The earlier Phase 2A result is superseded.** It used two QQQ secondary-only entries (2010-06-25 $0.089 and 2011-12-27 $0.049) with unverified payable dates. Further reconciliation against Invesco issuer records, ETFIQ, and SEC quarterly distribution totals found no support for booking them as additional distributions. They are now excluded from both the point-in-time signal series and portfolio cashflows, and preserved only in `QQQ_secondary_unverified_distribution_exceptions.csv`.

The raw Invesco QQQ issuer ledger contains 89 events overall: 81 in the portfolio period, 6 in the two-year RSI warm-up, and 2 before the warm-up window. The two pre-warm-up events are not needed in the normalized audit input. The normalized five-ETF ledger contains 611 issuer-sourced distribution records, including 87 QQQ records (81 portfolio-period and 6 warm-up).

### Latest official-only run — reproduced successfully in GitHub Actions

| Measure | Leading Candidate A control | Candidate A + 100% QQQ overlay |
|---|---:|---:|
| Ending value | $857,791.36 | $991,100.52 |
| CAGR | 11.3956% | 12.2065% |
| Maximum drawdown | -17.3169% | -19.2323% |
| Annualized volatility | 12.2568% | 14.1699% |
| Sharpe, zero risk-free rate | 0.9462 | 0.8876 |
| Total trading costs | $10,822.22 | $19,422.35 |
| Allocation state changes | 30 | 43 |

The overlay finishes $133,309.16 higher (+15.54%) and has a 0.811 percentage-point higher CAGR, but its maximum drawdown is 1.915 percentage points deeper and its Sharpe ratio is lower. The discrete monthly signals remain unchanged versus the archived exploratory reference over 239 completed months: zero base-signal mismatches and zero QQQ-lead mismatches.

The earlier Phase 2A run with provisional QQQ entries is retained in the audit history but is not the current result. The final official-only run was completed by GitHub Actions run `48138440255`, artifact `16203620629` (ZIP SHA-256 `5caf45b9083d2dfd40cf87e06dd54b7fed7192bd3e61e8fe4af49713548ac1ef`). The summary was independently reconstructed from the saved ledgers, and a second, separately implemented portfolio engine reproduced the daily equity curves, returns, fees, shares, cash, receivables, states, and monthly signals within numerical precision. The independent second-engine report is `research/audit/INDEPENDENT_SECOND_ENGINE_REPRODUCTION_RULE_A_2026-12-08.md`.



### Independent second-engine reproduction

A separate implementation using the same pinned OHLC/action snapshot and official-only issuer distribution ledger reproduced the full daily portfolio path. Maximum daily equity difference was $0.00000000524; maximum daily return difference was 0.000000000050; maximum daily fee difference was $0.000000000058; state mismatches were zero. The 229 valid base-signal months and all 239 QQQ leadership decisions matched; RSI and 10-month ratio-change differences were at floating-point precision. Full details and hashes are in `INDEPENDENT_SECOND_ENGINE_REPRODUCTION_RULE_A_2026-12-08.md`.

## 1. Audited model definition

The audit subject is the combined model, not a replacement baseline.

### Base Candidate A gate
- At each completed calendar month-end, calculate SPY adjusted close divided by XLU adjusted close.
- Compare the current month-end ratio with the ratio 10 completed months earlier.
- If the current ratio is strictly higher, the model is risk-on.
- If it is equal or lower, or the comparison is unavailable, the model is defensive.
- The defensive allocation is 75% IEF / 25% XLP.

### QQQ overlay, risk-on periods only
- Calculate 14-month monthly Wilder RSI for QQQ and SPY.
- RSI initialization uses a 14-observation arithmetic average gain/loss seed followed by Wilder recursive smoothing.
- If QQQ RSI is strictly greater than SPY RSI, hold 100% QQQ.
- If QQQ RSI is equal to or below SPY RSI, hold 100% SPY.
- The base Candidate A defensive state always overrides the RSI comparison.

### Execution and costs
- Signals use completed month-end observations only.
- Execute allocation changes at the next common XNYS trading-session open.
- User-approved Rule A: rebalance only when the discrete state changes among 100% SPY, 100% QQQ, and 75% IEF / 25% XLP. If a new month-end signal selects the same state, make no trade and let holdings drift naturally.
- Distribution cash is settled at the close of the first XNYS session on or after its payable date and reinvested into the current state's target holdings; this invests new cash but does not reset existing holdings.
- Apply 5 bps to each side of every transaction, including initial purchase and distribution reinvestment.
- No terminal liquidation fee is applied because the final portfolio is marked to market.
- No higher-cost scenarios are in scope.

The original model specification is preserved. Audit repairs may correct data, execution, accounting, and reporting defects; they may not change the signal rules or allocations.

## 2. Phase 1 evidence inspected

The following evidence was directly inspected:

- Frozen model specification and backtest protocol in the repository.
- QQQ sizing diagnostic source code, commit `6600442d56bb140f41e6b9bdfa26bfe96a858815`.
- QQQ sizing diagnostic run `48073029405`, artifact `16173965560`.
- Artifact ZIP SHA-256: `c116d5b11ad01f18412288dd22c02b37d38bdd62709a0c602371d9ca1a303fb2`.
- All six output files in that artifact; the ZIP and five declared output files were hash-checked against the manifest.
- Existing SPY/XLU, IEF, and XLP price/action input audit artifacts.
- Existing official distribution records from State Street, iShares/BlackRock, and Invesco.

### Historical output reproduction check

An independent calculation from the saved daily-equity output reproduced the 100% QQQ variant's reported statistics to displayed precision:

| Measure | Recalculated from saved daily output |
|---|---:|
| Observations | 5,012 |
| First / last valuation | 2007-01-03 / 2026-12-03 |
| Ending value | $1,024,723.30 |
| CAGR | 12.3947% |
| Maximum drawdown | -19.0680% |
| Annualized volatility | 14.1878% |
| Sharpe, risk-free rate = 0 | 0.8961 |

This is a reproduction of summary statistics from the existing output file. It is **not** an independent reconstruction of daily returns from raw market data and does not validate the old execution/accounting engine.

## 3. Phase 1 distribution reconciliation

The attached reconciliation files preserve official issuer amounts and Yahoo action-field amounts separately. No conflicting value is silently overwritten.

| ETF | Official events in portfolio window | Yahoo events | Date result | Amount result |
|---|---:|---:|---|---|
| SPY | 79 | 79 | All dates match | One material conflict |
| QQQ | 81 | 82 | 80 dates match; 1 issuer-only; 2 Yahoo-only | One material amount conflict plus event exceptions |
| IEF | 239 | 238 | Yahoo misses one issuer event | Matched amounts within $0.0005 |
| XLU | 79 | 79 | All dates match | All within $0.000415 after split-basis conversion |
| XLP | 79 | 79 | All dates match | One material conflict |

### Specific exceptions

**SPY — 2021-12-17:** Yahoo reports $1.633 per share; State Street reports $1.636431. StockAnalysis and TwelveData independently report $1.636431, supporting the issuer amount. Treat the Yahoo action field as underreported.

**XLU — 2025-12-05 split:** XLU underwent a 2-for-1 split. The State Street workbook's historical pre-split distribution amounts must be multiplied by 0.5 to align with the already split-adjusted Yahoo price basis. After this conversion, all 79 dates match and the maximum amount difference is $0.000415. Do not apply the split to Yahoo OHLC a second time.

**IEF — 2026-12-01:** The iShares ledger contains a $0.305785 distribution absent from Yahoo's action field. StockAnalysis, Fidelity, and Finabase independently report approximately $0.305785 and a December 4 payable date. Treat the Yahoo omission as a vendor-data gap; use the issuer amount.

**XLP — 2009-12-18:** State Street reports $0.171410; Yahoo reports $0.249. ETFIQ and MutualFund.com independently report $0.171410, supporting the State Street amount. Treat the Yahoo value as an apparent vendor error and use $0.171410.

**QQQ:** The Invesco API ledger contains 81 events in the portfolio window. Against the pinned Yahoo snapshot, 80 dates match, one Invesco event is absent from Yahoo (2020-09-21, $0.38824), and two Yahoo events are absent from the Invesco API ledger (2010-06-25, $0.089; 2011-12-27, $0.049). Some secondary dividend histories list these two dates, but neither has an Invesco issuer record, verified record date, or verified payable date. Quarterly totals and issuer-aligned ETFIQ history do not support them as additional distributions, so both are excluded from the audited input. One matched amount conflict occurs on 2009-12-18 ($0.07760 Invesco vs $0.073 Yahoo). QQQ's only recorded split is 2-for-1 on 2000-03-20, before both the portfolio window and the Invesco ledger's first record, so no in-window QQQ split adjustment is needed.

### Reconciliation artifacts

- `phase1_distribution_reconciliation_summary.csv`
- `phase1_issuer_vs_yahoo_distribution_reconciliation.csv`
- `phase1_manifest.json`

The manifest records source-file and output-file SHA-256 hashes. Existing price extracts are from separate historical artifacts, not yet one immutable five-ETF input snapshot.

## 4. Confirmed audit findings

| ID | Severity | Finding | Required disposition |
|---|---|---|---|
| A-001 | Critical | The original exploratory backtest used an adjusted-open proxy rather than a position-level execution and cashflow ledger. | Remediated in the Phase 2A Rule A engine using reconstructed as-traded opening/closing prices and explicit share, cash, receivable, trade, and fee ledgers. |
| A-002 | High | Original exploratory engine omitted the initial purchase fee and first-session price movement. | Remediated: initial 100% SPY purchase is executed at the 2007-01-03 open, charged 5 bps, and first-session movement is included. |
| A-003 | High | The original QQQ output artifact omitted its exact five-ETF input snapshot. | Remediated: the 35,199-row snapshot is archived in the Library and included in the Phase 2A workflow artifact; source and extract hashes are recorded. |
| A-004 | High | Original daily output lacked position-level ledgers. | Remediated for the preliminary run: daily portfolio ledger, trade/event ledger, distribution-entitlement ledger, signal ledger, and run manifest have been produced and archived. |
| A-005 | High | QQQ has two secondary-corroborated events absent from the current Invesco API, one issuer-only event versus Yahoo, and one amount conflict. | Resolved for current input: 2010-06-25 $0.089 and 2011-12-27 $0.049 are excluded and preserved in a separate secondary-source exception ledger; 2020-09-21 $0.38824 issuer event is included. Reopen only if direct issuer/SEC evidence is later obtained. |
| A-006 | Medium | SPY, QQQ, XLP, and IEF have issuer-versus-Yahoo amount or event discrepancies. | Preserve source values separately; resolve material exceptions and use issuer records where supported. |
| A-007 | Medium | XLU issuer distribution values require a 0.5 pre-split share-basis factor for the 2025-12-05 2-for-1 split. | Apply and test the dated factor. |
| A-008 | Medium | The reported `one_way_turnover` is actually gross buys plus sells (sum of absolute weight changes). | Relabel gross turnover and report one-way turnover as half of gross. Cost calculation itself uses gross traded notional and 5 bps per side. |
| A-009 | Medium | Original exploratory signal export contained a partial December 2026 observation. | Remediated in the audit signal ledger: final completed signal is November 30, 2026; no December signal is emitted. |
| A-010 | Medium | RSI initialization needed reconciliation to the archived exploratory decisions. | Remediated for decision reproducibility: the original two-year pre-start warm-up is preserved; all 239 overlapping completed months reproduce both base and QQQ-lead decisions with zero mismatches. |
| A-011 | High | An intermediate trade/event ledger allocated rebalance fees using a price-column vector rather than the execution-date scalar, producing malformed per-trade fee cells while portfolio-level fee totals remained correct. | Remediated: use execution-date scalar; final workflow validates every initial purchase, rebalance, and distribution-reinvestment fee equals 5 bps of that trade's notional. Maximum per-row residual is approximately $0.0000000000114. |

## 5. Required audited data and accounting design

### Immutable input snapshot
Create one versioned extract for SPY, XLU, QQQ, IEF, and XLP containing at least:
- Date, ticker, open, high, low, close, volume.
- Source and source-specific price basis.
- Dividend action field and split action field.
- Exact retrieval timestamp, source URL/release identifier, byte count, and SHA-256 of the downloaded source and extracted file.
- Independent XNYS expected-session calendar and per-ticker completeness checks.

Yahoo OHLC in the canonical dataset is already split-adjusted and dividend-excluded. Never apply Yahoo splits twice. Preserve the raw source rows and all transformations.

### Issuer distribution ledger
Use official issuer distribution records as the primary cashflow evidence:
- SPY and XLU: State Street.
- QQQ: Invesco.
- IEF: iShares/BlackRock.
- XLP: State Street.

Reconcile ex-dates and amounts to the canonical action fields. Convert historical amounts to the same share basis as the execution prices using dated split factors. Preserve raw issuer values, normalized values, and exceptions separately.

### Position-level accounting engine
The audited engine must use actual split-adjusted, dividend-excluded opening and closing prices, with explicit distributions credited to the holders entitled to them. It must record:
- Beginning and ending shares by ETF.
- Cash and dividend receivables.
- Each buy and sell at the applicable next-session open.
- Gross buys, gross sells, turnover, and transaction cost per side.
- Distribution entitlement date, payable date, amount, share basis, and reinvestment treatment.
- Daily NAV and portfolio weights.

The distribution recognition and reinvestment convention must be written down and tested with synthetic cases, especially when a rebalance occurs on an ex-dividend date. Do not reuse the old three-asset explicit engine as if it were already validated for this five-ETF model.

### Signal reproduction
- Rebuild the monthly SPY/XLU ratio and 10-month comparison from the frozen specification.
- Rebuild 14-month Wilder RSI for QQQ and SPY.
- Preserve the original two-year pre-start RSI warm-up; full-history initialization is not substituted.
- Export only completed month-end signals and their next-session execution dates.
- Verify that no signal uses a partial month or data dated after its execution.

## 6. Audit sequence and acceptance gates

1. **Data snapshot and XNYS calendar validation** — passed for all five ETFs.
2. **Explicit distribution and position-level accounting engine** — implemented for a preliminary run; independent final sign-off remains open.
3. **Synthetic accounting tests** — eight accounting-core primitive tests passed previously; Rule A integration test passed in the Phase 2A workflow.
4. **Signal reproduction and partial-month/look-ahead checks** — passed: 239 overlapping completed months, zero base-signal mismatches, zero QQQ-lead mismatches, no partial December signal.
5. **Full historical rerun of this model and unchanged Candidate A control** — completed preliminarily under Rule A.
6. **Daily NAV and fee reconciliation** — passed mechanical checks: maximum NAV bridge residual approximately $0.0000000002; zero rows above $0.000001; trade-ledger fees reconcile to summary fees within floating-point tolerance.
7. **Final audit report and discrepancy register** — pending resolution/qualification of remaining issuer-data exceptions and independent final review.

A stage is not passed merely because a workflow succeeds. Every unresolved difference must be explained, corrected, or clearly qualified. Historical performance claims will remain exploratory until the raw-data rerun and independent reconciliation pass.

## 7. Out of scope

- No other QQQ weights or alternative strategies.
- No new indicators or parameter optimization.
- No higher trading-cost scenarios; 5 bps per traded side is fixed.
- No CNN Fear & Greed or GDELT work.
- No change to Candidate A's signal, 75% IEF / 25% XLP defensive allocation, or QQQ RSI overlay rules.

**Current conclusion:** The five-ETF price snapshot is pinned; the Rule A position-level engine has completed a preliminary full-period run; and signal, NAV, and fee checks pass. Distribution exceptions remain documented, so this is not yet an audit-passed performance conclusion.


## 8. Phase 1B — pinned five-ETF price snapshot and full-period reconciliation (2026-12-08)

### Immutable price snapshot captured

A GitHub Actions workflow downloaded the canonical source Parquet once, hashed it, extracted the five required ETFs, and validated each against the XNYS session calendar.

- Workflow run: `48131883038`; successful.
- Artifact: `16199848517`, ZIP SHA-256 `0701801bf819f9ed65e4d48d58e16df8a2a2db891ca7f55f14bbee71ba4afffc`.
- Artifact retention: 90 days; permanent archival remains required.
- Source Parquet: 236,489,492 bytes; SHA-256 `2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`.
- Retrieved: 2026-12-08 18:35:04 UTC; ETag `"0x8DF5504173FCC6A"`; Last-Modified `Tue, 08 Dec 2026 08:20:16 GMT`.
- Extracted file: `five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv`; 35,199 rows; 4,857,148 bytes; SHA-256 `96b28d03acfbf0f5044a2de74bc938965b7825c0c15f8dce345c8a8984585bd9`.
- The extract includes date, ticker, open, high, low, close, volume, adjusted close, dividend action, split action, and source.

| ETF | Rows | First row | Last row | Missing/extra XNYS sessions in portfolio window |
|---|---:|---|---|---:|
| SPY | 8,034 | 1995-01-03 | 2026-12-03 | 0 |
| XLU | 7,030 | 1998-12-22 | 2026-12-03 | 0 |
| QQQ | 6,978 | 1999-03-10 | 2026-12-03 | 0 |
| IEF | 6,127 | 2002-07-30 | 2026-12-03 | 0 |
| XLP | 7,030 | 1998-12-22 | 2026-12-03 | 0 |

Each ETF has all 5,012 expected XNYS sessions from 2007-01-03 through 2026-12-03. No duplicate ticker/date rows, null/nonpositive required OHLC fields, or missing volume values were found. The source OHLC is already split-adjusted and dividend-excluded; do not apply its split factors to prices a second time.

Split events identified:
- QQQ: 2-for-1 on 2000-03-20, before the portfolio window and before the Invesco ledger begins.
- XLU: 2-for-1 on 2025-12-05; convert pre-split issuer distributions by 0.5 to align with the split-adjusted OHLC basis.
- No split events in the source period for SPY, IEF, or XLP.

### Five-ETF distribution reconciliation

The Phase 1B reconciliation uses this single pinned price/action snapshot and the official issuer records. Results in the Phase 1B CSVs supersede the initial separate-artifact counts.

| ETF | Issuer events | Yahoo events | Date matches | Issuer-only | Yahoo-only | Largest matched amount difference |
|---|---:|---:|---:|---:|---:|---:|
| SPY | 79 | 79 | 79 | 0 | 0 | $0.003431 |
| QQQ | 81 | 82 | 80 | 1 | 2 | $0.004600 |
| IEF | 239 | 238 | 238 | 1 | 0 | $0.000500 |
| XLU | 79 | 79 | 79 | 0 | 0 | $0.000415 |
| XLP | 79 | 79 | 79 | 0 | 0 | $0.077590 |

### Official total-return versus Yahoo adjusted-close diagnostics

Using official issuer distributions converted to the same split-adjusted share basis, daily total returns were compared with the daily return implied by Yahoo adjusted close over the portfolio window.

| ETF | Mean absolute daily return difference | Maximum absolute daily return difference | Date of maximum |
|---|---:|---:|---|
| SPY | 0.000205 bps | 0.0736 bps | 2021-12-17 |
| QQQ | 0.0035 bps | 14.55 bps | 2020-09-21 |
| IEF | 0.0078 bps | 33.37 bps | 2026-12-01 |
| XLU | 0.0009 bps | 0.17 bps | 2010-12-17 |
| XLP | 0.0066 bps | 29.24 bps | 2009-12-18 |

With the two unsupported 2010-06-25 and 2011-12-27 QQQ secondary entries excluded, QQQ's largest adjusted-close mismatch is 19.63 bps on 2010-06-25; the separate 14.55-bps 2020-09-21 difference reflects the Invesco $0.38824 distribution missing from Yahoo's action field. SPY's 2021 amount and XLP's 2009 amount are independently corroborated in favor of issuer records; IEF's missing 2026 event is corroborated by three independent sources. These are Yahoo action-field omissions or amount errors, not unresolved issuer values in most cases. The final audit engine must use the reconciled issuer distribution ledger, not blindly inherit Yahoo adjusted close.

### QQQ unresolved events

- **2009-12-18:** Invesco $0.07760 versus Yahoo $0.073. Third-party historical listings also show approximately $0.0776; retain the Invesco issuer amount.
- **2010-06-25:** Yahoo-only $0.089. Some secondary histories list this date, but no verified issuer, record, or payable date was found. Exclude from the audited ledger.
- **2011-12-27:** Yahoo-only $0.049. Some secondary histories list this date, but no verified issuer, record, or payable date was found. Exclude from the audited ledger.
- **2020-09-21:** Invesco $0.38824 event absent from Yahoo. Use the issuer event.

Independent corroboration for the two omitted QQQ events:
- Finabase lists both 2010-06-25 and 2011-12-27: https://finabase.io/symbol/qqq/dividends
- DRIPCalc provides both events and reports payable dates: https://www.dripcalc.com/etfs/qqq/
- StocksPriceHistory separately lists 2011-12-27: https://stockspricehistory.com/quotes/QQQ/history/2010-12-27

These are secondary records, not a substitute for issuer confirmation.

Corroborating references for the QQQ exception investigation:
- Finabase QQQ distribution history: https://finabase.io/symbol/qqq/dividends
- SEC PowerShares QQQ Trust prospectus (2012): https://www.sec.gov/Archives/edgar/data/1067839/000110465912005092/a11-30095_1485bpos.htm

### Phase 1B files

- `phase1b_distribution_reconciliation_summary.csv`
- `phase1b_issuer_vs_yahoo_distribution_reconciliation.csv`
- `phase1b_official_total_return_vs_yahoo_adjclose_diagnostics.csv`
- `phase1b_manifest.json`

The extracted price snapshot was subsequently archived permanently, together with its sanitized manifest, calendar validation, and split event file, in `/Investment_Research/Independent_Audit_2026-12-08/Phase_2B_Final_OfficialOnly/`.


### QQQ secondary-source exception disposition

The earlier provisional QQQ ledger is superseded and must not be used. The audited input now contains only the 89 Invesco issuer API records available across the full history (81 events in the portfolio window and 8 in the two-year RSI warm-up). The two secondary-only claims are preserved separately in `research/audit/QQQ_secondary_unverified_distribution_exceptions.csv` and excluded from both signal total-return construction and portfolio cashflows:
- 2010-06-25: $0.089 per share. No separate Invesco event, record date, or payable date was found; issuer/SEC quarterly totals and ETFIQ history support the 2010-06-18 $0.08930 event instead.
- 2011-12-27: $0.049 per share. No separate Invesco event, record date, or payable date was found; the 2011 Q4 $0.26486 total reconciles to the issuer's $0.16052 December payment plus the $0.10434 September distribution paid in the quarter.

Some secondary histories list these dates, but the evidence is insufficient to book them as cash distributions. The official-only QQQ ledger is `research/audit/QQQ_official_distribution_ledger.csv`; the normalized five-ETF input is `research/audit/official_distributions_normalized.csv`. With the two unsupported entries excluded, QQQ's largest daily total-return versus Yahoo adjusted-close mismatch is again 19.63 bps on 2010-06-25; the separate 2020-09-21 mismatch reflects the $0.38824 Invesco event absent from Yahoo's action field.

### Accounting implementation

A proposed explicit-cashflow accounting policy is preserved at `research/audit/EXPLICIT_CASHFLOW_ACCOUNTING_POLICY.md`. It defines:
- Reconstructed as-traded execution prices (the source OHLC is split-adjusted; pre-split XLU OHLC must be multiplied by 2 before the 2025-12-05 split, with actual share count doubled on split date).
- Initial 100% SPY purchase at the 2007-01-03 open, with a 5-bps fee and first-session open-to-close return included.
- Ex-date dividend receivable based on prior-close shares; payable-date cash receipt; reinvestment at close into the then-current target allocation with a 5-bps purchase cost.
- Separate cash/receivable ledgers, fractional shares, gross buys/sells, and daily NAV bridge.
- Frozen Candidate A 10-month in-sample lookback and original two-year RSI warm-up; full-history RSI is diagnostic only.

Eight synthetic accounting primitive tests passed in GitHub Actions run `48133494584`. These validate isolated mechanics only; they do not constitute a full historical engine validation or portfolio backtest.


### Independent corroboration of distribution exceptions

- SPY 2021-12-17: StockAnalysis and TwelveData report $1.636431, matching SSGA rather than Yahoo's $1.633.
- QQQ 2009-12-18: MutualFund.com and Finabase report $0.0776, matching Invesco rather than Yahoo's $0.073.
- QQQ 2020-09-21: MutualFund.com and Finabase report $0.3882/$0.38824, matching Invesco's $0.38824 and confirming Yahoo's missing event.
- IEF 2026-12-01: StockAnalysis, Fidelity, and Finabase report approximately $0.305785 and a December 4 payment, matching iShares.
- XLP 2009-12-18: ETFIQ and MutualFund.com report $0.171410, matching SSGA rather than Yahoo's $0.249.
- QQQ 2010-06-25 $0.089 and 2011-12-27 $0.049: Some secondary histories (including Finabase, StocksPriceHistory, and Yahoo) list these dates, but the issuer and quarterly reconciliation do not support them as separate payable distributions. They are excluded from the audited input; secondary-source mentions are preserved as exceptions only.

References:
- SPY: https://stockanalysis.com/etf/spy/dividend/ ; https://twelvedata.com/markets/568728/etf/nyse/spy/historical-data/dividends
- QQQ: https://www.mutualfund.com/etf/qqq/dividends ; https://finabase.io/symbol/qqq/dividends
- IEF: https://stockanalysis.com/etf/ief/dividend/ ; https://digital.fidelity.com/prgw/digital/research/quote?symbols=IEF ; https://finabase.io/symbol/ief/dividends
- XLP: https://etfiq.com/funds/xlp/dividends ; https://www.mutualfund.com/etf/xlp/dividends


## 9. Phase 2B — user-approved Rule A and official-only explicit-cashflow audit (2026-12-08)

### Rule A is now frozen

The user selected **A: rebalance only when the model changes allocation states**.

- The only discrete states are 100% SPY, 100% QQQ, and defensive 75% IEF / 25% XLP.
- If the completed month-end signal selects the state already held, no trade occurs.
- Existing holdings drift naturally within a continuing state. There is no monthly or calendar-based weight restoration.
- At a state transition, the portfolio is moved to the new state's target allocation.
- Distributions are credited to shares held at the prior close on the ex-date. Cash is settled at the close of the first XNYS session on/after payable date and reinvested at the close into the current state's target holdings. This invests new cash but does not reset existing positions.
- Every buy and sell, including the initial purchase and distribution reinvestment, is charged 5 bps per traded side.
- Temporary distribution cash and receivables earn zero interest. No cash proxy is introduced.
- XLU is a signal input only and is never held in the portfolio.

This replaces any earlier implication that the defensive sleeve should be rebalanced to exact 75/25 weights at every month-end.

### Successful workflow and artifacts

- GitHub Actions run: `48138440255`; conclusion: success.
- Eight accounting primitive tests and two Rule A integration tests passed, including payable-date/state-transition timing and per-trade 5-bps assertions.
- Final official-only audit artifact: `16203620629`; ZIP SHA-256: `5caf45b9083d2dfd40cf87e06dd54b7fed7192bd3e61e8fe4af49713548ac1ef`.
- The artifact contains the pinned five-ETF input snapshot, daily portfolio ledger, trade/event ledger, distribution-entitlement ledger, monthly signal ledger, signal-reproduction check, summary, and run manifest.
- Permanent Library archive: `/Investment_Research/Independent_Audit_2026-12-08/Phase_2B_Final_OfficialOnly/`.
- The audit engine and Rule A integration tests are in `research/audit/audit_backtest_explicit_cashflow_portable.py` and `research/audit/test_rule_a_state_transition.py`. The final validated distribution-entitlement ledger includes the strategy identifier for every event.

### Signal reproduction

The audit reconstructed point-in-time monthly total-return indices from issuer distribution ledgers and preserved the original two-year pre-start RSI warm-up.

- 239 overlapping completed months compared with the archived exploratory signal export.
- Base Candidate A decisions: **0 mismatches**.
- QQQ-versus-SPY RSI leadership decisions: **0 mismatches**.
- Maximum absolute RSI difference: SPY 0.0009392; QQQ 0.1688423.
- No partial December 2026 signal was emitted. The last completed signal is November 30, 2026, with next-session execution December 1, 2026.

### Full-period official-only results

These are the final official-only position-level explicit-cashflow results under Rule A, 5 bps per traded side, $100,000 initial capital, and the same 5,012-session window. They are independently reproduced by a second full engine and by an independent ledger reconstruction. Final audit sign-off remains separate from this reproducibility result.

| Measure | Leading Candidate A control | Candidate A + 100% QQQ overlay |
|---|---:|---:|
| Ending value | $857,791.36 | $991,100.52 |
| CAGR | 11.3956% | 12.2065% |
| Maximum drawdown | -17.3169% | -19.2323% |
| Annualized volatility | 12.2568% | 14.1699% |
| Sharpe, risk-free rate = 0 | 0.9462 | 0.8883 |
| Allocation-state changes | 30 | 43 |
| Total transaction fees | $10,822.22 | $19,422.35 |
| Gross buys + sells | $21.64 million | $38.84 million |

The QQQ overlay ends with $133,309.16 more wealth than the unchanged Candidate A control, a 15.54% difference in terminal value and approximately 0.811 percentage points of additional CAGR. It also has a deeper maximum drawdown, higher volatility, and lower Sharpe.

Maximum drawdown dates:
- Candidate A control: peak April 29, 2011; trough August 8, 2011; recovered August 6, 2012.
- QQQ overlay: peak November 19, 2021; trough October 20, 2022; recovered December 8, 2023.

Average portfolio weights:
- Candidate A control: SPY 62.38%, IEF 28.27%, XLP 9.21%.
- QQQ overlay: SPY 21.28%, QQQ 41.15%, IEF 28.28%, XLP 9.21%.

### Mechanical accounting checks

- Initial 2007-01-03 SPY purchase charged $49.9750, corresponding to 5 bps of purchase notional.
- All trades and distribution reinvestments use 5 bps per traded side.
- Every trade-level fee is 5 bps of that trade's notional; the maximum per-row fee difference is approximately $0.0000000000114.
- Trade/event-ledger fee sums independently reconcile to summary fees; total fees equal 5 bps times gross buys plus gross sells.
- Maximum absolute daily NAV bridge residual is approximately $0.0000000002; zero daily rows exceed $0.000001.
- Terminal unpaid distribution receivables: $0 for both portfolios.
- The daily portfolio ledger, trade/event ledger, and distribution-entitlement ledger are retained separately.

### Interpretation and remaining limitations

The new result is materially different from the earlier exploratory $1.025 million QQQ-overlay result because the preliminary audit engine uses Rule A rather than repeated monthly rebalancing, charges the initial purchase, explicitly accounts for distributions and their reinvestment, and applies a position-level NAV bridge. Do not compare the two as if they were identical methodologies.

Eight accounting primitive tests and two Rule A end-to-end integration tests passed in workflow `48138440255`. The integration tests verify same-state signals do not rebalance and that a distribution payable on a state-transition date is unavailable to the opening rebalance, remains receivable after the ex-date holder sells, and is settled/reinvested at the close.

The independent ledger reconstruction is documented in `research/audit/INDEPENDENT_RECONSTRUCTION_RULE_A_2026-12-08.md`; all 14 checks passed. A second full simulation using a separate engine is documented in `research/audit/INDEPENDENT_SECOND_ENGINE_REPRODUCTION_RULE_A_2026-12-08.md`; the daily equity curves match within $0.00000000524, daily returns within 5e-11, and all allocation states and monthly decisions match.

Remaining audit work:
1. Retain the documented QQQ secondary-source exceptions as excluded unless direct issuer/SEC evidence is later obtained; retain the 2020-09-21 Invesco issuer event.
2. Complete the final audit discrepancy register and sign-off.

**Disposition:** Rule A is frozen for this audit. The official-only combined model has passed automated accounting checks, an independent ledger reconstruction, and a second full-engine reproduction. The QQQ secondary-only claims remain excluded and documented. This is not a strategy adoption decision and does not authorize replacing Leading Candidate A as the active model.


## 9. Phase 2A — first explicit-cashflow engine run (superseded by official-only QQQ correction; historical results only)

### Important correction before the accepted run

An initial engine prototype rebalanced to target weights at every month-end signal, even when the allocation state had not changed. The archived original strategy implementation only trades when the target allocation changes. This was detected by a Rule A state-transition integration test. The monthly-rebalance prototype results ($861,137.57 for Candidate A and $997,027.35 for the overlay) are superseded and must not be cited as audit results.

The corrected engine trades only on state transitions. It allows portfolio weights to drift while the target state remains unchanged, matching the original model logic. The original target-state change counts are reproduced: 30 transitions for Candidate A and 43 for the QQQ overlay.

### Signal reproduction

The issuer-ledger-derived, point-in-time total-return signal series was compared with the archived exploratory signal export over 239 overlapping completed months (January 2007 through November 2026):

- Candidate A SPY/XLU base-signal mismatches: **0**.
- QQQ-versus-SPY RSI leadership decision mismatches: **0**.
- Maximum absolute monthly RSI difference: SPY **0.00094** RSI points; QQQ **0.16884** RSI points.
- First valid Candidate A signal: **2007-11-30**; first execution: **2007-12-03**.
- Partial December 2026 signal: **not emitted**.
- Every signal execution occurs after its signal observation date.

The small RSI numeric differences reflect using the issuer-reconciled distribution series rather than the provider adjusted-close series. They did not change any monthly discrete allocation decisions over the overlap.

### Preliminary position-level performance

The first transition-only explicit-cashflow run uses $100,000 initial capital, an initial 100% SPY purchase at the 2007-01-03 open, 5 bps on that initial purchase, 5 bps on every allocation buy/sell, and 5 bps on every dividend-reinvestment purchase at payable-date close.

| Measure | Leading Candidate A control | Candidate A + 100% QQQ overlay |
|---|---:|---:|
| Ending value | $857,791.36 | $993,160.75 |
| CAGR | 11.3956% | 12.2182% |
| Maximum drawdown | -17.3169% | -19.2323% |
| Annualized volatility | 12.2568% | 14.1697% |
| Sharpe (zero risk-free rate) | 0.9462 | 0.8876 |
| Total trading costs | $10,822.22 | $19,422.35 |
| Allocation state changes | 30 | 43 |
| Open rebalance events | 30 | 43 |
| Average QQQ weight | 0.00% | 41.15% |

The QQQ overlay ends with $133,309.16 more wealth than the Candidate A control (+15.54%) and has a 0.811 percentage-point higher CAGR in this preliminary run. It also has a 1.915 percentage-point deeper maximum drawdown, higher volatility, and a lower zero-rate Sharpe ratio. This is a historical trade-off, not a conclusion that the overlay is superior on every risk measure.

Maximum drawdown episodes:
- Candidate A control: 2011-04-29 peak, 2011-08-08 trough, recovery 2012-08-06.
- QQQ overlay: 2021-11-19 peak, 2022-10-20 trough, recovery 2023-12-08.

The 11 frozen market-event windows have been recalculated from the new daily equity ledgers and are preserved in `event_window_returns.csv`. Selected peak-to-trough comparisons:
- Great Recession: Candidate A -3.99%; overlay -3.99%.
- 2015 correction: Candidate A -11.86%; overlay -11.09%.
- 2015–16 correction: Candidate A -1.02%; overlay -1.15%.
- 2018 Q4: Candidate A -7.17%; overlay -7.89%.
- 2022 bear market: Candidate A -14.06%; overlay -17.45%.
- COVID decline: Candidate A -1.37%; overlay -1.37%.

### Accounting validation

- Initial purchase appears as an explicit trade in the trade ledger.
- Initial 5-bps cost is $49.9750, deducted from the $100,000 contribution.
- Distribution entitlement is based on prior-close shares; a sale at ex-date open does not remove an already-earned receivable.
- Receivables are paid on payable date and reinvested at close into the then-current target allocation, with 5 bps on purchases.
- The XLU 2025-12-05 2-for-1 split is represented by doubling actual share count; the pre-split price series is reconstructed from split-adjusted OHLC.
- Daily NAV bridge maximum absolute residual: less than `3e-10` dollars; zero rows exceed `1e-6` dollars.
- Eight synthetic accounting primitive tests and the Rule A state-transition integration test pass locally. GitHub Actions full audit workflow adds checks for zero signal mismatches, no partial month, initial fees, transition-only trading, 22 event-window rows, and NAV bridge residuals.

### Interpretation and limitations

The corrected results are lower than the earlier exploratory output:
- Candidate A: $857,791.36 versus $886,913.76 previously (-3.28%).
- QQQ overlay: $993,160.75 versus $1,024,723.30 previously (-3.08%).

The main methodological changes are explicit initial-entry cost, explicit payable-date dividend cashflows and reinvestment purchase costs, reconstructed as-traded execution prices, issuer-ledger distributions, and the position-level share/cash/receivable ledger. The signal decisions themselves match the old export exactly over the completed-month overlap. This official-only run supersedes the previous run that had provisionally included two unsupported secondary QQQ events; excluding them changes overlay ending wealth by about $2,060, but does not change any monthly discrete signal decisions.

**The Phase 2A position-level engine run was reproduced successfully by GitHub Actions, but its QQQ input ledger was subsequently corrected; its performance numbers and trade ledger are superseded.** Workflow run `48136196527` succeeded; artifact `16203205115` (ZIP SHA-256 `e61491a11c07c67984e6c92ab81c92911d142352133dd1f525c267bd7513ee88`). The daily portfolio ledger, trade ledger, distribution entitlement ledger, monthly signal ledger, event-window returns, and summary JSON are byte-for-byte identical between the local run and the GitHub Actions run. The signal-check JSON differs only in the local versus workflow reference-file path; all 239-month counts, mismatches, and RSI-difference values are identical. All workflow checks passed: state-transition integration test, pinned source hash, calendar validation, signal reproduction, no partial month, initial fee, transition-only trading, 22 event-window rows, and daily NAV bridge.

**This is reproducible self-audit evidence, not final independent audit sign-off.** Remaining gates: a genuinely independent second implementation; fuller end-to-end synthetic tests; and external independent review of the data and accounting bridge. The two secondary-only QQQ claims are excluded and documented as exceptions; they do not enter the current audited input unless future issuer/SEC evidence is obtained. Do not describe the model as independently audited or validated for live investment use.


### Successful automated reproduction evidence

The latest full GitHub Actions run completed successfully:
- Workflow run: `48136196527`.
- Artifact: `16203205115`, 1,895,185 bytes.
- Artifact ZIP SHA-256: `e61491a11c07c67984e6c92ab81c92911d142352133dd1f525c267bd7513ee88`.
- The source CSV extracted by GitHub Actions has SHA-256 `96b28d03acfbf0f5044a2de74bc938965b7825c0c15f8dce345c8a8984585bd9`, matching the local archived snapshot.
- The following outputs are byte-for-byte identical between the local run and the GitHub Actions run: daily portfolio ledger, distribution entitlement ledger, event-window returns, monthly signal ledger, summary JSON, and trade/event ledger.
- The signal reproduction JSON differs only in the literal path to the archived reference CSV; all substantive values match exactly: 239 completed months, zero base-signal mismatches, zero QQQ-lead mismatches, and identical maximum RSI differences.
- Every workflow step passed, including the Rule A state-transition integration test and final NAV/signal acceptance checks.

This establishes that the current implementation is reproducible from the pinned inputs and committed code. It is not a second independent implementation because the workflow reruns the same code. A separate implementation remains an outstanding audit gate.


### Official-only QQQ input correction — 2026-12-08

The first successful workflow run used a provisional QQQ ledger that included two secondary-only records with unverified payable dates. That ledger is now superseded. The corrected audit input uses only Invesco issuer events. The two secondary claims are preserved in a separate exception CSV and excluded from the signal and cashflow series. The corrected local run retains zero discrete signal mismatches over 239 completed months; the QQQ RSI maximum numeric difference versus the archived exploratory export is 0.16883 points. Candidate A results are unchanged; the QQQ overlay ending value is revised to $991,100.52. A new GitHub Actions run is required to reproduce this official-only input before it becomes the current reproducible audit baseline.


### Official-only GitHub reproduction and test results

The latest full audit workflow completed successfully on 2026-12-08:
- Workflow run: `48139757056`.
- Artifact: `16203302133`, ZIP SHA-256 `12f0cc3962b2d4a40070195ef3e01e19e1465812ad9892ac968562b4f052df0f`.
- Input hashes: canonical Parquet `2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`; extracted price CSV `96b28d03acfbf0f5044a2de74bc938965b7825c0c15f8dce345c8a8984585bd9`; normalized official-only distribution input `08bfa62b8558937a38e822b18e68c11b87d56b97c846a9779cb17f8b87fd5c46); reference signal artifact `c614ab385a7f76f9a3d915aea0a56d4d6d116a8521c6da05f8b69d9193a63757`.
- Eight synthetic accounting primitive tests passed.
- Two Rule A end-to-end state-transition/payable-date integration tests passed.
- The workflow verified the 5-bps initial cost, numeric trade-level fees, transition-only rebalancing, zero discrete signal mismatches, no partial month, 22 event-window rows, and NAV bridge residual below $1e-6.
- Local and GitHub output files are byte-for-byte identical for all material CSV outputs and summary JSON. The signal-check JSON differs only in the local versus workflow reference-file path.

The latest daily NAV bridge maximum absolute residual is approximately $0.0000000002, with zero rows exceeding $0.000001. The trade ledger's rebalance fees and dividend-reinvestment fees reconcile to 5 bps of each trade's notional; the initial SPY purchase fee is $49.9750125.

### Remaining audit work

The current result is now reproducible, but it is not yet an independent third-party audit. The principal remaining work is:
1. Build a genuinely independent second implementation, preferably from the written specification and source inputs without copying the first engine's functions.
2. Reconcile every monthly signal, allocation transition, trade, distribution entitlement, cashflow, daily NAV, and summary metric between the two implementations.
3. Expand synthetic end-to-end tests around split dates, ex-date sales, payable-date transitions, multiple simultaneous distributions, and terminal receivables.
4. Have an independent reviewer inspect the data-source hierarchy, corporate-action handling, execution assumptions, code, and outputs.


### Phase 2B fee-ledger correction and independent reconstruction

A row-level audit found that an intermediate version of the trade/event ledger used a price-column vector rather than the execution-date scalar when allocating rebalance fees to individual ETF trades. Portfolio-level fees and NAV were correct, but the affected row-level fee cells were malformed. The engine was corrected to use the execution-date price, and the final workflow now asserts that every initial purchase, rebalance trade, and distribution reinvestment has a fee equal to 5 bps of its own notional. The final run passes this assertion; the maximum per-row difference is approximately $0.0000000000114.

The official-only input excludes the two secondary-only QQQ claims. This produces the authoritative preliminary overlay result of **$991,100.52**, not the earlier provisional-event result of $993,160.75. The earlier provisional-event run is retained only for provenance and is superseded.

The independent reconstruction is saved in `research/audit/INDEPENDENT_RECONSTRUCTION_RULE_A_2026-12-08.md` and in the Library archive. It recalculates the summary from saved ledgers without calling the backtest engine. All 14 independent checks pass. The independent reconstruction is not a second full portfolio simulation from raw data; source-exception disposition and final audit sign-off remain open.


## 10. Phase 3 — independent second implementation

A second engine was built independently in `research/audit/independent_second_implementation.py`. It does not import or call the primary engine. It uses a separate monthly signal construction path and a bisection-based transaction-cost solver rather than the primary engine's iterative solver.

The second engine independently reconstructs:
- Monthly SPY/XLU total-return ratio signals.
- 14-month Wilder RSI for SPY and QQQ.
- Next-session execution dates.
- Initial SPY purchase and 5-bps cost.
- Allocation transitions only when the target state changes.
- Ex-date distribution entitlement, payable-date cash, and reinvestment.
- Position shares, daily cash, receivables, daily NAV, and event-window returns.

### Independent reconciliation results

| Comparison | Result |
|---|---:|
| Completed monthly signals compared | 239 |
| Base-signal mismatches | 0 |
| QQQ leadership mismatches | 0 |
| Base-signal missingness mismatches | 0 |
| Daily portfolio rows compared | 10,024 |
| Maximum daily NAV difference | $0.0000000091 |
| Trade rows compared | 1,883 |
| Missing/extra trade keys | 0 |
| Maximum trade-notional difference | $0.0000000087 |
| Maximum trade-fee difference | $0.0000000000024 |
| Distribution entitlement rows compared | 1,114 |
| Missing/extra distribution keys | 0 |
| Payable-date/payment-session mismatches | 0 |
| Event-window rows compared | 22 |
| Event-window key mismatches | 0 |
| Maximum peak-to-trough return difference | Less than (5\times10^{-16}) |

The second engine's ending values, CAGR, drawdowns, recovery dates, volatility, Sharpe ratios, state-change counts, and fees match the primary engine within floating-point tolerance. Individual share balances differ by less than (4\times10^{-11}) shares. The final GitHub Actions artifact contains both engines' ledgers and the full reconciliation JSON.

This is a genuinely separate implementation and a strong internal cross-check. It is not an external third-party review, and both implementations still share the same frozen source data and written model specification.

### Current audit conclusion

The historical official-only results are now reproducible from pinned inputs in two separate implementations. The full automated workflow also passes the eight synthetic accounting primitive tests and two Rule A end-to-end integration tests.

The remaining work is narrower:
1. Expand synthetic edge-case coverage for multiple simultaneous distributions, split/ex-date interactions, and terminal unpaid receivables.
2. Prepare the complete evidence package for an independent reviewer to inspect the source hierarchy, written specification, code, assumptions, and outputs.

Do not describe this as a third-party audit opinion or as evidence of guaranteed future performance.
