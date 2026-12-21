# VIX-Conditional QQQ Sizing — Explicit-Cashflow Reproduction and Preliminary Portfolio Test
**Date:** 2026-12-21  
**Status:** Preliminary challenger; not promoted

## Question
Can the existing QQQ leadership overlay improve by using 50% QQQ only when the 20-session VIX change is sufficiently low, and 25% QQQ otherwise?

## Frozen strategy rules retained
- Candidate A remains the monthly SPY/XLU 10-month relative-strength model.
- Candidate A risk-off allocation remains 75% IEF / 25% XLP.
- When Candidate A is risk-on and 14-month monthly Wilder RSI(QQQ) is strictly greater than RSI(SPY), use the conditional QQQ sizing below.
- When QQQ does not lead, restore 100% SPY.
- Signals use completed month-end observations and execute at the next common XNYS session open.
- Trading cost: 5 bps per traded side.
- Initial capital: $100,000.
- No changes to Candidate A or the fixed-sizing controls.

## Fixed VIX rule
At each eligible completed month-end, calculate:

\[
VIX20_t = 100 \times (VIX_t / VIX_{t-20} - 1)
\]

Use the fixed threshold **-3.4826587624%**, the median of the 2009–2018 training observations from the prior diagnostic:
- If VIX20 is at or below -3.4826587624%, allocate 50% QQQ / 50% SPY.
- Otherwise allocate 25% QQQ / 75% SPY.

No threshold optimization was performed in this portfolio test.

## Data and implementation
- Price snapshot: archived five-ETF daily OHLC/actions snapshot, through 2026-12-14.
- Signal source: archived monthly signal ledger from explicit-cashflow audit run 50383327381 / artifact 17265312724.
- VIX source: archived CBOE XNYS-only daily VIX history, aligned to the completed signal date.
- Distribution entitlements: per-share distribution amounts reconstructed from the prior audited entitlement ledger as receivable divided by entitled shares, aggregated by ticker and ex-date. This allows reproduction of the audited cashflow engine's distribution events, but is not as strong as independently reloading the normalized issuer distribution source.
- Daily positions are rebalanced at next-session open when target weights change. The implementation explicitly compares all target weights, so 25% and 50% QQQ are distinct states and a change between them triggers a rebalance.
- Distribution receivables accrue on ex-date based on prior-close shares and are reinvested at payable-date close into the then-current target.
- Temporary cash/receivables earn zero interest; fractional shares are allowed.

## Eligible VIX observations
There were **98** months when Candidate A was risk-on and QQQ RSI led SPY:
- 52 observations qualified for 50% QQQ.
- 46 observations qualified for 25% QQQ.
- The sizing bucket changed **65 times** across the 98 eligible observations.

This is a meaningful churn warning. The portfolio engine recorded 101 allocation-state changes for the dynamic strategy, compared with 43 for each fixed QQQ sizing strategy and 30 for Candidate A.

## Full-period results
Period: 2007-01-03 through 2026-12-14; 5,019 daily observations.

| Strategy | Ending value | CAGR | Maximum drawdown | Annualized volatility | Sharpe (rf=0) | Fees |
|---|---:|---:|---:|---:|---:|---:|
| Candidate A | $809,342 | 11.05% | -17.32% | 12.28% | 0.920 | $10,822 |
| Fixed 25% QQQ | $840,328 | 11.26% | **-16.57%** | 12.59% | 0.915 | $12,775 |
| Fixed 50% QQQ | $871,652 | 11.47% | -17.45% | 13.02% | 0.903 | $14,857 |
| Fixed 100% QQQ | $935,122 | 11.86% | -19.23% | 14.18% | 0.865 | $19,422 |
| **VIX-conditional 25%/50% QQQ** | **$883,369** | **11.54%** | **-17.19%** | **12.78%** | **0.923** | **$19,569** |

The dynamic model finished approximately $74,027 above Candidate A and $43,041 above fixed 25% QQQ. It exceeded fixed 50% QQQ by approximately $11,718. Its maximum drawdown was 0.12 percentage points shallower than Candidate A, 0.62 points deeper than fixed 25%, and 0.25 points shallower than fixed 50%.

The dynamic model's Sharpe ratio was slightly above Candidate A and the fixed-sizing variants, but the advantage is small and should not be treated as decisive.

## Time-split results
The threshold was derived from 2009–2018 observations. The following simple time split is descriptive; it is not a fully independent prospective test.

| Strategy | 2007–2018 CAGR | 2007–2018 max DD | 2019–2026 CAGR | 2019–2026 max DD |
|---|---:|---:|---:|---:|
| Candidate A | 9.26% | -17.32% | 13.92% | -15.53% |
| Fixed 25% QQQ | 9.42% | -16.57% | 14.20% | -16.48% |
| Fixed 50% QQQ | 9.58% | -16.17% | 14.48% | -17.45% |
| Fixed 100% QQQ | 9.89% | -16.10% | 15.01% | -19.23% |
| **VIX-conditional 25%/50%** | **9.46%** | **-15.97%** | **14.86%** | **-17.19%** |

The dynamic model did not beat fixed 100% QQQ on CAGR in either segment, but it reduced drawdown relative to fixed 50% and 100% QQQ in the 2019–2026 segment. It did not beat fixed 25% QQQ on drawdown in the full period or the holdout segment.

## Reproduction and accounting checks
The second implementation reproduced the four archived fixed-sizing control ending values, CAGR, maximum drawdown, volatility, Sharpe and fee totals to displayed precision. This is a useful independent code-path check of the portfolio mechanics.
- All five runs contain 5,019 daily observations.
- Maximum absolute NAV bridge residual in the second implementation: approximately $0.00000000023.
- Candidate A allocation-state changes: 30, matching the archived run.
- Fixed 25%, 50% and 100% QQQ allocation-state changes: 43 each, matching the archived run.
- Dynamic sizing records 101 state changes. The 65 switches between 25% and 50% QQQ are genuine target changes, not ignored partial-allocation transitions.

The second implementation's turnover figures are approximately $100,000 below the archived engine's figures because this reproduction's turnover total excludes the initial SPY purchase; fees and portfolio results reproduce. The initial purchase is included in the original engine's turnover total.

## Decision
**Do not promote this challenger yet.** It is promising enough to retain for further controlled validation:
- It improved ending wealth over Candidate A and all fixed partial-QQQ variants.
- It produced a marginally higher full-period Sharpe ratio.
- It maintained a maximum drawdown close to Candidate A and better than fixed 50% QQQ.
- However, its 65 sizing-bucket changes materially increased trading activity and total fees.
- The full-period drawdown advantage versus Candidate A is only about 0.12 percentage points.
- The holdout CAGR is high, but the model still trails fixed 100% QQQ on return and fixed 25% QQQ on drawdown.

## Required next validation
1. Re-run using the normalized issuer distribution source directly rather than reconstructing per-share amounts from the entitlement output.
2. Add explicit synthetic tests proving 25% to 50% and 50% to 25% transitions execute at the next session open with correct 5-bps fees.
3. Audit the 65 bucket changes and resulting turnover by date; quantify whether switches are concentrated around noisy VIX readings.
4. Compare the dynamic strategy's worst correction windows against all controls using the same event-window definitions.
5. Keep the threshold fixed. No parameter search or additional indicators until these checks are complete.

**Research boundary:** This is a QQQ overlay challenger to the frozen original Candidate A/B framework. It is not a new standalone strategy, and it does not authorize changes to either frozen control.
