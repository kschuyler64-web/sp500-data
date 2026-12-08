# Theory 3 — Volatility Expansion: Weekly VIX Exit Overlay

**Date:** 2026-12-08  
**Status: EXCLUDED in tested form.** Leading Candidate A remains frozen and unchanged.

## Question

Does weekly VIX expansion provide a timely exit warning before Candidate A's risk-on-to-defensive transitions, and does the predeclared VIX rule improve the portfolio?

## VIX data validation

- Primary: CBOE daily VIX history.
- Independent cross-check: FRED VIXCLS.
- 9,332 overlapping daily observations matched exactly: maximum absolute difference 0.00 VIX points; median 0.00; zero observations differed by more than 0.01.
- No missing CBOE observations on the 5,012 XNYS sessions from 2007-01-03 through 2026-12-03.
- CBOE history included 34 dates after the 2005 indicator warm-up that were not SPY trading sessions (mostly exchange holidays); these were excluded from weekly feature construction. Weekly observations use the actual last SPY session of each week.
- Price Parquet SHA-256: `2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`.
- CBOE raw CSV SHA-256: `ed206c6bbe61fbb2fb21c634110d6da2914536db1855611ca3ffb1f08f44402a`.
- FRED raw CSV SHA-256: `03fa53d5fd67a71b5da09d9d00ad3168bbdb7c3cf75ca0ab7c02d1a2a96db3f4`.

## Predeclared definitions

Primary portfolio trigger, carried forward from the user's earlier rule definition:
- Weekly VIX close rises more than 25% over three weekly observations.
- Current weekly VIX close must be at least 18.
- At Candidate A signal month M, use the latest actual weekly VIX observation on or before prior completed month-end M-1.
- Trigger only if Candidate A is otherwise risk-on; exit to 75% IEF / 25% XLP at the next common XNYS open.
- No reentry authority; remain defensive until Candidate A itself produces a defensive signal; a later Candidate A risk-on signal reenters.

Diagnostics (not portfolio triggers):
- Weekly VIX close.
- Percentage above the 20-week VIX SMA.
- Acute spike in prior eight weeks: weekly VIX close >=30 or >=50% above its 20-week SMA.
- Two consecutive weekly VIX declines.

## Event-study results

Same Candidate A event/control sample:
- 14 risk-on-to-defensive exits.
- 15 defensive-to-risk-on entries.
- 124 continuing-risk-on controls.
- 75 continuing-defensive controls.

| Feature | Exit AUC | Unadjusted p |
|---|---:|---:|
| Weekly VIX close | 0.510 | 0.455 |
| VIX 3-week change | 0.470 | 0.644 |
| VIX % above 20-week SMA | 0.590 | 0.136 |

The primary trigger was present before 2/14 exits and 13/124 continuing-risk-on controls: precision 13.3%, recall 14.3%, false-positive rate 10.5%, odds ratio 1.42, Fisher p=0.467.

An acute spike in the prior eight weeks occurred before 4/14 exits and 20/124 controls: precision 16.7%, recall 28.6%, false-positive rate 16.1%, Fisher p=0.207.

Two consecutive weekly VIX declines occurred before only 2/15 reentries, versus 20/75 continuing-defensive controls. No diagnostic was compelling; p-values are unadjusted and the event counts are small.

## Portfolio results

Period 2007-01-03–2026-12-03; 5,012 common XNYS sessions; $100,000 initial capital; 5 bps per traded side. Same adjusted-open proxy and execution convention as Candidate A.

| Metric | Candidate A control | VIX expansion overlay |
|---|---:|---:|
| Ending value | $886,913.76 | $429,659.47 |
| CAGR | 11.5825% | 7.5948% |
| Maximum drawdown | -17.3093% | -17.3093% |
| Annualized volatility | 12.2837% | 10.2671% |
| Sharpe, rf=0 | 0.9553 | 0.7656 |
| One-way turnover | 60 | 58 |
| Allocation changes | 30 | 29 |
| Defensive sessions | 1,880 | 3,018 |
| Overlay trigger exits | 0 | 5 |
| Latched monthly decisions | 0 | 50 |

The unchanged Candidate A control reproduced at $886,913.7566, only $0.0034 below the prior reference.

The overlay reduced ending wealth by $457,254.28 (51.56%) and CAGR by 3.99 percentage points. It reduced volatility but did not improve maximum drawdown. It triggered five exits and remained latched for 50 monthly decisions, producing 3,018 defensive sessions versus 1,880 for Candidate A.

Across 11 selected correction windows, the overlay improved one (2018 Q4), worsened one slightly (2022), and was effectively unchanged in nine. It missed the 2018 volatility shock and did not change Candidate A's worst full-sample drawdown.

## Decision

**Exclude the weekly VIX expansion overlay in the tested form.** The primary VIX trigger did not meaningfully distinguish exit events from controls, and the actual portfolio test sacrificed substantial compounding without reducing maximum drawdown. Do not optimize the 25% threshold, alter the VIX floor, or invent a separate reentry rule. Candidate A remains unchanged.

## Reproducibility

- Script: `research/volatility_expansion_exit_overlay.py`; final script commit `0cf59c8da7761371f2b00b7028dfaed9fa2fa82d`.
- Workflow: `.github/workflows/volatility-expansion-exit-overlay.yml`; direct release URL update commit `75e3f17285ce8d659384b900d5a1c70aace4ea1f`.
- Successful run: `48108330552`.
- Artifact: `16189036801`; ZIP SHA-256 `631a0f7cbe9641fe5b88c213b266097fcb4fd21f715bb8f882a17a6ccf1a517a`; 515,991 bytes; expires 2027-03-08.
- Artifact includes raw CBOE and FRED CSVs, source hashes, normalized daily/weekly VIX, source cross-check, event study metrics/events, portfolio summary, daily equity, monthly decisions, correction windows, methodology, and output hashes.
- Full artifact and key outputs are stored in ChatGPT Library under `/Investment_Research/`.
