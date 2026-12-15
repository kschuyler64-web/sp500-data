# Incremental credit and options-volatility screen results — 2026-12-15

## Executive finding

Two independently executed, chronological holdout screens found no incremental predictive value from the tested BAA10Y credit proxy or VIX/VIX3M feature set beyond a simple SPY price/volatility baseline. Neither feature set is promoted into Candidates A or B. These are predictive screens, not allocation backtests.

Both used the same SPY snapshot SHA-256 `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`, the same 1,939-observation holdout (2019-01-02 to 2026-09-18), and the same forward drawdown labels:
- 20 sessions: minimum SPY adjusted close at least 5% below signal close.
- 60 sessions: minimum SPY adjusted close at least 8% below signal close.
- StandardScaler fit on training only; L2 logistic regression C=1; fixed top-decile alert budget.

## BAA10Y credit proxy

Run [49574534038](https://github.com/kschuyler64-web/sp500-data/actions/runs/49574534038), artifact ID 16897261168. Train window: 2008-01-03 to 2018-09-28 (2,705 observations); holdout: 2019-01-02 to 2026-09-18 (1,939). The BAA10Y series is Moody's seasoned Baa corporate yield less 10-year Treasury constant maturity, not ICE BofA high-yield OAS.

| Model | Target | Brier | Constant-rate Brier | Brier skill | AUC | Top-decile event rate |
|---|---|---:|---:|---:|---:|---:|
| Price only | 5% / 20 sessions | 0.1324 | 0.1315 | -0.0069 | **0.6576** | 28.35% |
| Credit only | 5% / 20 sessions | 0.1351 | 0.1315 | -0.0276 | 0.5806 | 24.23% |
| Price + credit | 5% / 20 sessions | 0.1383 | 0.1315 | -0.0516 | 0.6212 | 26.80% |
| Price only | 8% / 60 sessions | 0.1478 | 0.1436 | -0.0294 | **0.6204** | 24.23% |
| Credit only | 8% / 60 sessions | 0.1608 | 0.1436 | -0.1196 | 0.4988 | 24.74% |
| Price + credit | 8% / 60 sessions | 0.1548 | 0.1436 | -0.0783 | 0.5263 | 27.32% |

Credit-only and combined models had worse Brier scores than the constant-rate reference for both targets. Adding BAA10Y to price weakened AUC and Brier performance compared with price-only.

Latest date actually aligned by this run is 2026-09-18; 5-year percentile 3.41%, 20-session change -0.25pp, 63-session change -0.12pp. This is not a live Dec 15 credit reading.

### Credit conclusion
Do not add BAA10Y features to either candidate or use as a standalone risk-off signal. This rejects this particular proxy/feature/model combination, not all credit information. ICE BofA OAS full history was not publicly available in FRED beyond a rolling three-year window after an April 2026 licensing change. The proxy has current-history vintage risk and reflects Treasury yield changes as well as credit risk. Raw BAA10Y data remains excluded from artifacts because of Moody's licensing restrictions.

## VIX/VIX3M options-volatility term structure

Run [49574750132](https://github.com/kschuyler64-web/sp500-data/actions/runs/49574750132), artifact ID 16898200657. Train: 2009-01-02 to 2018-09-28 (2,453 observations); holdout: same 1,939 observations as credit. Features: VIX 5-year percentile, 5-/20-session VIX changes, VIX/VIX3M ratio, 5-session ratio change, and inversion flag. CBOE prior close is mapped to next XNYS session open.

| Model | Target | Brier | Constant-rate Brier | Brier skill | AUC | Top-decile event rate |
|---|---|---:|---:|---:|---:|---:|
| Price only | 5% / 20 sessions | 0.1376 | 0.1315 | -0.0462 | **0.6470** | 23.20% |
| Volatility only | 5% / 20 sessions | 0.1323 | 0.1315 | -0.0058 | 0.6025 | 13.92% |
| Price + volatility | 5% / 20 sessions | 0.1374 | 0.1315 | -0.0450 | 0.6446 | 21.65% |
| Price only | 8% / 60 sessions | 0.1442 | 0.1436 | -0.0041 | **0.6249** | 28.87% |
| Volatility only | 8% / 60 sessions | 0.1458 | 0.1436 | -0.0156 | 0.5111 | 6.70% |
| Price + volatility | 8% / 60 sessions | 0.1440 | 0.1436 | -0.0030 | 0.5561 | 24.74% |

For the 20-session event, adding volatility slightly reduced Brier score (0.137571 to 0.137405) but AUC declined (0.646958 to 0.644573), with top-decile hit rate also lower (23.20% vs 21.65%). That tiny Brier movement is not robust enough to justify a new signal. For the 60-session event the change was similarly tiny on Brier, with a meaningful AUC deterioration.

### VIX/VIX3M conclusion
Do not add the tested term-structure feature bundle to Candidates A or B. Volatility-only is not a useful predictor in this setup. A different options feature might still deserve a future hypothesis test, but this bundle is closed absent a genuinely distinct theory.

## Joint interpretation

- Price-only is the better of the tested models for AUC on both labels in both screens.
- BAA10Y is clearly unhelpful in this setup; combined models are worse than price-only on both Brier and AUC.
- VIX/VIX3M adds negligible Brier movement and generally reduces ranking quality. No portfolio simulation is warranted based on these results.
- Negative results are retained; do not repeatedly retune the same inputs/labels on this holdout.
- Candidates A and B remain unchanged and frozen.

## Reproducibility

Credit:
- Run: https://github.com/kschuyler64-web/sp500-data/actions/runs/49574534038
- Artifact digest: `sha256:69a307ff6673c321ac8500d482572f6f3a886ced546a3a93f1f8d461eca6487a`
- BAA10Y input SHA: `d3b8a03a4b9ca487192ea154a0efc904f00a456fa9f6a75c909fb57c0b0474d3`
- Metrics output SHA: `843d3f15890a5e17ea6a8d7f0e8b20a52965a76399c86599f0f29edbe2526779`
- Predictions output SHA: `74affa44e860bfd788f18cbd870b5f04c6892ac4d8dc07eabbd4a8c75957ef60`

Volatility:
- Run: https://github.com/kschuyler64-web/sp500-data/actions/runs/49574750132
- Artifact digest: `sha256:563e1c4142695e88b2884a34216931ecec3d71c4c1ac5a39256e001ab441ba45`
- VIX input SHA: `2742f1e6a9ea586c4068d2fa423137bbf6141f1a8a27cc50b2e774d60df2d960`
- VIX3M input SHA: `3e02c4c218beadaceb44efe27559b96edcd25ca566ac9153a3fd42747eee6761`
- Metrics output SHA: `a3329d2ccd17393a25f59e5ce8f19d2cdd9edf817b7701c58960d71d00670cdc`
