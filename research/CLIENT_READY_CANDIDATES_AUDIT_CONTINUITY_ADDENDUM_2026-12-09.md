# Client-Ready Candidates — Audit Continuity Addendum
**Date:** 2026-12-09

This record supplements (and does not erase) the historical project handoffs. The current authorized task is independent validation and operational preparation of two client-ready challengers. The December 9 explicit-cashflow comparison is the controlling comparison for the latest user discussion.

## Current candidates
- Candidate A: frozen Candidate A + 4%/1% early-entry + `vol20_declining_3d`.
- Candidate B: frozen Candidate A + QQQ100 monthly RSI overlay + 4%/1% early-entry + `vol20_declining_3d`.
- Candidate A and Candidate A+QQQ100 remain unchanged controls. No live model adoption is implied.

## Controlling explicit-cashflow comparison
Library report: `/Investment_Research/Final_Comparison_2026-12-09/FINAL_COMPARISON_REPORT.md`
Package: `/Investment_Research/Final_Comparison_2026-12-09/FINAL_CANDIDATE_A_QQQ_EARLY_ENTRY_EXPLICIT_CASHFLOW_AUDIT_2026-12-09.zip`

5,012 common XNYS sessions, 2007-01-03–2026-12-03; $100,000 initial NAV; 5 bps per traded side.

| Arm | Ending NAV | CAGR | Max DD |
|---|---:|---:|---:|
| A control | $857,791 | 11.40% | -17.32% |
| A + 4%/1% + volatility gate | $1,005,837 | 12.29% | -17.32% |
| A+QQQ100 control | $991,101 | 12.21% | -19.23% |
| A+QQQ100 + 4%/1% + volatility gate | $1,158,628 | 13.09% | -19.24% |
| SPY buy-and-hold | $740,778 | 10.58% | -55.09% |
| QQQ buy-and-hold | $1,798,835 | 15.62% | -53.40% |

The cashflow replay mechanically reconciled (maximum NAV bridge residual $4.66e-10; zero terminal receivables; no negative share balances; controls matched archived official-only run8 within 1e-8). However, it replayed previously saved daily target weights. It did not independently rebuild the early-entry state machine, and it did not independently verify every issuer distribution record. Results remain in-sample.

## Exact volatility gate recovered
From `technical_factor_filter_manifest_v1.json` and `run_technical_factor_filter_test_v1.py`:
`vol = spy.pct_change().rolling(20).std(ddof=1) * sqrt(252)`; gate is `vol < vol.shift(3)` at completed daily close. If false when the rebound trigger first fires, defer entry and continue evaluating while the rebound trigger remains valid. This is an exposure-delay/throttle condition, not a proven durable-rebound predictor.

## Recovered code and unresolved dependency
The Library file `corrected_spy_only_whipsaw_reentry_v2_2026-12-09.zip` was materialized and inspected. It contains `run_fast_reentry_portfolio_corrected_v2.py`, daily path, trade ledger, summary, report, and manifest. It confirms dynamic pre-entry holdings snapshots, temporary 50% SPY plus 50% of saved holdings, exact restoration on failure, no QQQ during early entry, completed-close signals, and next-session-open execution. Its documented preferred configuration was 3%/1%, so do not confuse it with the later 4%/1% filtered arm.

The technical-factor script reads `run_whipsaw_parameter_grid_v1.py`, whose SHA-256 in the manifest is `69631b80c53a0d277fbbed6ca5d93cc89cb83f7035d6096d65cfa03a5e92a1a7`. This exact source was not located in the Library search/list or current GitHub main / whipsaw V2 branch during this recovery. Independent reconstruction is therefore still outstanding. Search historical Library folders and artifacts for that exact file/hash before recreating it.

Technical-factor output hashes in its manifest:
- Daily target/weight output: `d4de178d1f9f757f8d62ae4a5da2498b4a0f5d4b29aeeb1eb03d93b0c0ca1476`
- Trade ledger: `c73889aca92012c22d30acf990d6e50c2bc26d40bdc8f6f33ee65e4b75d6c4f1`
- Event readings: `75dbe53a260ed74edbc16671e0c219dd5964103a6f41cf0cc23a16939056d61d`

## Repository state observed
Fork: `kschuyler64-web/sp500-data`; upstream: `Johnbrick123/sp500-data`. Branches observed: `main`, `cnn-leading-candidate-one`, `research/bpbci-mprham-2026-12-09`, `research/daily-weekly-ratio-timing-2026-12-08`, `research/frozen-ae-input-validation`, `research/isolated-breadth-v21`, `research/public-sentiment-prototype`, `research/whipsaw-spy-only-v2-2026-12-09`, `xlu-research-test`, and this audit-continuity branch.

Heads verified during recovery: main `a2281cefb27102e30d40f2d24c3ab5cdbffc20b0`; BPBCI/MPRHAM `394f6989c5edb8711e641623c929965cc139871a`; daily-weekly ratio `e60712b88d8e84371b580ba551cd6abc4a0b3d51`; whipsaw V2 `e6abdb714b09a18cbc114c8dfca1ebe347a76338`. Other branch heads must be rechecked before use. The whipsaw V2 branch has no recorded Actions run/artifact for its report.

## Next work
1. Recover the exact missing `run_whipsaw_parameter_grid_v1.py` from Library or prior artifacts.
2. Independently reconstruct both candidate signal paths from raw inputs and written rules.
3. Compare every daily weight, state transition, entry, reversal, rearm, and monthly override against archived paths.
4. Rebuild cashflow accounting from independently generated weights and reconcile to the December 9 report.
5. Only then finalize daily allocation reporting; distinguish last confirmed holdings, latest completed signal, pending next-session trade, and post-trade target.

Preserve frozen rules. Do not restart archived research. Keep adjusted-open proxy results separate from explicit cashflow results. Do not claim independent validation, out-of-sample proof, statistical significance, or live-trading validation until actually established.