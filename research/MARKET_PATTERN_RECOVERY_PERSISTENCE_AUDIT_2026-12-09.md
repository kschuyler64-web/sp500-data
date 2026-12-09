# Market Pattern Recovery Persistence and Failure Audit v1

## Scope and predeclared definitions

Evaluates observable snapshots at +5, +10 and +20 SPY sessions after first close at least 5% below the running all-time adjusted-close high. This is descriptive event research, not a trading strategy.

- Raw lower low: any subsequent adjusted close below the lowest close observed from threshold date through snapshot date.
- Material lower low: any subsequent close below 99% of that path low (>1% lower).
- Low revisit: any subsequent close within 1% of the path low.
- Sustained SMA reclaim: five consecutive closes strictly above the 20-, 50-, or 200-session SMA, measured within 20/60/120 sessions.
- Early thrust: first five sessions after threshold include a close at least 3% above threshold-date close. Other episodes are gradual/no-thrust.
- Breadth changes: exact-date snapshot to +5/+20 sessions; no fill/interpolation.
- Volume: reported only if snapshot has VERIFIED directional volume and >=95% directional-active coverage.

## Data and cautions

Snapshot rows analyzed: 279; unique events: 37. The same event can contribute up to three snapshots, so snapshot counts are not independent episode counts. Horizons truncated by the Dec 3, 2026 data edge are flagged. Early-thrust label uses only information available by +5 sessions and is fixed across that event’s snapshots.

The 39-event retrospective library supplies event grouping only; future trough/recovery labels are not used as features. SMA calculations use the full SPY trading calendar. Breadth is joined on exact date.

## Key results by stage and horizon

Rates below are descriptive; always inspect sample sizes and unique events.

### +5 sessions

| Horizon | Complete events | Complete snapshots | >1% lower-low | Revisit low | 20d SMA reclaim | 50d SMA reclaim | 200d SMA reclaim |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 36 | 36 | 44.4% | 66.7% | 72.2% | 58.3% | 83.3% |
| 60 | 36 | 36 | 47.2% | 69.4% | 100.0% | 88.9% | 91.7% |
| 120 | 36 | 36 | 58.3% | 77.8% | 100.0% | 100.0% | 97.2% |

### +10 sessions

| Horizon | Complete events | Complete snapshots | >1% lower-low | Revisit low | 20d SMA reclaim | 50d SMA reclaim | 200d SMA reclaim |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 31 | 31 | 32.3% | 48.4% | 71.0% | 54.8% | 80.6% |
| 60 | 31 | 31 | 45.2% | 58.1% | 100.0% | 93.5% | 93.5% |
| 120 | 31 | 31 | 58.1% | 64.5% | 100.0% | 100.0% | 96.8% |

### +20 sessions

| Horizon | Complete events | Complete snapshots | >1% lower-low | Revisit low | 20d SMA reclaim | 50d SMA reclaim | 200d SMA reclaim |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 24 | 24 | 16.7% | 41.7% | 87.5% | 62.5% | 66.7% |
| 60 | 24 | 24 | 37.5% | 50.0% | 100.0% | 91.7% | 91.7% |
| 120 | 24 | 24 | 54.2% | 58.3% | 100.0% | 100.0% | 95.8% |

## Interpretation limits

These results are not evidence of predictive edge or investable performance. The three stages overlap within events; event clustering and small counts limit inference. The thrust split is a descriptive stratification, not a fitted threshold. Volume-verified subsets cover only the later data era. The +20 snapshot cohort has fewer eligible events and can be biased toward longer/delayed recoveries because snapshots are included only while the event remains unrecovered.

No BPBCI trigger is adopted. No changes are made to Leading Candidate A, its QQQ overlay, or the frozen testing protocol.

## Artifacts

- `market_pattern_recovery_persistence_ledger_v1.csv`
- `market_pattern_recovery_persistence_summary_v1.csv`
- `market_pattern_recovery_persistence_quality_comparison_v1.csv`
- `market_pattern_recovery_persistence_v1.py`
- `market_pattern_recovery_persistence_manifest_v1.json`