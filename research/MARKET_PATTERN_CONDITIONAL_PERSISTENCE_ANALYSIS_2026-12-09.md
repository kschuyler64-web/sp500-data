# Market Pattern Conditional Persistence Analysis v1

Date: 2026-12-09

## Scope and predeclared definitions

Used the existing threshold-anchored snapshots at +5, +10, and +20 sessions after first close at least 5% below the running all-time high. Outcomes are assessed over 20/60/120 subsequent sessions, using only complete horizons. Event-stage is the unit; the same event is not treated as independent across snapshot stages in interpretation.

Breadth persistence is described without fitting thresholds: a positive score means at least two of the three breadth measures (% above 20-, 50-, and 200-day averages) rose over the preceding 5 or 20 sessions. “Both horizons positive” requires both scores >=2; “both negative” requires both scores <=1. Price follow-through means both 5-session SPY return and return since threshold are positive at snapshot. Volume comparisons are limited to verified-volume snapshots and compare the change in the 3-session advancing-volume share against its value 5 sessions earlier.

## Findings

### Snapshot +5 sessions
- 20-session outcome: all 36 events; >1% lower-low 44.4%; revisit-low 66.7%; 20d-SMA reclaim 72.2%; breadth both horizons positive 16 events; >1% lower-low 18.8%; revisit-low 43.8%; 20d-SMA reclaim 87.5%; breadth both horizons negative 4 events; >1% lower-low 75.0%; revisit-low 100.0%; 20d-SMA reclaim 50.0%; price follow-through positive 21 events; >1% lower-low 19.0%; revisit-low 52.4%; 20d-SMA reclaim 90.5%.
- 60-session outcome: all 36 events; >1% lower-low 47.2%; revisit-low 69.4%; 20d-SMA reclaim 100.0%; breadth both horizons positive 16 events; >1% lower-low 18.8%; revisit-low 50.0%; 20d-SMA reclaim 100.0%; breadth both horizons negative 4 events; >1% lower-low 75.0%; revisit-low 100.0%; 20d-SMA reclaim 100.0%; price follow-through positive 21 events; >1% lower-low 23.8%; revisit-low 57.1%; 20d-SMA reclaim 100.0%.
- 120-session outcome: all 36 events; >1% lower-low 58.3%; revisit-low 77.8%; 20d-SMA reclaim 100.0%; breadth both horizons positive 16 events; >1% lower-low 31.2%; revisit-low 62.5%; 20d-SMA reclaim 100.0%; breadth both horizons negative 4 events; >1% lower-low 100.0%; revisit-low 100.0%; 20d-SMA reclaim 100.0%; price follow-through positive 21 events; >1% lower-low 42.9%; revisit-low 66.7%; 20d-SMA reclaim 100.0%.

### Snapshot +10 sessions
- 20-session outcome: all 31 events; >1% lower-low 32.3%; revisit-low 48.4%; 20d-SMA reclaim 71.0%; breadth both horizons positive 18 events; >1% lower-low 11.1%; revisit-low 27.8%; 20d-SMA reclaim 88.9%; breadth both horizons negative 3 events; >1% lower-low 33.3%; revisit-low 66.7%; 20d-SMA reclaim 33.3%; price follow-through positive 12 events; >1% lower-low 8.3%; revisit-low 25.0%; 20d-SMA reclaim 83.3%.
- 60-session outcome: all 31 events; >1% lower-low 45.2%; revisit-low 58.1%; 20d-SMA reclaim 100.0%; breadth both horizons positive 18 events; >1% lower-low 33.3%; revisit-low 38.9%; 20d-SMA reclaim 100.0%; breadth both horizons negative 3 events; >1% lower-low 33.3%; revisit-low 66.7%; 20d-SMA reclaim 100.0%; price follow-through positive 12 events; >1% lower-low 8.3%; revisit-low 33.3%; 20d-SMA reclaim 100.0%.
- 120-session outcome: all 31 events; >1% lower-low 58.1%; revisit-low 64.5%; 20d-SMA reclaim 100.0%; breadth both horizons positive 18 events; >1% lower-low 44.4%; revisit-low 44.4%; 20d-SMA reclaim 100.0%; breadth both horizons negative 3 events; >1% lower-low 100.0%; revisit-low 100.0%; 20d-SMA reclaim 100.0%; price follow-through positive 12 events; >1% lower-low 33.3%; revisit-low 50.0%; 20d-SMA reclaim 100.0%.

### Snapshot +20 sessions
- 20-session outcome: all 24 events; >1% lower-low 16.7%; revisit-low 41.7%; 20d-SMA reclaim 87.5%; breadth both horizons positive 8 events; >1% lower-low 0.0%; revisit-low 0.0%; 20d-SMA reclaim 100.0%; breadth both horizons negative 4 events; >1% lower-low 0.0%; revisit-low 75.0%; 20d-SMA reclaim 75.0%; price follow-through positive 11 events; >1% lower-low 0.0%; revisit-low 27.3%; 20d-SMA reclaim 90.9%.
- 60-session outcome: all 24 events; >1% lower-low 37.5%; revisit-low 50.0%; 20d-SMA reclaim 100.0%; breadth both horizons positive 8 events; >1% lower-low 12.5%; revisit-low 12.5%; 20d-SMA reclaim 100.0%; breadth both horizons negative 4 events; >1% lower-low 75.0%; revisit-low 75.0%; 20d-SMA reclaim 100.0%; price follow-through positive 11 events; >1% lower-low 27.3%; revisit-low 36.4%; 20d-SMA reclaim 100.0%.
- 120-session outcome: all 24 events; >1% lower-low 54.2%; revisit-low 58.3%; 20d-SMA reclaim 100.0%; breadth both horizons positive 8 events; >1% lower-low 12.5%; revisit-low 12.5%; 20d-SMA reclaim 100.0%; breadth both horizons negative 4 events; >1% lower-low 100.0%; revisit-low 100.0%; 20d-SMA reclaim 100.0%; price follow-through positive 11 events; >1% lower-low 45.5%; revisit-low 45.5%; 20d-SMA reclaim 100.0%.

## Interpretation and limitations

This is a descriptive conditional analysis, not a validated predictive model or portfolio backtest. Event-stage cohorts are small and overlap across stages. Breadth states are descriptive groupings, not optimized cutoffs. The “price follow-through” condition is itself price-derived, so it is a price-only comparator rather than independent confirmation. Volume results are restricted to verified coverage and should not be generalized to the full sample. No statistical significance or causal claim is made.

No BPBCI trigger is adopted. No frozen investment model or testing protocol is changed.

## Files

- `market_pattern_conditional_persistence_v1.py`
- `market_pattern_conditional_persistence_snapshot_ledger_v1.csv`
- `market_pattern_conditional_persistence_summary_v1.csv`
- `market_pattern_conditional_persistence_sample_audit_v1.csv`