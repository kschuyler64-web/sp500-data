# Audit Recovery Addendum — Original Whipsaw Engine Recovered
**Date:** 2026-12-09  
**Scope:** Source recovery and parity check for the frozen Client-Ready Candidate A and B paths. No model rules changed.

## 1. Exact original engine recovered
The previously missing `run_whipsaw_parameter_grid_v1.py` was found inside the Library archive:
`/Investment_Research/whipsaw_parameter_grid_first_pass_v1.zip`

- Archive size: 4,969,547 bytes.
- Archive SHA-256: `3da2f958bf0baf107cd684eaa9990dcb232bac40425c92000f4809e228820603`.
- Extracted engine size: 10,321 bytes.
- Extracted engine SHA-256: `69631b80c53a0d277fbbed6ca5d93cc89cb83f7035d6096d65cfa03a5e92a1a7`.
- This exactly matches the missing source hash recorded in `technical_factor_filter_manifest_v1.json`.

This resolves the exact-source recovery dependency. It does not by itself constitute an independent implementation audit.

## 2. Technical-filter outputs verified against the explicit-cashflow replay
The Library archive `TECHNICAL_FACTOR_EARLY_ENTRY_FILTER_TEST_2026-12-09.zip` was materialized and inspected.

- Archive size: 2,904,942 bytes.
- Archive SHA-256: `cd1bc41eb50ccf4620afdf936b1e24bc3402dadccd46d6a16ddf98e12f7ebddb`.
- `technical_factor_filter_daily_v1.csv` size: 11,854,724 bytes; SHA-256 `d4de178d1f9f757f8d62ae4a5da2498b4a0f5d4b29aeeb1eb03d93b0c0ca1476`.
- `technical_factor_filter_trade_ledger_v1.csv` size: 125,110 bytes; SHA-256 `c73889aca92012c22d30acf990d6e50c2bc26d40bdc8f6f33ee65e4b75d6c4f1`.

The December 9 explicit-cashflow replay script explicitly reads `technical_factor_filter_daily_v1.csv` for both 4%/1% + `vol20_declining_3d` arms and reads `technical_factor_filter_trade_ledger_v1.csv` for early-entry/reversal event counts. The cashflow package manifest lists the same technical-filter daily file as a source-weight input. The archived file hashes match the technical-filter manifest.

Therefore, the two selected early-entry weight paths in the final explicit-cashflow comparison are confirmed to have come from the archived technical-filter daily output, not from a newly reconstructed state machine.

## 3. Exact-engine rerun parity check
The recovered original engine was executed against the archived five-ETF input, with the exact completed-close volatility gate applied at the same entry hook used by the original technical-filter script:
`vol = SPY.pct_change().rolling(20).std(ddof=1) * sqrt(252)`; gate `vol < vol.shift(3)`.

For each model (Candidate A and Candidate A+QQQ100), the rerun produced 5,012 observations covering 2007-01-03 through 2026-12-03.

- Dates: exact match to archived filtered path.
- SPY, QQQ, IEF, and XLP daily target weights: exact match on every row (maximum absolute difference 0; zero mismatches).
- Daily returns: maximum absolute difference approximately `9.99e-17`.
- Recomputed equity/NAV: maximum absolute difference approximately `2.33e-10`, attributable to floating-point operation order; no economically meaningful difference.
- Both models: 33 early entries, 25 reversals, 885 early-exposure sessions; Monday suspension OFF.

This verifies that the archived daily weight paths are reproducible from the recovered original engine and the documented volatility-gate modification. It is a reproduction using the same original code lineage, not an independent reimplementation.

## 4. Cashflow replay provenance
The final explicit-cashflow archive was also inspected. Its manifest identifies:
- Engine: position-level explicit distribution cashflow replay from frozen audited daily weights.
- Source weights: `fast_reentry_portfolio_daily_corrected_v2.csv` and `technical_factor_filter_daily_v1.csv`.
- Sample: 5,012 sessions, 2007-01-03–2026-12-03.
- Starting capital: $100,000.
- Trading costs: 5 bps per traded side.
- 12 arms.
- Maximum NAV bridge residual: `4.656612873077393e-10`.
- Zero rows above the $0.000001 bridge tolerance.
- Maximum weights-plus-receivables reconciliation error: `4.440892098500626e-16`.
- All distribution accruals paid; no negative shares; control NAVs reproduce archived run8 within 1e-8; 3%/1% weights match corrected V2.

The cashflow replay is now traceable to the exact archived weights and original engine lineage. The independent state-machine rebuild and independent cashflow reconstruction remain outstanding.

## 5. Remaining audit work
1. Independently implement the state machine from the written rules, without importing or copying the original engine implementation.
2. Compare every daily state and target weight against the exact-engine reproduction, including monthly overrides, running-low updates, 4% rebound trigger, volatility-gate deferrals, buffered reversal, reset, and rearm.
3. Rebuild explicit distribution cashflow accounting from the independently generated weights and reconcile it to the December 9 final comparison.
4. Only after those checks, finalize and test the daily allocation report.

No candidate has been adopted as a live strategy. No parameter optimization or archived research branch has been reopened.