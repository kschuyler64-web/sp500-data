# Treasury Yield-Curve Inversion / Re-Steepening Screen — Preregistered Specification (2026-12-16)

## Question
Does the shape and changing slope of the Treasury yield curve add predictive information about future SPY downside beyond the same price-only baseline used in the prior BAA10Y, options-volatility, cross-asset, and downside-volume screens?

This is a predictive screen only. It does not modify Candidate A or B and is not a portfolio backtest.

## Prior-work distinction
- DGS10 13-week trend screens tested the direction of the 10-year yield and substitution of defensive IEF exposure with BIL. They did not test the 10-year minus 3-month or 10-year minus 2-year curve spread.
- BAA10Y tested corporate credit spread widening; it is not a Treasury curve-shape measure.
- Do not rerun those definitions or add their features here.

## Data
- SPY adjusted closes from the exact audited price panel used in the December 15 A/B explicit-cashflow audit, SHA-256 pinned in workflow.
- FRED DGS10, DGS3MO, and DGS2 daily series, downloaded as separate CSVs.
- Primary spread: DGS10 minus DGS3MO (10Y-3M), in percentage points.
- Confirmatory spread: DGS10 minus DGS2 (10Y-2Y), in percentage points.
- Each spread is calculated by matching same-date source observations before availability alignment.
- Conservative availability: observation becomes usable on the second XNYS session strictly after the observation date. This matches the existing credit-screen FRED/H.15 after-close convention and avoids same-day close-time leakage.
- Current FRED history is not a full point-in-time vintage reconstruction. Treasury daily rates are generally not revised, but occasional recording errors can be corrected. Record this limitation; do not call the source fully PIT.

## Fixed features
For each curve spread separately:
1. Current spread level.
2. Change over 20 available observations.
3. Change over 63 available observations.
4. Inversion flag: current spread < 0.
5. Recent inversion: spread < 0 at least once in the prior 126 available observations.
6. Re-steepening-after-inversion: recent inversion AND 20-observation spread change > 0.

No threshold sweeps, lag optimization, feature selection, or model tuning after results.

## Model comparisons
For each target, fit:
- PRICE_ONLY: SPY 20-session momentum, 20-session annualized volatility, distance from 252-session high, gap vs 50-session SMA.
- 10Y3M_ONLY and PRICE_PLUS_10Y3M.
- 10Y2Y_ONLY and PRICE_PLUS_10Y2Y.

The 10Y-3M result is primary. 10Y-2Y is a confirmatory replication, not an independent opportunity to select whichever performs better.

## Targets
- Next-20-session minimum SPY adjusted close at least 5% below signal close.
- Next-60-session minimum SPY adjusted close at least 8% below signal close.

## Chronology and scoring
- Train through 2018-09-28.
- Holdout begins 2019-01-02; require complete forward labels.
- StandardScaler fit on training only; L2 logistic regression C=1.0.
- Fixed top-decile alert budget; not a tuned live threshold.
- Report Brier, Brier skill vs constant-rate forecast, AUC, top-decile event rate/recall, and average forward return/drawdown.
- Report month-end and 2019-2022 / 2023+ diagnostics from the same fitted models. Do not refit or select thresholds on these subsets.
- No multiple parameter variants.

## Decision gate
A curve feature is not promoted because it correlates with recession periods or because one subperiod looks good. It must improve the combined price model's probability accuracy and/or ranking, improve top-decile warning utility, and show reasonable consistency across subperiods and month-end observations. If the combined model fails to improve PRICE_ONLY robustly, close this definition without portfolio testing.

## Constraints
- No changes to Candidate A or B.
- No portfolio simulation unless this predictive screen demonstrates stable incremental value and user authorizes the next stage.
- Preserve all inputs, hashes, outputs, code commit, and workflow run in the research depository.
