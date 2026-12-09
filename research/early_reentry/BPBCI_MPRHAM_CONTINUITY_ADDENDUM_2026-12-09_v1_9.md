# BPBCI / Recovery Re-entry Continuity Addendum v1.9
**Date:** 2026-12-09

## New work completed
A reproducible first event-level diagnostic was run for early SPY recovery re-entry and the Monday Gap-Up Suspension Rule.

### Sample and method
- Canonical SPY daily OHLC/adjusted-close data through 2026-12-03.
- 39 historical drawdown/recovery windows; overlapping windows unioned; one two-session episode excluded; 38 episodes analyzed.
- 5 bps per traded side.
- Close signals, next-session open fills.
- Triggers: 3% above running low and close-cross above 5-session SMA.
- Reversal treatments: none, close below actual entry fill, close below 99% of actual entry fill.
- Monday Gap-Up Suspension Rule: suspend Friday close sell signal only when following Monday opens above Friday close; require a fresh completed close sell signal afterward.

### Key results
- Exact-entry reversal materially reduced mean episode returns and produced many repeated exits: 105 exits for the +3% trigger and 201 for the 5-day SMA trigger.
- 1% buffered reversal preserved more participation than exact-price reversal, but remained churn-heavy.
- Monday gap-up suspension modestly improved mean event-level sleeve returns in this sample: +0.09 pp (+3%/exact), +0.20 pp (+3%/1% buffer), +0.58 pp (SMA/exact), +0.30 pp (SMA/1% buffer).
- The Monday exception suspended 7–19 Friday sell signals, depending on trigger/stop.
- March 2026 case MP038: 5-day SMA entered Mar 26, reversed Mar 27, and re-entered Apr 1; +3% running-low trigger signaled Apr 1 and entered Apr 2. No Monday gap-up suspension occurred in that episode.

### Critical limitations
This is an event-window SPY-sleeve diagnostic, not a continuous portfolio backtest. No defensive return is assigned while the sleeve is out. No CAGR, ending portfolio value, or maximum drawdown is claimed. A conservative historical reentry control was not reconstructed and was not invented. Event recovery endpoints are retrospective measurement boundaries only, never live signal inputs.

### Next step
Before full portfolio metrics, specify a common defensive holding / return convention for the capital outside SPY, then run a continuous chronological simulation. Do not alter Leading Candidate A, its QQQ overlay, or the frozen testing protocol. No rule is adopted from this preliminary diagnostic.

### Artifacts
- `EARLY_REENTRY_MONDAY_GAPUP_FIRST_TEST_2026-12-09.md`
- `early_reentry_monday_gapup_event_study_v1.py`
- `early_reentry_monday_gapup_event_results_v1.csv`
- `early_reentry_monday_gapup_summary_v1.csv`
- `early_reentry_monday_gapup_trade_ledger_v1.csv`
- `early_reentry_monday_gapup_manifest_v1.json`
