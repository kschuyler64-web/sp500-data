# Market Pattern Event-Label Integrity and Influence Audit v1

Date: 2026-12-09

## Purpose
Final audit before deciding whether the BPBCI / market-pattern conditional research arm has enough independent event evidence. Reuses the frozen +5-session snapshot and 20-session lower-low outcome. No new feature or threshold was tested.

## 1. Mechanical outcome-label recalculation
For each of the 36 fully matured +5-session observations, the path low was recalculated as the minimum SPY adjusted close from the threshold date through the snapshot date. The next 20 SPY closes were then checked for (a) any lower close and (b) a close more than 1% below that path low.

- 36/36 had a complete 20-session forward window.
- 0/36 mismatches in raw lower-low label.
- 0/36 mismatches in >1% lower-low label.
- The stored snapshot path lows matched the recalculated path lows (within floating-point precision).

This verifies arithmetic consistency of the stored labels against the canonical SPY series. It does not validate the economic usefulness of the event definition.

## 2. Event-library construction / independence warning
The 39-event retrospective library contains four pairs with identical peak dates and overlapping peak-to-recovery intervals:
- MP005 / MP006 (peak 1997-12-05)
- MP013 / MP014 (peak 2000-03-24)
- MP017 / MP018 (peak 2007-10-09)
- MP023 / MP024 (peak 2015-07-20)

These are not independent market episodes in the ordinary statistical sense. They represent nested or repeated drawdown episodes associated with the same peak and overlapping recovery interval. In particular, MP017/MP018 overlap for years because one event's recovery is dated much later than the other. Treating all event IDs as independent observations overstates effective sample size.

The +5-session complete sample has 36 IDs and 36 unique event IDs, but includes multiple IDs from the same peak cluster. Therefore, event-ID uniqueness is not equivalent to independent-event uniqueness.

## 3. Walk-forward influence: focal breadth AND price positive condition
At minimum prior cohort size 3, the previously reported 17 predictions had:
- observed failure rate: 41.2%
- condition Brier score: 0.412
- same-prediction unconditional baseline Brier: 0.253

Deleting each historical event in turn from the training history and rebuilding subsequent forecasts left the condition Brier worse than baseline throughout the tested deletions. Across deletions, condition Brier ranged 0.375–0.438; matched baseline Brier ranged 0.249–0.256. This shows the negative result is not driven by one single historical training event. It is not a formal cluster-robust inference test.

The peak-cluster collapse check does not rescue the condition: the focal predictions remain 17, condition Brier 0.412, baseline Brier 0.254. This check is limited because the training cohort and event sample are small and cluster representative selection is conservative.

## 4. Conclusion
- The stored 20-session outcome labels are arithmetically reproducible.
- The event library contains overlapping, same-peak event pairs; the nominal 39-event library is not 39 independent market episodes.
- The focal breadth+price forecast's poor Brier result is not explained by a single influential prior event.
- No evidence supports promoting breadth/price persistence into a BPBCI entry trigger.

**Research disposition: inconclusive / no validated incremental predictive edge.** Preserve the data and findings. Stop adding indicators and thresholds to this research arm unless materially more independent episodes or a genuinely new source of information becomes available.

Leading Candidate A, its QQQ overlay, and the frozen investment testing protocol remain unchanged.