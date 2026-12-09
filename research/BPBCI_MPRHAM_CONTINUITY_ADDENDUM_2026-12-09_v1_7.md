# BPBCI / Market Pattern Research Continuity Addendum v1.7

Date: 2026-12-09

## Latest completed work: Walk-Forward Robustness Audit v1

Completed a sensitivity audit of the +5 SPY-session / 20-session lower-low walk-forward conditional validation. Reused the fixed event snapshot ledger and frozen condition definitions. Only prior events whose 20-session outcome had matured by the current snapshot date were eligible; unconditional baseline required at least 8 prior events. Tested minimum prior cohort sizes of 3, 5, and 8. Compared cohort probabilities against unconditional prior-event probabilities on the exact same current prediction events, using Brier score and MAE.

Key results:
- No condition/polarity cohort improved Brier score over the matched unconditional baseline in this audit.
- Some MAE improvements were small and unstable; MAE is less informative here than proper probability scoring.
- The apparently strong breadth-positive AND price-positive cohort produced zero-risk forecasts because its prior examples had no failures, but later observations did fail: at minimum cohort 3, 17 predictions had a 41.2% observed failure rate and Brier 0.412 versus matched baseline Brier 0.253. At minimum cohort 5: 12 predictions, 50.0% observed failure, Brier 0.500 vs baseline 0.263. At minimum cohort 8: 6 predictions, 50.0% observed failure, Brier 0.500 vs baseline 0.262.
- Breadth-positive and price-positive conditions did not consistently improve calibrated risk estimates. Raising cohort minimums reduced prediction counts without rescuing Brier performance.
- Conclusion: previous descriptive cohort separation does not translate into robust, calibrated walk-forward probability improvement. Do not promote breadth/price combinations into BPBCI triggers. The prior walk-forward MAE-only interpretation was too optimistic; Brier scoring exposes severe overconfidence in small cohorts.

Artifacts saved in Library `/Investment_Research/`:
- `MARKET_PATTERN_WALKFORWARD_ROBUSTNESS_AUDIT_2026-12-09.md`
- `market_pattern_walkforward_robustness_v1.py`
- `market_pattern_walkforward_robustness_summary_v1.csv`
- `market_pattern_walkforward_robustness_manifest_v1.json`

GitHub branch `research/bpbci-mprham-2026-12-09` now includes the report, script, and manifest. Latest commit after these three files: `005ebee5079d27ef24be80b6ee5538f30b7f423e`.

## Next research step

Do not add more indicators or tune thresholds. First audit the event-label construction and test event-level uncertainty / leave-one-event-out influence for the fixed +5-session outcomes. If conclusions remain fragile, document the research arm as inconclusive rather than continue feature proliferation. Any further walk-forward work must use proper scoring rules (Brier/log loss) alongside descriptive rates and compare to the same-event unconditional baseline.

## Frozen investment model and governance remain unchanged

Leading Candidate A and its QQQ overlay remain frozen. No CNN/GDELT, old exit-warning, XLP/IEF side research, or unrelated rotation branches are reopened. The frozen testing protocol is unchanged. No BPBCI trigger or investment allocation rule is adopted.