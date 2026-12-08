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
| XLU | 79 | 79 | All dates match | All within $0.000415 after split-basis conversion |
| IEF | 239 | 238 | Yahoo misses one issuer event | Matched amounts within $0.0005 |
| XLP | 79 | 79 | All dates match | One material conflict |
| QQQ | 81 | Not yet reconciled | Pending price/action extract | Pending |

### Specific exceptions

**SPY — 2021-12-17:** Yahoo reports $1.633 per share; State Street reports $1.636431. The difference is $0.003431. Retain the issuer value as the provisional authoritative amount and preserve the discrepancy for final reconciliation.

**XLU — 2025-12-05 split:** XLU underwent a 2-for-1 split. The State Street workbook's historical pre-split distribution amounts must be multiplied by 0.5 to align with the already split-adjusted Yahoo price basis. After this conversion, all 79 dates match and the maximum amount difference is $0.000415. Do not apply the split to Yahoo OHLC a second time.

**IEF — 2026-12-01:** The iShares ledger contains a $0.305785 distribution absent from Yahoo's action field. Use the issuer amount in the cashflow ledger.

**XLP — 2009-12-18:** State Street reports $0.171410; Yahoo reports $0.249. The $0.077590 conflict is material. Preserve both source values; use the issuer value provisionally.

**QQQ:** The Invesco official ledger contains 89 total events from 2003-12-24 through 2026-09-21, including 81 events inside the portfolio window. It has no duplicate ex-dates or missing ex-dates/amounts. The corresponding canonical Yahoo QQQ daily price/action extract and split-basis reconciliation are still required.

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
| A-003 | High | The exact five-ETF input snapshot and source Parquet hash are not included in the original QQQ output artifact. | Produce and hash one immutable five-ETF OHLC/action snapshot. |
| A-004 | High | Daily output contains equity and target weights but no auditable share, cash, receivable, trade, distribution, and fee ledgers. | Produce position-level daily and transaction ledgers. |
| A-005 | High | QQQ official distribution ledger has not yet been reconciled to canonical QQQ action fields and split history. | Complete QQQ price/action and share-basis reconciliation. |
| A-006 | Medium | SPY and XLP have material issuer-versus-Yahoo amount conflicts; IEF has one omitted Yahoo distribution. | Use issuer amounts, retain exceptions, and document their treatment. |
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

1. **Data snapshot and corporate-action reconciliation** — pending.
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

**Current conclusion:** The saved exploratory performance statistics are reproducible from the saved daily output, but the underlying data, execution, and accounting are not yet independently audit-ready. No audited performance conclusion is being made at this stage.
