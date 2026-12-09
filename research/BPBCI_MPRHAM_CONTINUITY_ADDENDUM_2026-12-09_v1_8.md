# BPBCI / Market Pattern Research Continuity Addendum v1.8
Date: 2026-12-09

## Latest completed work: Event-Label Integrity and Influence Audit v1

The final audit reused the frozen +5 SPY-session / 20-session lower-low sample and did not add indicators or thresholds.

Findings:
- Recalculated each of the 36 fully matured +5-session labels from canonical SPY adjusted closes: path low, any subsequent lower close, and >1% lower close. Zero mismatches; all had 20 future sessions.
- The 39-event retrospective library contains four same-peak pairs with overlapping peak-to-recovery intervals: MP005/MP006 (1997-12-05), MP013/MP014 (2000-03-24), MP017/MP018 (2007-10-09), MP023/MP024 (2015-07-20). Thus event IDs are not all independent market episodes; the nominal event count overstates effective independence.
- Focal breadth-both-positive AND price-followthrough-positive walk-forward cohort at minimum prior cohort 3: 17 predictions, observed failure 41.2%, Brier 0.412 vs matched unconditional Brier 0.253.
- Deleting each historical training event one at a time and rebuilding forecasts leaves condition Brier worse than baseline throughout; condition Brier range 0.375–0.438 in this influence sensitivity. Not a formal cluster-robust inference test.
- Peak-cluster collapse check does not rescue the result.
- Disposition: inconclusive; no validated incremental predictive edge. Stop adding BPBCI thresholds/features unless genuinely new independent episodes or information become available.

Artifacts saved under `/Investment_Research/`:
- MARKET_PATTERN_EVENT_LABEL_AND_INFLUENCE_AUDIT_2026-12-09.md
- market_pattern_event_label_influence_v1.py
- market_pattern_event_label_influence_manifest_v1.json
- market_pattern_event_label_influence_summary_v1.csv
- market_pattern_leave_one_event_out_influence_v1.csv
- market_pattern_event_label_recalculation_audit_v1.csv
- market_pattern_overlapping_event_pairs_v1.csv

GitHub branch `research/bpbci-mprham-2026-12-09` should receive the report, script, manifest, and this continuity addendum. Do not merge to main.

## Research disposition
Close the current BPBCI / Market Pattern conditional prediction branch as inconclusive. Preserve all artifacts and methodology. Do not promote any indicator or condition to an entry trigger. Reopen only if materially more independent episodes, a new information source, or a genuinely distinct hypothesis is supplied.

## Frozen investment model and governance
Leading Candidate A and its separate QQQ overlay remain frozen. The frozen investment testing protocol remains unchanged. Do not revive archived CNN/GDELT, old exit-warning, XLP/IEF side tests, or unrelated rotation research unless explicitly instructed.