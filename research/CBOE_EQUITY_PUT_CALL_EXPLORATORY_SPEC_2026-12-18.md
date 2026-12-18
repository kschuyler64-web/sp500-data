# CBOE Equity Put/Call Ratio Exploratory Incremental Screen — 2026-12-18

## Status and disclosure

**Exploratory pilot, not preregistered before the initial calculation.** The feature was selected because the official CBOE daily options payload contains a distinct EQUITY PUT/CALL RATIO series and the CBOE legacy equity CSV plus the already-audited daily API archive form a continuous source history. The initial calculation was performed without tuning features or thresholds. Results must be interpreted as exploratory and are not confirmatory evidence.

## Question

Does the CBOE Equity Options put/call ratio add incremental information to the fixed SPY price-only downside predictor, beyond the previously screened CBOE Index Options put/call ratio?

## Data

- Legacy source: https://cdn.cboe.com/resources/options/volume_and_call_put_ratios/equitypc.csv
- Current daily source: CBOE dated daily options JSON, archived in the completed CBOE index put/call audit artifact.
- Legacy source covers 2006-11-01 through 2019-10-04 (3,253 observations); current daily API covers 2019-10-07 through 2026-12-15 (1,808 XNYS sessions). Combined 5,061 observations, no missing/extra XNYS sessions.
- The CBOE legacy file notes that, as of 2012-06-11, Equity Volume includes only equity option products and excludes exchange-traded products. Model features therefore begin with observations dated 2012-06-11 or later; pre-break values are excluded.
- The legacy-to-current API transition has no overlapping business day. CBOE states its convenience volume/put-call data are not guaranteed accurate.

## Feature design

Use only the CBOE EQUITY PUT/CALL RATIO series:
1. Five-session trailing mean of the daily equity put/call ratio.
2. Five-session absolute change in the daily ratio.

Daily trade-date ratio is available only at the next XNYS session open. No thresholds, percentiles, alternate windows, total/index ratio combinations, or other option subseries are tested.

## Matched model design

- Exact pinned SPY adjusted-close panel: SHA-256 7d3e87cdf7b94478e58737252c63c81740bed7a8792df8cd5a1f4a174c0537f6.
- Price features: 20-session momentum, 20-session annualized volatility, distance from 252-session high, and distance from 50-session average.
- Training ends 2018-09-28; holdout 2019-01-02 through 2026-09-18.
- Price-only and price-plus-equity-put/call models use exactly the same rows.
- StandardScaler fit on training only; L2 logistic regression C=1.0; fixed top-decile alert budget.
- Targets: next-20-session minimum SPY adjusted close <= -5%; next-60-session minimum <= -8%.
- Report Brier, AUC, top-decile precision/recall/FPR, month-end and 2019–2022 / 2023+ stability.
- This is a predictive screen, not a portfolio backtest. No model or allocation change is authorized.

## Interpretation constraint

Because this was exploratory rather than preregistered, a small favorable result cannot justify adoption. Only a large, consistent improvement would warrant a newly specified, independent validation period or future data test. Do not optimize on this holdout.
