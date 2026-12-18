# QQQ Leadership-Quality VIX Diagnostic — 2026-12-18

## Scope
A diagnostic overlay study only for the frozen original Leading Candidate A/B. Question: within months when Candidate A is risk-on and QQQ has established monthly RSI leadership over SPY, does the contemporaneous VIX state help distinguish subsequent QQQ-versus-SPY relative performance?

This is not a VIX correction-warning test and does not alter either model.

## Data and method
- Monthly signal ledger from explicit-cashflow sizing run 50383327381.
- Official CBOE VIX history, XNYS-only file from audit artifact 17163648041.
- VIX features observed at completed month-end: VIX close; 20-session percentage change in VIX; trailing 252-session percentile rank of VIX.
- Outcomes: next 1-, 3-, and 6-calendar-month QQQ total return minus SPY total return, using monthly adjusted closes.
- Eligible sample: 98 months, April 2009–June 2026, Candidate A risk-on and QQQ RSI > SPY RSI.
- Time split: 54 observations through 2018; 44 observations from 2019 onward. No threshold optimization.

## Results

### Spearman correlations with subsequent QQQ-minus-SPY return
| Feature | All 98: 1m | All 98: 3m | All 98: 6m | 2009–18: 3m | 2019–26: 3m | 2019–26: 6m |
|---|---:|---:|---:|---:|---:|---:|
| VIX close | +0.037 | +0.089 | +0.131 | +0.101 | +0.057 | -0.057 |
| 20-session VIX % change | -0.155 | -0.091 | -0.014 | -0.081 | -0.128 | -0.192 |
| 252-session VIX percentile | +0.022 | -0.008 | -0.017 | +0.016 | -0.053 | -0.242 |

VIX level alone is not useful as a clean separator. The 20-session VIX change has a more consistent negative relationship: a sharp increase in volatility tends to precede weaker QQQ relative performance, particularly in the later holdout.

### Fixed training-median split
The 2009–2018 median 20-session VIX percentage change was -3.5%. Applying that fixed cutoff:
- Training: below/equal cutoff, 27 observations; above cutoff, 27. Average next-3-month relative returns were +0.88% and +0.52%; next-6-month returns +1.19% and +0.99%.
- 2019–2026 holdout: below/equal cutoff, 25 observations; above cutoff, 19. Average next-3-month relative returns were +1.26% and +0.23%; next-6-month returns +1.55% and -1.23%.

The separation is directionally consistent, though modest in training and based on a small holdout sample. Because the forward horizons overlap, observations are dependent.

## Preliminary decision
**WORTH ONE CONTROLLED PORTFOLIO TEST; NOT VALIDATED.**

Unlike the breadth features, the sign of the 20-session VIX-change relationship is directionally consistent in both time periods, with stronger separation in the 2019–2026 holdout. It is not sufficient to change the model. The only justified next step is a single predeclared sizing test:
- Candidate A rules unchanged.
- When risk-on and QQQ RSI leads SPY, use 50% QQQ / 50% SPY only if 20-session VIX percentage change is at or below the fixed 2009–2018 median (-3.5%); otherwise use 25% QQQ / 75% SPY.
- If QQQ does not lead, restore 100% SPY.
- If Candidate A is defensive, retain 75% IEF / 25% XLP.
- Month-end signal, next common XNYS open, 5 bps per traded side.
- Compare against Candidate A, fixed 25%, fixed 50%, and fixed 100% QQQ under identical explicit cashflow accounting.
- Do not tune the cutoff on the full sample. Do not add a second feature.

The prior VIX-implied-minus-realized-variance screen tested correction prediction and was not promoted. This distinct diagnostic tests relative QQQ leadership conditional on RSI leadership; it does not rehabilitate the rejected VRP predictor.

## Limitations
- Only 98 qualifying months; holdout has 44, with 19 observations above the training median.
- Forward 3- and 6-month outcomes overlap and are not independent.
- Adjusted-close ETF relative returns are a diagnostic label, not position-level portfolio returns.
- The underlying explicit-cashflow engine remains first-run pending independent second implementation and full synthetic tests; two secondary-only QQQ distribution claims remain excluded; fractional shares and zero interest on temporary distribution cash/receivables remain assumptions.
- VIX source is the official CBOE history snapshot; the prior FRED cross-check timed out and is not used.

## Reproducibility
- CBOE VIX audit run 50156795416; artifact 17163648041.
- QQQ sizing run 50383327381; artifact 17265312724.
- Breadth diagnostic (rejected) recorded in research/QQQ_LEADERSHIP_BREADTH_QUALITY_DIAGNOSTIC_2026-12-18.md.
