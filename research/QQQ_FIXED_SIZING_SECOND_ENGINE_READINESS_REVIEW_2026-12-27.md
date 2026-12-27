# Independent second-engine readiness review — 2026-12-27

## Purpose

Continue the fixed-sizing audit without changing frozen Candidate A or Candidate B, and without treating the first engine's output ledgers as independent source inputs.

## Repository inspection

Reviewed:
- `research/audit/independent_second_implementation.py`
- `research/audit/qqq_partial_sizing_explicit_cashflow.py`
- `research/audit/official_distributions_normalized.csv`
- `research/audit/extract_five_etf_snapshot.py`
- `.github/workflows/qqq_partial_sizing_explicit_cashflow.yml`

The normalized issuer distribution source header is:
`ticker,ex_date,payable_date,amount_as_traded,share_basis_factor_to_split_adjusted,amount_split_adjusted,evidence_status,source,audit_note`.

The current explicit-cashflow workflow downloads the canonical price snapshot, reads that normalized source directly, and produces the four fixed-sizing strategies. It does not run the independent second engine.

## Findings: why the current second engine is not yet an independent fixed-sizing audit

1. **Sizing states are not implemented.** The second engine's `state_weights()` supports only 100% SPY, 100% QQQ, and 75% IEF / 25% XLP. It cannot represent 25% or 50% QQQ allocations.
2. **Only two portfolio paths are run.** Its main routine runs Candidate A and the 100% QQQ overlay, not the 25% and 50% challengers.
3. **Its distribution input is suitable for source ingestion, but its current run is not wired into CI.** The reader uses the normalized source's `amount_as_traded`, `amount_split_adjusted`, and `payable_date` columns. The signal builder uses split-adjusted distribution amounts; the portfolio cashflow simulator uses as-traded distribution amounts. This distinction must be preserved.
4. **The existing reconciliation compares against first-engine ledgers.** That is appropriate as an output comparison after an independent run, but the independent engine must first read the normalized source file itself and construct its own entitlement and payable schedules. It must not seed its event schedule from `distribution_entitlement_ledger.csv`.
5. **The source OHLC basis needs to remain explicit.** The snapshot extractor documents that OHLC is split-adjusted and dividend-excluded. The accounting engine reconstructs pre-split XLU as-traded prices and applies the XLU split to shares. Distribution amounts must be matched to that reconstructed share/price basis exactly once.
6. **The signal builder needs a controlled comparison.** The independent engine currently builds total-return signal series from split-adjusted close plus `amount_split_adjusted`. It must be compared against the frozen archived monthly signal ledger before any portfolio result is accepted. Any signal mismatch is a stop condition, not something to tune away.

## Required implementation before calling the audit complete

- Extend the independent engine to target exactly four frozen states: Candidate A, 25% QQQ, 50% QQQ, and 100% QQQ, with the same Candidate A defensive allocation and the same QQQ RSI leadership rule.
- Keep the independent fee solver and independently calculate all trades, shares, entitlements, receivables, payable dates, reinvestments, and daily NAV from the raw normalized issuer distribution file.
- Add synthetic transition tests for SPY to 25%, 25% to 50%, 50% to SPY, SPY to defensive, defensive to 25%, and transitions involving the 100% overlay. Verify target weights, cash closure, fee bridge, and NAV conservation.
- Run through the existing pinned price snapshot and distribution source; record SHA-256 hashes for both.
- Compare monthly signals first, then reconcile all daily portfolio rows, trades, distribution entitlements, payable sessions, and event-window results against the primary engine.
- Preserve the full independent outputs and a run manifest as a workflow artifact. The workflow should be triggered by explicit manual dispatch or by changes to the independent audit files; it should not silently change the frozen model definitions.

## Acceptance criteria

The second engine must independently ingest the official normalized distribution source and price snapshot; produce all four portfolio paths; pass synthetic transition tests; have no material signal, daily NAV, holdings, trade, distribution, or event-window mismatches; and retain scripts, hashes, logs, and outputs. Only then should the fixed-sizing historical comparison be described as fully independently audited.

## Current conclusion

The fixed-sizing portfolio results remain strongly reproduced by a separate local portfolio calculation, but that calculation reused the first engine's normalized distribution-event schedule. This review does not upgrade the results to a complete source-to-portfolio independent audit. No allocation rule is changed, and no challenger is promoted.
