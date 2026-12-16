# Extended-History Treasury Yield-Curve Inversion Screen — Preregistered Follow-Up (2026-12-16)

## Why this follow-up is necessary
The completed 2007-start screen found that the 10Y-2Y current-inversion, recent-inversion, and steepening-after-inversion flags were all zero in the 2008-2018 training sample. Their fitted coefficients were therefore zero. The holdout improvement for the deeper 60-session event came from continuous 10Y-2Y spread level/change features, not learned inversion events.

This follow-up changes only the available SPY history so that the training sample includes prior Treasury curve inversion episodes (including 2000-02 and 2006-07). It does not change feature definitions, targets, model, holdout dates, or price-only features.

## Data
- SPY adjusted close from Yahoo Finance via yfinance, from 1993-01-29 onward. Save and hash the exact downloaded CSV; do not refresh it within a run.
- FRED DGS10, DGS3MO, DGS2 daily series; calculate 10Y-3M and 10Y-2Y spreads.
- Each FRED observation is conservatively usable on the second XNYS session strictly after its observation date.
- Yahoo adjusted-close history is retrospectively adjusted and may be revised; this is a known source limitation. This is a predictive research screen, not a cashflow portfolio audit.
- FRED current history is not a complete point-in-time vintage reconstruction; daily Treasury yields are generally not revised, but occasional recording errors can be corrected.

## Fixed features (unchanged)
For each spread: level, 20- and 63-observation change, current inversion flag, any inversion in prior 126 observations, and positive 20-observation steepening after a recent inversion.

Primary spread remains 10Y-3M; 10Y-2Y remains confirmatory.

## Fixed modeling protocol
- Price-only baseline: 20-session SPY momentum, 20-session annualized volatility, distance from 252-session high, gap vs 50-session SMA.
- Train from first valid feature date (1994 onward) through 2018-09-28.
- Holdout from 2019-01-02 through the latest date with complete 60-session forward labels.
- StandardScaler fitted on training only; L2 logistic regression C=1.0.
- Targets remain next-20-session minimum SPY decline >=5% and next-60-session minimum decline >=8%.
- Fixed top-decile alert budget; month-end and 2019-2022 / 2023+ diagnostics from same fitted models.
- No parameter or threshold sweeps.

## Decision gate
The key audit is whether 10Y-2Y inversion/recent-inversion/re-steepening features have nonzero training variation and learned coefficients. Evaluate incremental value against price-only, and check full holdout, month-end, and both subperiods. Do not promote based on one metric or one horizon.

No portfolio overlay and no changes to Candidates A/B are authorized by this screen.
