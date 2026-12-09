# BPBCI / Market Pattern Research Continuity Addendum v1.5

Date: 2026-12-09

## Current research status

Completed **Market Pattern Conditional Persistence Analysis v1** using the existing threshold-anchored +5/+10/+20-session snapshots after the first close at least 5% below the running all-time SPY high.

### Definitions
- Breadth persistence: at least two of % above 20-, 50-, and 200-day averages rising over the preceding 5- or 20-session window.
- Both-horizons-positive: breadth score >=2 on both 5- and 20-session windows.
- Both-horizons-negative: breadth score <=1 on both windows.
- Price follow-through: positive 5-session SPY return and positive return since threshold at snapshot.
- Volume comparison: verified-volume observations only; positive when the 3-session advancing-volume share is higher than its value five sessions earlier.
- Outcomes only use complete 20/60/120-session windows.

### Key results, 60-session outcome

At +5 sessions (36 events):
- All: >1% lower-low rate 47.2%.
- Breadth both horizons positive: 18.8% (16 events).
- Breadth both horizons negative: 75.0% (4 events).
- Positive price follow-through: 23.8% (21 events); without it 80.0% (15 events).

At +10 sessions (31 events):
- All: >1% lower-low rate 45.2%.
- Breadth both horizons positive: 33.3% (18 events).
- Mixed breadth: 70.0% (10 events).
- Positive price follow-through: 8.3% (12 events); without it 68.4% (19 events).

At +20 sessions (24 events):
- All: >1% lower-low rate 37.5%.
- Breadth both horizons positive: 12.5% (8 events).
- Breadth both horizons negative: 75.0% (4 events).
- Positive price follow-through: 27.3% (11 events); without it 46.2% (13 events).

Interpretation: simultaneous breadth improvement across short and intermediate windows is descriptively associated with fewer subsequent lower lows in this sample. Price follow-through is also strongly associated with lower failure rates, but it is price-derived and not independent confirmation. Small cohorts, overlapping stages from the same events, and descriptive subgrouping prevent causal or significance claims. Volume comparison did not show a stable directional result across stages/horizons. No thresholds were optimized.

## Files saved

Library `/Investment_Research/`:
- `MARKET_PATTERN_CONDITIONAL_PERSISTENCE_ANALYSIS_2026-12-09.md`
- `market_pattern_conditional_persistence_v1.py`
- `market_pattern_conditional_persistence_manifest_v1.json`
- `market_pattern_conditional_persistence_snapshot_ledger_v1.csv`
- `market_pattern_conditional_persistence_summary_v1.csv`
- `market_pattern_conditional_persistence_sample_audit_v1.csv`

GitHub branch `research/bpbci-mprham-2026-12-09` includes report, script, and manifest. No merge to main.

## Next step

Conduct a chronology-aware, event-level validation of the candidate persistence conditions. Avoid using the same event across training and evaluation. Compare simple breadth persistence, price follow-through, and their combination against the unconditional same-stage baseline, using only earlier fully matured events and fixed definitions. Report event counts and uncertainty; no rule adoption.

## Frozen constraints

Leading Candidate A and its separate QQQ overlay remain unchanged. The Flawed testing protocol remains frozen. No CNN/GDELT, archived side tests, or changes to the investment model. No BPBCI trigger has been adopted.