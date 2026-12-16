# Cross-Asset Risk-Appetite Leadership Screen — Preregistered Specification

**Date:** 2026-12-16  
**Status:** New challenger research; Candidates A and B remain frozen.

## Research question

Does deterioration in cross-asset equity leadership add forward drawdown-warning information beyond a fixed SPY price/volatility baseline?

This screen targets an independent information family: relative participation across small-cap, equal-weight, and cyclical-versus-defensive equity groups. It does not reuse the Candidate A SPY/XLU ratio or Candidate B QQQ/SPY RSI signal.

## Frozen feature definition

Use adjusted daily closes for SPY, IWM, RSP, XLI and XLP from the same Yahoo Finance download run. For each date t, calculate:

- IWM/SPY 63-session relative momentum.
- RSP/SPY 63-session relative momentum.
- XLI/XLP 63-session relative momentum.

The single cross-asset risk-appetite feature is the equal-weight arithmetic mean of these three 63-session relative-momentum values. No weights, windows or thresholds are optimized.

Interpretation: a falling/negative composite means small caps, equal-weight equities and cyclicals are collectively lagging their respective broad-market/defensive comparators. This is a risk-appetite proxy, not a constituent breadth measure.

## Price-only comparator

Keep fixed:
- SPY 20-session momentum.
- SPY 20-session realized volatility (annualized).
- SPY distance from trailing 252-session high.
- SPY gap versus 50-session simple moving average.

Compare:
1. PRICE_ONLY
2. CROSS_ASSET_ONLY
3. PRICE_PLUS_CROSS_ASSET

No feature selection or hyperparameter search.

## Targets

At each completed SPY close:
- 20-session event: minimum adjusted SPY close over the next 20 sessions is at least 5% below the signal close.
- 60-session event: minimum adjusted SPY close over the next 60 sessions is at least 8% below the signal close.

Signals are known only after the close. This is a predictive screen, not an execution simulation.

## Sample and validation

- Download all five adjusted-close series from Yahoo Finance in one run.
- Use common dates only; no forward filling.
- Start: 2007-01-01.
- Training: 2007-01-01 through 2018-09-30.
- Purge: exclude training observations whose forward label window could cross the 2019-01-01 holdout boundary.
- Holdout: 2019-01-01 onward, with only dates having complete 60-session outcomes; expected endpoint approximately 2026-09-18.
- Fit StandardScaler on training only; L2 logistic regression C=1.0.
- Report Brier score, constant-rate Brier, Brier skill, AUC, fixed top-decile event rate/recall, and average forward returns/drawdowns.
- Report a month-end-only sensitivity using the same fitted models and no refitting/tuning.

## Data and interpretation controls

- Save raw downloaded adjusted-close panel and SHA-256.
- Record Yahoo/yfinance retrieval date, package version, ticker coverage, common-session counts, and first/last dates.
- No missing-value forward-fill; any ticker/date coverage gap is excluded from the common panel and disclosed.
- Corporate actions are reflected in Yahoo adjusted prices; this is a screening dataset, not an issuer-ledger cashflow portfolio audit.
- The holdout is one chronological sample; results are exploratory and may still reflect data-vendor revisions.
- Do not translate a successful predictive screen directly into allocation changes. A promising result requires a separate event-timing review and paired explicit-cashflow A/B portfolio test using identical dates and 5 bps per traded side.

## Stop / promotion rule

Close this exact feature definition if PRICE_PLUS_CROSS_ASSET does not improve both ranking and probability quality versus PRICE_ONLY across the primary targets, or if improvement is confined to one short subperiod. Do not tune the same holdout. A positive result only earns a separate portfolio challenger test; it does not change Candidates A or B.

## Frozen baselines

Candidate A and Candidate B definitions, execution timing, early-entry/4%-1% state machine, saved-allocation restoration, and 5-bps-per-side cost convention are unchanged.
