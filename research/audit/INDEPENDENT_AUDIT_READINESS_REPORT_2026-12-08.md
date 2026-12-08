# Independent Audit Readiness — Leading Candidate A with 100% QQQ Overlay

**Audit opened:** 2026-12-08  
**Status:** Phase 1 completed in part; audit is not yet passed  
**Subject:** Frozen Leading Candidate A with the 100% QQQ-when-leading risk-on overlay  
**Portfolio window:** 2007-01-03 through 2026-12-03  
**Initial capital:** $100,000  
**Trading cost:** 5 basis points per traded side on every trade, including the initial purchase  
**Scope restriction:** No alternative strategies, indicators, parameter optimization, or higher-cost sensitivity cases.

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
- Apply 5 bps to each side of every transaction.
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

**QQQ:** The Invesco API ledger contains 81 events in the portfolio window. Against the pinned Yahoo snapshot, 80 dates match, one Invesco event is absent from Yahoo (2020-09-21, $0.38824), and two Yahoo events are absent from the Invesco API ledger (2010-06-25, $0.089; 2011-12-27, $0.049). Further review of multiple independent dividend-history providers shows both dates as distinct events, with reported payable dates of June 30, 2010 and December 29, 2011, respectively. The 2010 event is therefore not treated as a duplicate of the June 18 issuer event. The two 2010/2011 events remain provisionally included pending issuer/SEC confirmation. One matched amount conflict occurs on 2009-12-18 ($0.07760 Invesco vs $0.073 Yahoo). QQQ's only recorded split is 2-for-1 on 2000-03-20, before both the portfolio window and the Invesco ledger's first record, so no in-window QQQ split adjustment is needed.

### Reconciliation artifacts

- `phase1_distribution_reconciliation_summary.csv`
- `phase1_issuer_vs_yahoo_distribution_reconciliation.csv`
- `phase1_manifest.json`

The manifest records source-file and output-file SHA-256 hashes. Existing price extracts are from separate historical artifacts, not yet one immutable five-ETF input snapshot.

## 4. Confirmed audit findings

| ID | Severity | Finding | Required disposition |
|---|---|---|---|
| A-001 | Critical | Existing backtest uses `adjusted_open = raw_open * adjusted_close / raw_close`, not an actual-price position-level execution and cashflow ledger. | Replace for audited rerun. |
| A-002 | High | Existing engine starts with 100% SPY but charges no initial purchase cost. First daily return is set to zero. | Rebuild initial entry at first session open, charge 5 bps, and include first-session price movement. |
| A-003 | High | The original QQQ output artifact omitted its exact five-ETF input snapshot. | Partially remediated: a single 35,199-row snapshot and source Parquet SHA-256 are now captured in workflow artifact 16199848517. Permanently archive the extracted CSV and manifest before the 90-day artifact expires. |
| A-004 | High | Daily output contains equity and target weights but no auditable share, cash, receivable, trade, distribution, and fee ledgers. | Produce position-level daily and transaction ledgers. |
| A-005 | High | QQQ reconciliation reveals one issuer-only event, two Yahoo-only events, and one amount conflict. | Obtain issuer evidence for the 2011-12-27 $0.049 event and resolve the 2010-06-25 apparent duplicate before finalizing the QQQ cashflow ledger. |
| A-006 | Medium | SPY, QQQ, XLP, and IEF have issuer-versus-Yahoo amount or event discrepancies. | Preserve source values separately; resolve material exceptions and use issuer records where supported. |
| A-007 | Medium | XLU issuer distribution values require a 0.5 pre-split share-basis factor for the 2025-12-05 2-for-1 split. | Apply and test the dated factor. |
| A-008 | Medium | The reported `one_way_turnover` is actually gross buys plus sells (sum of absolute weight changes). | Relabel gross turnover and report one-way turnover as half of gross. Cost calculation itself uses gross traded notional and 5 bps per side. |
| A-009 | Medium | Monthly signal export contains a December 31, 2026 observation despite source prices ending December 3. | Exclude or mark incomplete final month; it must never generate a signal or trade. |
| A-010 | Medium | RSI uses a two-year pre-start warm-up without a documented comparison to full available history. | Recalculate RSI from full available history and verify all in-sample leadership decisions. |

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
- Use full available history for RSI initialization; retain the original Candidate A in-sample warm-up convention unless the user separately authorizes a change.
- Export only completed month-end signals and their next-session execution dates.
- Verify that no signal uses a partial month or data dated after its execution.

## 6. Audit sequence and acceptance gates

1. **Data snapshot and XNYS calendar validation** — captured and passed for all five ETFs; issuer distribution exceptions remain open.
2. **Explicit distribution and position-level accounting engine** — pending.
3. **Synthetic accounting tests** — pending; these validate mechanics only.
4. **Independent signal implementation and look-ahead checks** — pending.
5. **Full historical rerun of this model and its unchanged Candidate A control** — pending.
6. **Independent reconstruction of portfolio statistics from the daily ledger** — pending.
7. **Final audit report and discrepancy register** — pending.

A stage is not passed merely because a workflow succeeds. Every unresolved difference must be explained, corrected, or clearly qualified. Historical performance claims will remain exploratory until the raw-data rerun and independent reconciliation pass.

## 7. Out of scope

- No other QQQ weights or alternative strategies.
- No new indicators or parameter optimization.
- No higher trading-cost scenarios; 5 bps per traded side is fixed.
- No CNN Fear & Greed or GDELT work.
- No change to Candidate A's signal, 75% IEF / 25% XLP defensive allocation, or QQQ RSI overlay rules.

**Current conclusion:** The five-ETF price snapshot and calendar coverage are now pinned and pass the first integrity checks. Distribution exceptions remain open, and the underlying execution/accounting engine has not yet been independently rebuilt. The saved exploratory performance statistics are reproducible from the saved daily output only; no audited performance conclusion is being made.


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

Adding the two independently corroborated 2010-06-25 and 2011-12-27 QQQ distributions reduces QQQ's maximum adjusted-close mismatch from 19.63 bps to 14.55 bps; the remaining largest difference is the Invesco 2020-09-21 $0.38824 distribution missing from Yahoo's action field. SPY's 2021 amount and XLP's 2009 amount are independently corroborated in favor of issuer records; IEF's missing 2026 event is corroborated by three independent sources. These are Yahoo action-field omissions or amount errors, not unresolved issuer values in most cases. The final audit engine must use the reconciled issuer distribution ledger, not blindly inherit Yahoo adjusted close.

### QQQ unresolved events

- **2009-12-18:** Invesco $0.07760 versus Yahoo $0.073. Third-party historical listings also show approximately $0.0776; retain the issuer amount provisionally.
- **2010-06-25:** Yahoo-only $0.089. Multiple independent sources list this as a separate event with a June 30, 2010 payable date, in addition to the June 18 issuer event. Treat as a provisionally corroborated event, not a duplicate; obtain official issuer/SEC confirmation.
- **2011-12-27:** Yahoo-only $0.049. Multiple independent sources list this as a distinct event with a December 29, 2011 payable date. Treat as provisionally corroborated; obtain official issuer/SEC confirmation.
- **2020-09-21:** Invesco $0.38824 event absent from Yahoo. Use the issuer event provisionally.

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

The extracted price snapshot is currently retained in the 90-day Actions artifact. Permanent archival of the extracted CSV, snapshot manifest, calendar validation, and split event file is still an open task.


### QQQ provisional distribution ledger

A provisional reconciled QQQ ledger has now been created with 83 events in the portfolio window: 81 Invesco API records plus two separately labeled secondary-corroborated events:
- 2010-06-25: $0.089 per share, payable 2010-06-30.
- 2011-12-27: $0.049 per share, payable 2011-12-29.

Both events appear independently in Yahoo Finance, Finabase, DRIPCalc, and StocksPriceHistory. They are treated as distinct distributions, not duplicates. They remain flagged as provisional because direct issuer/SEC confirmation has not yet been obtained. The ledger is `research/audit/QQQ_provisional_reconciled_distribution_ledger.csv`, SHA-256 `667a6e393ee8ddf5ffe77d52e5507d6acddab0851cf91cbfff241c7b64f2502e`. Updated QQQ total-return diagnostic file is preserved in Phase 1B outputs. The maximum daily QQQ total-return versus Yahoo adjusted-close difference is now 14.55 bps on 2020-09-21, reflecting the $0.38824 Invesco distribution absent from Yahoo's action field.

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
- QQQ 2010-06-25 $0.089 and 2011-12-27 $0.049: Finabase, DRIPCalc, StocksPriceHistory, and Yahoo independently list these as separate events. They remain provisionally included pending direct issuer/SEC confirmation.

References:
- SPY: https://stockanalysis.com/etf/spy/dividend/ ; https://twelvedata.com/markets/568728/etf/nyse/spy/historical-data/dividends
- QQQ: https://www.mutualfund.com/etf/qqq/dividends ; https://finabase.io/symbol/qqq/dividends
- IEF: https://stockanalysis.com/etf/ief/dividend/ ; https://digital.fidelity.com/prgw/digital/research/quote?symbols=IEF ; https://finabase.io/symbol/ief/dividends
- XLP: https://etfiq.com/funds/xlp/dividends ; https://www.mutualfund.com/etf/xlp/dividends
