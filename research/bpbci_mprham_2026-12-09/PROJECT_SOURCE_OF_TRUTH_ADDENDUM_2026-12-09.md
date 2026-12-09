# Project Source-of-Truth Addendum — 2026-12-09

This addendum supersedes only the active research-status paragraph in the Dec 7 `PROJECT_SOURCE_OF_TRUTH.md`; it does not change any frozen investment model specification.

## Current active independent research branch

**BPBCI early-entry research integrated with Market Pattern Recognition / Historical Analog analysis** is now the active experimental research thread.

Objective: determine whether point-in-time price, breadth and buying-pressure sequences can distinguish durable recoveries from failed bounces, and whether historical analogs provide useful incremental information beyond price-only and unconditional historical baselines.

BPBCI remains an early-entry research project. Do not turn it into an exit-warning system. Do not adopt a BPBCI trigger, pattern cluster, or analog forecast as a live allocation rule without explicit user authorization.

## Frozen models remain unchanged

Leading Candidate A remains frozen:
- Monthly SPY adjusted-close / XLU adjusted-close ratio versus 10 completed calendar months earlier.
- Ratio rising: 100% SPY.
- Ratio equal/lower: 75% IEF / 25% XLP.
- Completed month-end signal, next common XNYS open.
- 5 bps per traded side.

The separate 100% QQQ risk-on overlay remains a challenger, not adopted. Neither frozen model is modified by BPBCI or pattern research.

## Current BPBCI / pattern state

- Canonical data: `sp500_breadth_v21.csv` and `five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv`; see Dec 8 master handoff for Library IDs, ranges, hashes and provenance.
- BPBCI v1 breadth and breadth-plus-volume daily flags were reconstructed with zero mismatches against the stored signal ledger (81 and 10 daily flags).
- First point-in-time milestone audit showed that 3% above running low and first close above 5-day SMA are observable but can be followed by new lows; BPBCI cohorts are sparse and exploratory.
- Trough-plus-N cluster snapshots are retrospective only. A new threshold-anchored sequence analog diagnostic uses the first observable -5% drawdown from running ATH and snapshots at +5/+10/+20 sessions.
- First snapshot-based and threshold-anchored analog tests did not show consistent improvement over the simple prior-event median. No pattern model or BPBCI rule is adopted.

## Next task

Evaluate recovery persistence/failure outcomes using the threshold-anchored point-in-time snapshots:
- subsequent lower low / revisit of prior low;
- sustained reclaim of 20/50/200-day moving averages;
- breadth persistence or deterioration;
- distinguish gradual recoveries from thrust-driven recoveries;
- compare pattern+BPBCI with price-only and unconditional historical baselines.

Keep chronology strict and prevent same-event leakage. Do not mine thresholds or introduce new indicator families.

## Permanent records

Use `/Investment_Research/` as the Library archive and the GitHub fork `kschuyler64-web/sp500-data` as version-controlled source. Dec 9 artifacts are in `BPBCI_MPRHAM_CONTINUITY_ADDENDUM_2026-12-09_v1_2.md` and the experiment reports/manifests listed there. No GitHub commit for Dec 9 work has been verified.