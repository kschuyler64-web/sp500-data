# Cross-Asset Risk-Appetite Leadership Screen — Results (2026-12-16)

**Status: MIXED / NOT PROMOTED.** Leading Candidates A and B remain frozen. This was a predictive screen only, not a portfolio simulation.

## Reproducibility

- Workflow run: [49871347098](https://github.com/kschuyler64-web/sp500-data/actions/runs/49871347098)
- Artifact ID: 17034930522
- Artifact ZIP: `cross-asset-risk-appetite-screen-49871347098.zip`
- Artifact SHA-256: `30f3daf637184cc83fc2760e1db9a1522ae0d91f7b0f7dc9d81eb4c2aecb1f03`
- Script: `research/cross_asset_risk_appetite_incremental_screen.py`
- Script commit: `85a0e6bd6aa1596384f31823cf91a2a98c042870`
- 5,021 common daily rows, 2007-01-03 through 2026-12-16; 1,939 holdout rows, 2019-01-02 through 2026-09-18.
- All five Yahoo series had 5,272 rows, 2006-01-03 through 2026-12-16.
- Raw adjusted-close panel SHA-256: `f853b7a608ae73163bff6c3d1536e39583683026ec04a2d86eaa51fe587d0f0e`.
- All workflow steps completed successfully; output files were downloaded and inspected.

## Frozen feature and comparison

The single cross-asset feature was the equal-weight mean of 63-session relative momentum for:
- IWM/SPY (small-cap leadership),
- RSP/SPY (equal-weight participation),
- XLI/XLP (cyclical versus defensive leadership).

The fixed SPY comparator used 20-session momentum, 20-session annualized realized volatility, distance from the trailing 252-session high, and gap versus the 50-session SMA.

Models: PRICE_ONLY, CROSS_ASSET_ONLY, PRICE_PLUS_CROSS_ASSET. Standardized logistic regression, L2 C=1, train through 2018-09-28, chronological holdout from 2019-01-02. Targets were a >=5% minimum SPY decline over the next 20 sessions and >=8% over the next 60 sessions. The fixed top-decile alert budget was descriptive, not an optimized threshold.

## Full holdout results

| Target | Model | Brier | Brier skill vs constant | AUC | Top-decile event rate | Top-decile recall |
|---|---|---:|---:|---:|---:|---:|
| 5% / 20 sessions | PRICE_ONLY | 0.132413 | -0.0070 | 0.6575 | 28.35% | 18.21% |
| 5% / 20 sessions | CROSS_ASSET_ONLY | 0.129718 | +0.0135 | 0.6631 | 24.74% | 15.89% |
| 5% / 20 sessions | PRICE_PLUS_CROSS_ASSET | 0.132010 | -0.0039 | 0.6715 | 27.84% | 17.88% |
| 8% / 60 sessions | PRICE_ONLY | 0.147840 | -0.0296 | 0.6204 | 24.23% | 13.95% |
| 8% / 60 sessions | CROSS_ASSET_ONLY | 0.151079 | -0.0521 | 0.6268 | 19.59% | 11.28% |
| 8% / 60 sessions | PRICE_PLUS_CROSS_ASSET | 0.147178 | -0.0250 | 0.6453 | 23.20% | 13.35% |

The combined model improved AUC by 0.0140 for the 20-session target and 0.0249 for the 60-session target. Brier improved only marginally in both daily holdout comparisons. Both combined models still had negative Brier skill versus the constant-rate benchmark, and their top-decile event rate/recall were below PRICE_ONLY.

## Month-end diagnostic (93 observations)

| Target | Model | Brier | AUC | Top-decile event rate | Top-decile recall |
|---|---|---:|---:|---:|---:|
| 5% / 20 sessions | PRICE_ONLY | 0.155492 | 0.6316 | 30.0% | 17.65% |
| 5% / 20 sessions | PRICE_PLUS_CROSS_ASSET | 0.154903 | 0.6432 | 30.0% | 17.65% |
| 8% / 60 sessions | PRICE_ONLY | 0.149431 | 0.6842 | 40.0% | 23.53% |
| 8% / 60 sessions | PRICE_PLUS_CROSS_ASSET | 0.149818 | 0.6672 | 10.0% | 5.88% |

The 8%/60-session month-end diagnostic deteriorated on both AUC and Brier, with much lower top-decile recall. The smaller sample is descriptive, but it weakens the case for a stable monthly warning feature.

## Chronological subperiod check

Daily holdout diagnostics:

| Period | Target | Model | AUC | Brier |
|---|---|---|---:|---:|
| 2019–2022 | 5% / 20 | PRICE_ONLY | 0.6381 | 0.16415 |
| 2019–2022 | 5% / 20 | PRICE_PLUS_CROSS_ASSET | 0.6536 | 0.16358 |
| 2023–2026 | 5% / 20 | PRICE_ONLY | 0.6298 | 0.09806 |
| 2023–2026 | 5% / 20 | PRICE_PLUS_CROSS_ASSET | 0.6379 | 0.09783 |
| 2019–2022 | 8% / 60 | PRICE_ONLY | 0.5997 | 0.17750 |
| 2019–2022 | 8% / 60 | PRICE_PLUS_CROSS_ASSET | 0.6550 | 0.17574 |
| 2023–2026 | 8% / 60 | PRICE_ONLY | 0.6132 | 0.11572 |
| 2023–2026 | 8% / 60 | PRICE_PLUS_CROSS_ASSET | 0.5674 | 0.11625 |

The longer-horizon improvement is not stable: the combined model's AUC advantage in 2019–2022 reverses in 2023–2026. For the 20-session target, improvements are small.

## Disposition

**Do not promote this cross-asset composite.** It contains some ranking information, but the improvements are small, probability quality remains weak, top-decile capture does not improve, and the 60-session result reverses in the later subperiod and at month-end. Do not tune the same holdout or use this feature to change Candidate A or B.

The next distinct technical hypothesis queued for testing is SPY downside-volume distribution days. This is a simple, predeclared ETF-level proxy—not full-market breadth. Its specification and workflow are separate. No portfolio rule is adopted.
