# VIX-Conditional QQQ Sizing — Switch-Churn Audit
**Date:** 2026-12-21  
**Status:** Diagnostic only; no portfolio performance claim

## Scope and method

This audit uses the archived monthly signal ledger from explicit-cashflow run 50383327381 / artifact 17265312724 and archived CBOE XNYS daily VIX history. It checks the proposed sizing-bucket assignments. It does not calculate or validate dynamic portfolio returns.

For each completed month-end signal date:
`VIX20 = 100 * (VIX_t / VIX_(t-20 sessions) - 1)`

The threshold remains fixed at **-3.4826587624107286%**, derived from the 2009–2018 diagnostic training observations. The 50% QQQ bucket applies at or below the threshold; the 25% bucket applies above it. An observation is eligible only when Candidate A is risk-on and QQQ RSI(14) is strictly greater than SPY RSI(14).

## Reproduced bucket counts

- Eligible observations: **98**, from April 2009 through June 2026.
- 50% QQQ bucket: **52**.
- 25% QQQ bucket: **46**.
- Bucket transitions between successive eligible observations: **65**.
- Direction: 32 transitions from 25% to 50%; 33 from 50% to 25%.
- 38 of the 65 transitions occurred between eligible observations in adjacent calendar months.
- 50 of 65 occurred within two calendar months of the preceding eligible observation.

A naive shift comparison produces 66 because it counts the initial bucket assignment. Excluding that initial assignment gives 65 actual switches. This reconciles the earlier count.

## Transition dates

The 65 switch months are:

2009: Aug, Sep, Oct, Nov, Dec  
2010: Feb, Apr, Oct, Nov, Dec  
2011: Jan, Feb, May, Jun, Jul  
2012: Jun, Jul, Sep  
2013: Aug, Oct, Nov, Dec  
2014: Jan, Feb, Jul, Aug  
2015: Mar, Apr, Jun, Jul, Aug, Oct, Nov  
2018: Mar, May, Jul, Aug, Sep  
2020: Jun, Jul, Aug, Nov, Dec  
2021: Feb, Apr, May, Jul, Aug, Sep, Oct, Nov, Dec  
2023: Mar, Jun, Jul, Aug, Sep, Oct  
2024: Jan, Feb, Mar, May  
2025: Jul, Aug  
2026: Jun

The eligible sample has gaps where Candidate A is defensive or QQQ does not lead. “Adjacent eligible observations” therefore does not always mean adjacent calendar months.

## Interpretation

This is not a low-churn sizing adjustment. The rule flips repeatedly, including multiple sequences of consecutive eligible observations. That creates a material turnover risk and raises the hurdle for any portfolio benefit. The 65 switches alone do not prove the rule is harmful; they establish that transaction costs, execution timing and event-window behavior must be measured directly.

The threshold is intentionally not changed in response to this result. No hysteresis, smoothing, alternate lookback or new indicator is being introduced.

## Validation status

Before the VIX-conditional portfolio figures can be reinstated, the repository needs:
1. Reproducible source code and retained run artifact for the dynamic portfolio engine.
2. Direct loading of normalized issuer distribution records, rather than reconstruction from a prior entitlement output.
3. Synthetic transition tests for both 25%→50% and 50%→25%, plus risk-on/off and QQQ-lead loss.
4. A complete daily portfolio, trade, distribution and event-window ledger for the dynamic strategy.
5. An independent implementation that reproduces the dynamic results.

**Decision:** Keep the VIX-conditional sizing idea as an unvalidated challenger. Candidate A and the fixed QQQ sizing controls remain unchanged. This switch-churn diagnostic does not promote or reject the challenger.
