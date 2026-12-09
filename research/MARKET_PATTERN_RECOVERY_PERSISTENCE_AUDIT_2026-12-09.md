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

| Horizon | Events | Snapshots | >1% lower-low | Revisit low | 20d SMA reclaim | 50d SMA reclaim | 200d SMA reclaim |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 37 | 37 | 45.9% | 67.6% | 70.3% | 56.8% | 81.1% |
| 60 | 37 | 37 | 48.6% | 70.3% | 97.3% | 86.5% | 89.2% |
| 120 | 37 | 37 | 59.5% | 78.4% | 97.3% | 97.3% | 94.6% |

### +10 sessions

| Horizon | Events | Snapshots | >1% lower-low | Revisit low | 20d SMA reclaim | 50d SMA reclaim | 200d SMA reclaim |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 32 | 32 | 34.4% | 50.0% | 68.8% | 53.1% | 78.1% |
| 60 | 32 | 32 | 46.9% | 59.4% | 96.9% | 90.6% | 90.6% |
| 120 | 32 | 32 | 59.4% | 65.6% | 96.9% | 96.9% | 93.8% |

### +20 sessions

| Horizon | Events | Snapshots | >1% lower-low | Revisit low | 20d SMA reclaim | 50d SMA reclaim | 200d SMA reclaim |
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