# Second-Engine Applicability Review — Fixed QQQ Sizing Audit
**Date:** 2026-12-21  
**Status:** Completed repository inspection; fixed-sizing second-engine run still pending

## Question
Does the repository already contain a genuinely independent second portfolio implementation that validates the December 18 fixed 25% / 50% / 100% QQQ explicit-cashflow comparison?

## Finding
The repository contains `research/audit/independent_second_implementation.py`, a separate implementation that uses a bisection-based fee solver and independent monthly signal construction. Its retained Rule A report, `research/audit/INDEPENDENT_SECOND_ENGINE_REPRODUCTION_RULE_A_2026-12-08.md`, documents successful reproduction of Candidate A and the 100% QQQ overlay through 2026-12-03. Daily NAV, return, fee, cash, receivable, share and allocation differences were within numerical precision.

That earlier validation is **not** a second-engine validation of the December 18 fixed-sizing artifact. The later artifact covers 2007-01-03 through 2026-12-14 and includes 0%, 25%, 50% and 100% QQQ weights. Its run manifest explicitly says independent second implementation remains outstanding. The independent second-engine source currently encodes only 0% and 100% QQQ states, so its old passed result cannot be carried forward to 25% and 50%.

## Important implementation opportunity
The two engines are structurally close enough to make a controlled extension feasible:
- The first engine already parameterizes `qqq_weight` and runs 0%, 25%, 50% and 100%.
- The independent engine already has separate signal construction, separate fee-solving logic (bisection), and position-level distribution accounting.
- The independent engine must be extended with 25% and 50% target weights and unambiguous target-state identifiers so a 25%↔50% weight change always triggers a rebalance even though both states have both SPY and QQQ holdings.
- The second run must consume the same pinned December 14 price snapshot and exact normalized issuer distribution ledger as the primary run, including the same treatment of the two quarantined secondary-only QQQ claims.
- Reconcile daily NAV, returns, fees, shares, weights, cash, receivables, transaction rows, distribution entitlements, event windows, and signal decisions. Include synthetic tests for 25%→50%, 50%→25%, QQQ-lead loss, and Candidate A risk-off transitions.

## Decision
No fixed-sizing result is promoted or changed by this inspection. The first-engine fixed-sizing table remains the supported preliminary comparison. The 25% QQQ challenger remains promising but not independently validated. The next audit task is to extend the independent engine—not to tune the model—and run all four sizing states on identical inputs.

## Relevant records
- Primary fixed-sizing report: `research/QQQ_PARTIAL_SIZING_EXPLICIT_CASHFLOW_REPORT_2026-12-18.md`
- Independent engine: `research/audit/independent_second_implementation.py`
- Earlier independent reproduction record: `research/audit/INDEPENDENT_SECOND_ENGINE_REPRODUCTION_RULE_A_2026-12-08.md`
- VIX dynamic-result correction: `research/QQQ_VIX_CONDITIONAL_SIZING_AUDIT_CORRECTION_2026-12-21.md`
