# Settled Candidates — Original Run Recovery Status

**Review date:** 2026-12-27  
**Controlling register:** `research/SETTLED_CANDIDATES_CONTROL_REGISTER.md`  
**Repository:** `kschuyler64-web/sp500-data`

## Executive finding

The Settled Candidates control register is present and clearly identifies the intended models. However, the original December 10, 2026 run that reportedly produced $1,005,837 for Candidate A and $1,158,628 for Candidate B has **not yet been recovered as a complete, reproducible source-to-portfolio package**.

A material implementation distinction was identified during this review:

1. `research/client_ready_daily_report/run_client_ready_daily_allocation_report.py` contains a daily state machine for the 4% SPY rebound / declining 20-session volatility / 1% reversal overlay, in addition to the monthly SPY/XLU regime and Candidate B QQQ RSI overlay.
2. `research/audit/audit_backtest_explicit_cashflow_portable.py`, used by `.github/workflows/candidate_a_qqq_full_audit.yml`, does **not** implement that early-entry state machine in its monthly signal construction or `target_weights` function. Its portfolio simulation changes targets only from monthly signal rows. The workflow's second implementation independently reproduces this monthly model.
3. The daily-report script was first committed on December 15, 2026 (commit `8ec4470d2b804ff71cca4c075f1e6025e592432b`), after the reported December 10 result. It therefore cannot, by itself, establish the exact December 10 backtest implementation or its result.

Consequently, the successful audit of the monthly-only engine cannot be cited as independent validation of the December 10 early-entry Settled Candidates. Nor can the daily-report implementation be assumed to be the exact December 10 historical backtest implementation merely because its rules resemble the control register.

## Verified repository evidence

### Controlling specification

- `research/SETTLED_CANDIDATES_CONTROL_REGISTER.md`
- Settled Candidate A: monthly SPY/XLU 10-month relative-strength regime; defensive 75% IEF / 25% XLP; early-entry on SPY close at least 4% above the armed running low, conditional on 20-session annualized volatility being below its value three sessions earlier; 50% shift from saved defensive holdings into SPY; reverse to saved holdings after SPY closes below 99% of entry fill; rearm only after a new lower close.
- Settled Candidate B: inherits Candidate A and applies 100% QQQ instead of SPY only when monthly Wilder RSI(14) of QQQ strictly exceeds SPY during risk-on.
- Shared cost assumption: 5 bps per traded side; completed close signal; next eligible XNYS open execution.

### Daily report implementation

- File: `research/client_ready_daily_report/run_client_ready_daily_allocation_report.py`
- Initial introduction: commit `8ec4470d2b804ff71cca4c075f1e6025e592432b`, dated 2026-12-15.
- Subsequent fixes to pending-state reporting: commits `dadd31f78fcfc3d72c6eb01ad314cf854d1a003b` and `fc4f4e0f9cb4db06a7a736abf42bf3d4663e5e87`.
- The script builds daily state and event ledgers for A and B, but it is a current allocation/status script, not a historical portfolio performance engine. It explicitly does not calculate NAV, shares, fees, or portfolio cashflows.
- Workflow: `.github/workflows/client-ready-daily-allocation-report.yml`.

### Monthly-only historical audit implementation

- Primary engine: `research/audit/audit_backtest_explicit_cashflow_portable.py`.
- Second engine: `research/audit/independent_second_implementation.py`.
- Workflow: `.github/workflows/candidate_a_qqq_full_audit.yml`.
- The primary engine's `make_signals` computes the monthly SPY/XLU ratio and monthly QQQ/SPY RSI leadership. Its `target_weights` function selects SPY, QQQ, or defensive IEF/XLP. There is no 4% rebound trigger, declining-volatility gate, early-entry allocation, 1% reversal, or lower-close rearm in that audited portfolio simulation.
- This audit is valid evidence for the monthly-only model it actually implements, not for the early-entry Settled Candidates.

## Historical figures — status unchanged

The control register records the December 10 report as having stated:

| Model | Reported ending value | Reported CAGR | Reported max drawdown |
|---|---:|---:|---:|
| Settled Candidate A | $1,005,837 | 12.29% | -17.32% |
| Settled Candidate B, QQQ overlay | $1,158,628 | 13.09% | -19.24% |
| Candidate B unfiltered diagnostic | $1,137,853 | 12.99% | -22.62% |

These values remain **historically reported, not independently reproduced in this recovery review**. Do not overwrite them with results from a different strategy or engine.

## Recovery gaps

The following December 10 artifacts have not yet been identified and pinned:

- exact historical performance-engine source code and commit SHA;
- exact input price/action/distribution snapshots and hashes used by that run;
- exact configuration and initialization/warm-up rules;
- historical daily state and event ledgers for early entries, reversals, and monthly overrides;
- trade, distribution entitlement/payment, cashflow, and daily NAV ledgers;
- run summary and complete audit/reconciliation report;
- original report and workflow run/artifact identifiers.

The repository contains later daily-report and monthly-only audit implementations, but neither alone closes these gaps.

## Required recovery procedure

1. Search repository history and retained Actions artifacts for the December 10 run, especially around the original client-ready model A/B workflow and the early-entry/volatility-gated implementation.
2. Recover the original source and inputs without rewriting them. Record original commit, artifact/run IDs, and SHA-256 hashes.
3. Inspect whether the original backtest truly applied the early-entry state machine to both A and B and whether B's QQQ overlay was active only in the specified monthly risk-on state.
4. Reproduce the reported results from the recovered immutable inputs, using the original conventions first. Do not silently "fix" any implementation differences.
5. Build a separate independent source-to-portfolio implementation that includes the early-entry state machine and explicit issuer distributions. Compare monthly signals, daily states, event dates, trades, distribution cashflows, fees, and NAV.
6. Only after exact reproduction and independent reconciliation should the $1,005,837 / $1,158,628 figures be promoted from "historically reported" to "independently reproduced."

## Governance

Settled Candidate A and B remain the only controlling models for research and daily client-ready allocation reports. This recovery work exists solely to restore and validate their provenance. It does not authorize a model change, replacement, or expansion of the research scope.
