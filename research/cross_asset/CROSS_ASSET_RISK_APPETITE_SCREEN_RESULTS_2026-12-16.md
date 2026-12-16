# Cross-Asset Risk-Appetite Leadership Screen — Results and Disposition

**Date:** 2026-12-16  
**Workflow:** [Run 49881249350](https://github.com/kschuyler64-web/sp500-data/actions/runs/49881249350) — success  
**Artifact:** 17038700982; SHA-256 `b2e9c15588c40ec9491aec4f203370e7cad6c68668dcd06c60fe584fc3f3de03`  
**Status:** Diagnostic completed; no allocation overlay promoted.

## Executive conclusion

The 63-session cross-asset risk-appetite composite modestly improves daily holdout AUC when added to the fixed SPY price baseline. It does **not** establish robust actionable improvement: Brier skill remains negative versus a constant-rate forecast, top-decile alert precision does not improve, month-end results are mixed or worse, and subperiod performance is inconsistent. Do not add it to Candidate A or B and do not proceed to a portfolio simulation on this evidence alone.

## Reproducibility and sample

- Five adjusted-close series downloaded in one Yahoo Finance run: SPY, IWM, RSP, XLI, XLP.
- Common panel: 5,021 sessions, 2007-01-03 through 2026-12-16; all five tickers had 5,272 observations from 2006-01-03 through 2026-12-16.
- Raw panel SHA-256: `5897ae0ff7aa64bc6df74dcc8df8c7d67a4c1b94c8c1dd2c765b95a2c0b8b63e`.
- yfinance 1.8.0; Python 3.12.16.
- Training: 2,706 observations, 2008-01-02 through 2018-09-28.
- Purged chronological holdout: 1,939 observations, 2019-01-02 through 2026-09-18.
- Price-only features: SPY 20-session momentum, 20-session annualized realized volatility, distance from 252-session high, and gap versus 50-session SMA.
- Cross-asset feature: equal-weight mean of 63-session relative momentum IWM/SPY, RSP/SPY, and XLI/XLP.
- Models: standardized L2 logistic regression C=1, scaler fitted on training only. Labels: next-20-session minimum close at least 5% below signal close; next-60-session minimum at least 8% below.
- No forward filling; common dates only. This is a predictive screen, not a portfolio backtest.

## Full daily holdout

| Target / model | Brier | Brier skill vs constant | AUC | Top-decile event rate |
|---|---:|---:|---:|---:|
| 5% / 20 sessions — Price only | 0.13241 | -0.0070 | 0.6575 | 28.35% |
| 5% / 20 sessions — Cross-asset only | 0.12972 | +0.0135 | 0.6631 | 24.74% |
| 5% / 20 sessions — Price + cross-asset | 0.13201 | -0.0039 | 0.6715 | 27.84% |
| 8% / 60 sessions — Price only | 0.14784 | -0.0296 | 0.6204 | 24.23% |
| 8% / 60 sessions — Cross-asset only | 0.15108 | -0.0521 | 0.6268 | 19.59% |
| 8% / 60 sessions — Price + cross-asset | 0.14718 | -0.0250 | 0.6453 | 23.20% |

The combined model raises AUC by 0.0140 for the 20-session target and 0.0249 for the 60-session target. Its Brier score improves only slightly relative to price-only (0.00040 and 0.00066 respectively), and remains worse than the constant-rate Brier reference for both targets. The fixed top-decile alert event rate is lower than price-only for both labels. Thus the AUC improvement does not translate into better high-conviction alert precision.

A paired 60-session moving-block bootstrap (1,000 resamples; fixed seed; overlapping blocks to partially respect serial dependence) estimated:
- 20-session AUC difference (combined minus price): median +0.0138; 95% interval +0.0015 to +0.0290.
- 20-session Brier difference: median -0.00042; 95% interval -0.00105 to +0.00022.
- 60-session AUC difference: median +0.0160; 95% interval -0.0805 to +0.1093.
- 60-session Brier difference: median -0.00031; 95% interval -0.00760 to +0.00780.

This exploratory bootstrap suggests the 20-session ranking improvement may be real in this holdout, but probability-quality improvement is uncertain; 60-session uncertainty is very wide. It is not independent replication.

## Subperiod stability

The combined model's incremental performance is not consistent across calendar subperiods.

| Target | Period | Price-only AUC / Brier | Combined AUC / Brier |
|---|---|---:|---:|
| 5% / 20 sessions | 2019–2021 | 0.533 / 0.1087 | 0.566 / 0.1086 |
| 5% / 20 sessions | 2022–2023 | 0.614 / 0.2088 | 0.617 / 0.2081 |
| 5% / 20 sessions | 2024–2026 | 0.637 / 0.1026 | 0.657 / 0.1021 |
| 8% / 60 sessions | 2019–2021 | 0.439 / 0.1184 | 0.627 / 0.1219 |
| 8% / 60 sessions | 2022–2023 | 0.565 / 0.2107 | 0.545 / 0.2079 |
| 8% / 60 sessions | 2024–2026 | 0.677 / 0.1344 | 0.670 / 0.1306 |

The 60-session AUC improvement is concentrated in 2019–2021 and reverses in 2022–2023 and 2024–2026. Brier movements vary by period and are small. The 2022–2023 period contains a high event rate and illustrates why ranking alone is not enough.

## Month-end diagnostic

Using the last available trading session of each month and the same daily-fitted models (no refit), there are only 93 holdout observations and 17 events per target.

- 20-session: price-only AUC 0.632 / Brier 0.1555; combined AUC 0.643 / Brier 0.1549.
- 60-session: price-only AUC 0.684 / Brier 0.1494; combined AUC 0.667 / Brier 0.1498.

Month-end sample is too small for strong inference, but it does not support a reliable month-end allocation overlay, especially for the 60-session target.

## Current composite reading (2026-12-16 close)

- IWM/SPY 63-session relative momentum: -0.73%.
- RSP/SPY: +7.48%.
- XLI/XLP: -10.15%.
- Equal-weight composite: -1.13%, approximately the 33rd percentile of the training-period distribution.

This is mixed leadership: equal-weight equities are strong relative to SPY, while small caps are roughly flat-to-slightly weak and cyclicals are materially lagging defensives. It is not a uniformly deteriorating risk-appetite signal and has no approved allocation consequence.

## Disposition

1. Do not add the composite to Candidate A or B.
2. Do not run a portfolio-level overlay test on this result alone.
3. Close this exact composite as a diagnostic challenger unless genuinely independent replication data or a materially distinct hypothesis becomes available. Do not tune its weights/windows/thresholds on the same holdout.
4. Preserve the result because it establishes that cross-asset AUC can improve without better top-decile precision or stable month-end utility.
5. Next research should focus on the previously discussed RF2 recovery-failure concept, distinct from the frozen A/B rules: after an initial 50% re-entry, test whether persistent SPY short-term trend failure **and** persistent deterioration in 50-day breadth jointly justify returning to 0%, while a single bad close/reading is insufficient. The exact persistence thresholds must be preregistered, not optimized against the holdout. First reconstruct the user's prior RF2 variants and confirm that this is still a separate challenger before implementing.

## Files and commits

- Preregistered specification: `research/cross_asset_risk_appetite_incremental_screen_spec_2026-12-16.md`, commit `dbec21b460d3427de386a2067d21f481729d73cf`.
- Analysis script: `research/cross_asset_risk_appetite_incremental_screen.py`, final code commit `85a0e6bd6aa1596384f31823cf91a2a98c042870`.
- Workflow: `.github/workflows/cross-asset-risk-appetite-screen.yml`, commit `ff7a04f1029ff5d1475532b741a23f63412ca9ef`.
- Run 49881249350, artifact 17038700982, digest above.
- Outputs: `holdout_metrics.csv`, `holdout_predictions.csv`, `month_end_diagnostic.csv`, `standardized_coefficients.csv`, `yahoo_adjusted_close_panel.csv`, `run_manifest.json`.
- Frozen Candidates A/B and the 5-bps-per-side convention are unchanged.
