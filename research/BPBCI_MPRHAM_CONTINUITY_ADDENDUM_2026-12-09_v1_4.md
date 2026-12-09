# BPBCI / Market Pattern Recognition Continuity Addendum v1.4 — 2026-12-09

## Latest completed work: Recovery persistence and failure audit v1

Completed the next planned diagnostic using the existing threshold-anchored snapshots at +5, +10, and +20 SPY sessions after the first close at least 5% below the running all-time adjusted-close high.

### Predeclared outcomes
- Raw lower low: any subsequent adjusted close below the lowest close observed from threshold date through snapshot date.
- Material lower low: any subsequent close below 99% of that path low (>1% lower).
- Low revisit: any subsequent close within 1% of the path low.
- Sustained SMA reclaim: five consecutive closes strictly above the 20-, 50-, or 200-session SMA, within 20/60/120 sessions.
- Early thrust: within the first five sessions after threshold, a close at least 3% above threshold-date close; otherwise gradual/no-thrust. Classification is observable by +5 and held constant across stages.
- Breadth changes: exact-date join from snapshot to +5/+20 sessions; no fill/interpolation.
- Volume only included where snapshot directional-volume status is VERIFIED and directional-active coverage >=95%.

### Results
- 279 snapshot-stage rows across 37 events: +5 has 37 events, +10 has 32, +20 has 24.
- At +5, >1% lower-low incidence was 45.9%, 48.6%, and 59.5% over 20/60/120 sessions; low revisit 67.6%, 70.3%, and 78.4%.
- At +10, >1% lower-low incidence was 34.4%, 46.9%, and 59.4%; low revisit 50.0%, 59.4%, and 65.6%.
- At +20, >1% lower-low incidence was 16.7%, 37.5%, and 54.2%; low revisit 41.7%, 50.0%, and 58.3%.
- Five-consecutive-close reclaim rates generally rose with horizon. This is descriptive and partly reflects more time to reclaim; it is not proof of a predictive trigger.
- Early-thrust groups are small (11 events at +5, 6 at +10, 5 at +20). No reliable difference can be inferred versus gradual/no-thrust episodes.
- Volume-verified samples are smaller and limited to the later verified-volume era; treat as descriptive only.

### Interpretation / safeguards
- The lower-low rates decline at later snapshots over short horizons, but later snapshots are conditional on the event remaining unrecovered and therefore have selection/survivorship effects. Do not interpret the +5/+10/+20 rows as a causal improvement from waiting.
- Same event can appear at multiple stages; rows are repeated observations, not independent samples.
- 20/60/120 session outcomes truncated by the Dec 3, 2026 data edge are flagged in the ledger.
- Breadth exact-date joins; no interpolation. SMA calculations use complete SPY calendar. No outcome labels used as features.
- This is a descriptive event diagnostic, not a trading strategy, return simulation, or proof of incremental BPBCI value.
- No BPBCI trigger adopted. Leading Candidate A, the 100% QQQ overlay, and the frozen testing protocol remain unchanged.

### New artifacts in ChatGPT Library `/Investment_Research/`
- `MARKET_PATTERN_RECOVERY_PERSISTENCE_AUDIT_2026-12-09.md` — `libfile_1547ce9d3ba08191983a3cab783c2805`
- `market_pattern_recovery_persistence_ledger_v1.csv` — `libfile_55382faa9df081918286fc5b67c57673`
- `market_pattern_recovery_persistence_summary_v1.csv` — `libfile_ae7b5553662c819187a1e3d28ff52de2`
- `market_pattern_recovery_persistence_quality_comparison_v1.csv` — `libfile_c4df5e58b6188191a51bf396649b69a9`
- `market_pattern_recovery_persistence_v1.py` — `libfile_fb3c00b1240481919585ff0606aca855`
- `market_pattern_recovery_persistence_manifest_v1.json` — `libfile_6b2657bb869881918b539924a959dccd`

### GitHub
Repository: `kschuyler64-web/sp500-data`
Branch: `research/bpbci-mprham-2026-12-09`
Latest commits added report and reproducible script; latest commit `3bc9771d984d705fe29e329d019193f153d5122d`.
Branch only; not merged to main.

### Next logical work
Move from descriptive recovery outcomes to a carefully controlled **conditional persistence test**: at each +5/+10/+20 snapshot, define only observable breadth/price/volume persistence states; compare their subsequent outcomes against same-stage unconditional baselines, cluster by event, and use chronological maturity restrictions where forecasting is involved. Predeclare all thresholds before examining results. Keep this exploratory and do not promote a BPBCI rule without repeatable incremental evidence.