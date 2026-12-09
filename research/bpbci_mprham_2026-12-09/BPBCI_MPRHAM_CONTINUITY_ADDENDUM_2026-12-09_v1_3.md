# Continuity / Repository Addendum — 2026-12-09
**Active branch:** BPBCI early-entry research integrated with Market Pattern Recognition  
**Scope:** Point-in-time milestone audit and first chronological nearest-analog diagnostic  
**Frozen models:** Leading Candidate A and QQQ overlay unchanged

## 1. Work completed

### A. Point-in-time milestone audit v1
Reconstructed BPBCI v1 daily flags directly from the canonical price and breadth datasets. The reconstruction exactly matched the prior saved signal ledger:
- 81 breadth-reversal daily flags; zero mismatches.
- 10 breadth-plus-volume daily flags; zero mismatches.

Used the 39-event baseline Market Pattern Event Library as retrospective event labels, and calculated first observable milestone dates after each event's -5% threshold crossing:
- First close at least 3% above the running low observed since threshold crossing.
- First close above the trailing 5-session SMA.
- First frozen BPBCI breadth reversal.
- First frozen BPBCI breadth-plus-volume confirmation.

The trigger calculations use only data available through the signal-date close. Event trough/recovery dates are used only retrospectively to measure lead/lag and later-low outcomes.

Key results:
- Running-low +3% trigger: 39 events, 13 before final trough; 13 later made a new low more than 1% below the pre-trigger running low (33.3%).
- Close above 5-day SMA: 39 events, 16 before final trough; 16 later made a >1% lower low (41.0%).
- BPBCI breadth reversal: 11 events in this 39-event all-time-high event library; 7/11 later made a >1% lower low.
- BPBCI breadth + volume: 7 events; 4/7 later made a >1% lower low.
- Breadth-plus-volume forward-return summaries were stronger on average, including excluding 2020, but only six non-2020 events. This is not reliable evidence of predictive edge.

Important cohort distinction:
The 39-event library starts at a 5% decline from the running all-time high. BPBCI's daily trigger instead requires a 5% decline from a rolling 63-session high. The earlier BPBCI episode study used a separate 32-episode grouping and reported 16 breadth-reversal episodes / 10 volume-confirmed episodes. Counts of 11/7 under the 39-event all-time-high grouping are not contradictions; do not mix them without a crosswalk.

Artifacts saved in `/Investment_Research/`:
- `BPBCI_POINT_IN_TIME_MILESTONE_AUDIT_2026-12-09.md` — Library ID `libfile_abb4f09a78d4819197bb38c4480af342`
- `bpbci_point_in_time_milestone_audit_v1.py` — `libfile_4f8fd7bb7bc08191b3d9a926407a6337`
- `bpbci_point_in_time_milestone_episode_ledger_v1.csv` — `libfile_19df559f4fe8819183a1121470565a88`
- `bpbci_point_in_time_milestone_summary_v1.csv` — `libfile_ccbfeaf87944819195cda0f02cc156e0`
- `bpbci_point_in_time_milestone_no2020_summary_v1.csv` — `libfile_6f59037090e88191a94a953e4d102126`
- Manifest uploaded with duplicate-safe Library name `bpbci_point_in_time_milestone_manifest_v1_1(1).json` — `libfile_3513aee30aa481919dac170f48def709` (verify exact path/ID before use).

### B. Chronological nearest-analog diagnostic v1
Built a chronological event-level nearest-neighbor experiment at the four observable milestones. For each query:
- Only earlier events of the same milestone type were eligible.
- A prior outcome was eligible only if its 20/60/120-session forward return had fully matured by the query date.
- Robust median/IQR scaling was fitted only on the eligible prior sample.
- Compared 5, 10, and 15 nearest analogs against the median outcome of all eligible prior events in the same milestone cohort.
- Used price-only features; for BPBCI cohorts also tested a price+breadth+volume feature set where verified.

Results:
- Price-only analogs did not consistently beat the simple prior-event median. A few 20-session MAE comparisons improved slightly; 60/120-session errors were generally similar or worse.
- BPBCI breadth cohort had only six 5-neighbor query forecasts per horizon and one 10-neighbor forecast.
- Breadth-plus-volume cohort had only two 5-neighbor query forecasts per horizon; no 10/15-neighbor forecasts.
- Adding breadth/volume features did not show a consistent improvement over price-only analogs.
- This does not prove historical patterns are useless; the current event sample and BPBCI subgroups are small.

Artifacts saved in `/Investment_Research/`:
- `BPBCI_CHRONOLOGICAL_ANALOG_DIAGNOSTIC_2026-12-09.md` — Library ID `libfile_344fe922c8e481919c57b6a57e2b0990`
- `bpbci_chronological_analog_diagnostic_v1.py` — `libfile_ad12e34eac8c81918c7327ad3daa0ee7`
- `bpbci_chronological_analog_matches_v1.csv` — `libfile_5d95a9ac965c8191b686fedc04ba4d62`
- `bpbci_chronological_analog_summary_v1.csv` — `libfile_f1e684880adc81919ceb3b10ac55c8f8`
- `bpbci_chronological_analog_manifest_v1_1.json` — `libfile_1c35d1002dec8191b963118c03e08dc3`

## 2. Methodological decisions and cautions

1. Trough-plus-N snapshots remain retrospective only. The eventual trough cannot be used as a live-time anchor.
2. The +3% running-low milestone is observable, but it is not proof a durable low is in place. It was followed by a >1% lower low in one-third of events.
3. A close above the 5-day SMA is also an early bounce marker, not proof of a durable low; it was followed by a >1% lower low in 41% of event episodes.
4. BPBCI breadth/volume evidence remains sparse and exploratory.
5. The baseline 39-event event grouping is retrospective and sensitive to recovery boundaries. The 2000–2006 event and other long-duration episodes may represent extended market environments, not independent samples.
6. The 2026 event is right-censored at the source end date 2026-12-03.
7. Forward results use SPY adjusted-close proxies, not explicit issuer cashflow accounting; no execution/cost or portfolio simulation was performed.
8. No live signal, model, allocation, or frozen investment strategy was adopted or changed.

## 3. Next task

The first snapshot-based nearest-analog diagnostic did not show a robust advantage over the simple historical prior. The next research should test whether **short rolling sequences** carry more information than one-day snapshots:
- 5/10/20-session trajectories of SPY price, breadth and realized volatility.
- BPBCI persistence and deterioration paths where volume data are verified.
- Gradual recovery sequences with no dramatic buying-pressure thrust.
- Failed bounce sequences where an early recovery marker is followed by a lower low.

Maintain strict chronology:
- Historical sequence must precede query date.
- Its forward outcome must have matured by query date.
- Do not split one episode into independent samples.
- Fit scaling only on the prior training set.
- Compare sequence similarity against price-only and unconditional historical priors.
- Preserve k=5/10/15 as diagnostics; do not optimize based on these results.
- Report coverage and uncertainty, not just hit rate.

Do not return to exit warnings, CNN/GDELT, old ETF rotations, or other archived work. Do not change BPBCI v1 thresholds or Leading Candidate A.

## 4. Repository status

All new reports, scripts, ledgers, summaries and manifests above were successfully uploaded to ChatGPT Library `/Investment_Research/`. The prior master handoff remains preserved as the Dec 8 version; this addendum is the Dec 9 continuation record.

GitHub synchronization was completed on `research/bpbci-mprham-2026-12-09`, with 13 versioned documents/scripts/manifests. Verified branch head: `055dc15fd1b71f175d249e00571cd198582e9698`. The branch is separate from `main`; no merge was made. The larger CSV result ledgers remain in the Library.

## 5. Input hashes used

- `sp500_breadth_v21.csv`: `9a03547a733f6686444f3d9bc4afa2d2448fce9f3a1bca3a3049a33fa23a9785`
- `five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv`: `96b28d03acfbf0f5044a4de74bc938965b7825c0c15f8dce345c8a8984585bd9`
- `market_pattern_event_library_v1.csv`: `b4085f8e4e6d8b0073e96252d3512852406a16f01dab3a68c0ce29d9aad1263e`


## 6. Threshold-anchored path / sequence analog diagnostic v1 (Dec 9)

To move beyond one-day milestone snapshots without using the eventual trough, built an event clock from the first observable close at least 5% below the running all-time SPY adjusted-close high. Captured trajectory-summary snapshots at +5, +10, and +20 SPY sessions, provided the event had not already reached its 99%-of-peak recovery boundary:
- 37 snapshots at +5.
- 32 snapshots at +10.
- 24 snapshots at +20.

This is a compact path-summary model, not a full dynamic-time-warping or daily-sequence model. Price-only features include current drawdown, distance from 20/50/200-day averages, 50/200-day average slopes, 5/20-session returns, realized volatility, cumulative return since threshold, path minimum/maximum excursion and path volatility. The extended version adds breadth above 20/50/200-day averages, breadth changes since threshold and over five sessions, and advancing-volume persistence where verified.

Chronological analog matching:
- Same stage only.
- Only prior event snapshots with forward labels fully matured by query date.
- Scaling fitted on eligible prior data only.
- k=5/10/15.
- Median analog forward return compared with the median of all eligible prior same-stage events.

Results at k=5:
- Price-only analogs generally did not beat the prior-event median across horizons. At +5, MAE was worse for 20/60/120 sessions (4.18 vs 4.11; 5.01 vs 4.51; 9.61 vs 8.04 percentage points). At +10, a small 20-session improvement appeared (3.49 vs 3.55) but 60/120 were worse. At +20, all three horizons were worse.
- Extended price+breadth/volume model showed small 20-session MAE improvements at +10/+20, but no consistent longer-horizon benefit. Verified query coverage at k=5 was about 15, 13, and 6 snapshots at +5/+10/+20.
- No evidence establishes a reliable analog advantage; the sample is small and the model remains exploratory.

Artifacts saved in `/Investment_Research/`:
- `MARKET_PATTERN_THRESHOLD_SEQUENCE_ANALOG_DIAGNOSTIC_2026-12-09.md` — Library ID `libfile_0366cfccae948191a8cc140c0edb52b4`
- `market_pattern_threshold_sequence_analog_v1.py` — `libfile_f49cb86fd7508191828151b0cd2af5ce`
- `market_pattern_threshold_sequence_snapshots_v1.csv` — `libfile_f5f2bf15a1788191998220dc1c2f9ca4`
- `market_pattern_threshold_sequence_analog_matches_v1.csv` — `libfile_ea9d597c01a88191b2e778de8f2e1e39`
- `market_pattern_threshold_sequence_analog_summary_v1.csv` — `libfile_182a3c8ad1bc8191850f746f830637a1`
- `market_pattern_threshold_sequence_manifest_v1_1.json` — `libfile_1e2c794b98a881919f92102058f17c08`

Next: test recovery persistence and failure outcomes at these point-in-time stages (later lower low, revisit prior low, sustained reclaim of 20/50/200-day averages, breadth persistence/deterioration), not just forward return. Preserve the price-only and unconditional baselines. No new signal or allocation adopted.