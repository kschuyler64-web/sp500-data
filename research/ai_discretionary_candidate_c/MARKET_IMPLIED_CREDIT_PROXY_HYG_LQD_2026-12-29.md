# Market-Implied Credit Risk Proxy — HYG versus LQD

**Prepared:** 2026-12-29  
**Status:** New research hypothesis; not yet tested  
**Scope:** Diagnostic overlay candidate for Settled Candidate A and B only. No model rules changed.

## 1. Why this is worth testing

The public FRED ICE BofA high-yield spread history is currently truncated, while the broad stress composites require historical-vintage handling. A separate way to observe credit risk is through the market prices of high-yield and investment-grade corporate bond ETFs.

- HYG (iShares iBoxx $ High Yield Corporate Bond ETF) launched April 4, 2007 and tracks the iBoxx USD Liquid High Yield Index.
- LQD (iShares iBoxx $ Investment Grade Corporate Bond ETF) launched July 22, 2002 and tracks the iBoxx USD Liquid Investment Grade Index.
- JNK (SPDR Bloomberg High Yield Bond ETF) launched November 28, 2007 and tracks the Bloomberg High Yield Very Liquid Index.

This gives HYG/LQD a potential daily market-implied credit-risk history beginning April 2007, close to the settled candidates' 2007 start. It does not depend on revised macroeconomic releases or a weekly composite-index publication schedule.

Sources:
- HYG fund description and inception: https://www.ishares.com/us/products/239565/HYG
- LQD fund description and inception: https://www.ishares.com/us/products/239566/lqd-ishares-iboxx-investment-grade-corporate-bond-etf
- JNK fund description and inception: https://www.ssga.com/us/en/individual/etfs/state-street-spdr-bloomberg-high-yield-bond-etf-jnk

## 2. Economic interpretation

HYG represents lower-rated, higher-yield corporate credit. LQD represents investment-grade corporate credit. If HYG persistently underperforms LQD on a total-return basis, that may indicate deteriorating appetite for lower-quality credit, rising perceived default/liquidity risk, or widening risk premia.

This is not a pure credit spread:
- HYG and LQD have different duration, maturity, sector, and index construction.
- Both are exposed to Treasury-rate moves.
- ETF prices include liquidity, supply/demand, tracking, and fund-flow effects.
- The ratio can move for reasons other than default-risk repricing.

Therefore the HYG/LQD ratio is a market-implied credit-risk proxy, not a substitute for ICE BofA OAS.

## 3. Pre-registered feature candidates

Use only completed daily closes and next-session execution. Calculate features from total-return adjusted prices, with a data-source manifest and distribution-adjustment validation.

Primary features:
1. 20-session HYG/LQD relative total return.
2. 60-session HYG/LQD relative total return.
3. 20-session HYG/LQD ratio trend / momentum direction.
4. 20-session relative drawdown or downside acceleration.

Do not search dozens of windows. Use the 20- and 60-session horizons as short and intermediate credit-risk states. JNK/LQD can be a robustness check from Nov 28, 2007 onward, not an additional independent vote.

## 4. Hypothesis to test

The central hypothesis is **credit deterioration may help distinguish fragile equity rebounds from durable recoveries**.

The first test should be event-centered:
- Around Candidate A/B early-entry signals, do HYG/LQD relative returns already indicate credit repair?
- Around early-entry reversals and defensive transitions, does HYG/LQD deterioration precede or coincide with the failure?
- In matched dates with the same A/B state, does the relative credit signal differ materially?

The most promising use is likely a confirmation/gating overlay on the existing early-entry sleeve, not a standalone risk-on/risk-off model. For example, if equity prices rebound and volatility falls but high-yield credit continues to underperform investment-grade credit, the recovery may be less trustworthy. This is a hypothesis only; no rule or threshold is adopted.

## 5. Data requirements and controls

- Obtain daily HYG and LQD raw close, adjusted close / total-return data, and distribution records from a documented source.
- Prefer official issuer total-return files or a provider with a documented adjustment method.
- Verify that historical distribution adjustments do not introduce look-ahead into the chosen relative-return calculations. Compute trailing returns from dated cash distributions if needed.
- Begin no earlier than HYG's actual inception (2007-04-04). Do not backfill the ratio before HYG existed.
- Execute only after the signal close, at the next eligible XNYS session open.
- Use 5 bps per traded side in any portfolio challenger.
- Compare both A and B on the exact same HYG/LQD-covered dates, using same-period A/B baselines and buy-and-hold benchmarks.
- Treat JNK as a robustness check only; do not count HYG and JNK as independent credit confirmations.

## 6. Decision gate

Proceed to event diagnostics only after data acquisition and distribution-adjustment validation. If the relative-credit measure does not distinguish A/B early-entry success from reversals in state-matched comparisons, stop this branch. Do not tune thresholds to rescue it.

No Candidate A or B changes are authorized or made by this research note.
