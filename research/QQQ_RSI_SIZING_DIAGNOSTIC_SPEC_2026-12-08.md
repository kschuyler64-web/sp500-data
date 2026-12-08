# QQQ RSI Position-Sizing Diagnostic — Test Specification

**Date:** 2026-12-08  
**Status:** Prepared; awaiting manual GitHub Actions dispatch. No performance results yet.

## Question
Can the QQQ growth contribution from the corrected QQQ Restore Point challenger be retained with less drawdown by sizing QQQ at 50% or 25% during the same QQQ leadership periods?

## Frozen control
Leading Candidate A (SPY/XLU ratio, 10-month, 75/25 IEF/XLP) remains unchanged:
- Completed month-end SPY adjusted-close / XLU adjusted-close ratio versus 10 completed months earlier.
- Strictly higher: 100% SPY.
- Equal or lower: 75% IEF / 25% XLP.
- Execute next common XNYS session open.
- $100,000 initial capital; 5 bps per traded side.

## Fixed overlay signal
- Use QQQ and SPY 14-month monthly Wilder RSI, with 14-observation arithmetic seed then Wilder recursion.
- On Candidate A risk-on months only, if QQQ RSI > SPY RSI, use the sizing below.
- Otherwise hold 100% SPY.
- Candidate A defensive state always overrides and remains 75% IEF / 25% XLP.
- Two-year pre-start history initializes RSI only; it does not initialize Candidate A's ratio lookback.

## Prespecified variants
1. 100% QQQ when QQQ leads (existing Restore Point challenger; reproduction control).
2. 50% QQQ / 50% SPY when QQQ leads.
3. 25% QQQ / 75% SPY when QQQ leads.
4. Frozen Candidate A control: 100% SPY risk-on.

No additional weights or optimization are authorized in this experiment.

## Data, execution, and validation
- Canonical Parquet release: https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet
- Required tickers: SPY, XLU, QQQ, IEF, XLP.
- Adjusted open proxy remains raw open × adjusted close / raw close, matching the corrected QQQ run. This is a PROXY, not explicit cashflow accounting.
- Validate duplicate date/ticker rows, null/nonpositive required prices, exact ticker coverage, and every ticker against an independent XNYS calendar before calculating.
- Baseline must reproduce the established $886,913.76 ending value, 11.5825% CAGR, and -17.3093% max DD (within floating-point tolerance) before interpreting challenger results.
- Run all variants on identical sessions and data, with 5 bps per traded side.
- Output full-period summary, daily equity and weights, monthly signals, frozen event-window comparisons, methodology, and SHA-256 hashes.

## Decision discipline
This is an isolated diagnostic, not a baseline modification. Do not select an optimized weight or promote a challenger from this same sample. Evaluate ending wealth/CAGR alongside max drawdown, volatility, Sharpe, turnover, allocation changes, and event outcomes. Any adoption requires user approval and stronger independent validation.
