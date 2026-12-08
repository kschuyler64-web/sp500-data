# Portfolio-Level Timing Comparison — Leading Candidate A
**Date:** 2026-12-08  
**Status:** Preliminary portfolio backtest; no strategy adopted or changed.  
**Frozen control:** Monthly SPY/XLU adjusted-close ratio, 10-month lookback; risk-on 100% SPY; risk-off 75% IEF / 25% XLP.  
**Sample:** 2007-01-03–2026-12-03, 5,012 common XNYS sessions; $100,000 start; 5 bps per traded side.  
**Execution:** Completed signal at close; next common session open. Adjusted open = raw open × adjusted close / raw close.

## Methods
Compared the frozen monthly control with two same-ratio timing variants:
- Daily SPY/XLU 10-calendar-month ratio condition confirmed after five consecutive trading sessions.
- Weekly SPY/XLU 10-calendar-month ratio condition confirmed after two consecutive completed weeks.

The in-sample start filter is applied before calculating the 10-month lookback, matching the frozen Candidate A backtest convention. Weekly observations retain the actual final XNYS session date of each W-FRI week; the incomplete final week is excluded. No new indicators, assets, or allocation states were introduced.

## Portfolio results

| Strategy | Ending value | CAGR | Max drawdown | Volatility | Sharpe (rf=0) | Turnover | Allocation changes |
|---|---:|---:|---:|---:|---:|---:|---:|
| Frozen monthly Candidate A | $886,913.76 | 11.5825% | -17.3093% | 12.2825% | 0.9552 | 60 | 30 |
| Daily, 5-session confirmation | $573,694.39 | 9.1681% | -22.6390% | 12.2576% | 0.7782 | 96 | 48 |
| Weekly, 2-week confirmation | $518,722.75 | 8.6173% | -27.2871% | 12.5244% | 0.7238 | 80 | 40 |

The monthly control reproduces the previously reported Candidate A result. The daily variant lost $313,219 (35.32%) in ending wealth versus control and reduced CAGR by 2.41 percentage points; maximum drawdown was 5.33 points worse. The weekly variant lost $368,191 (41.51%) in ending wealth, reduced CAGR by 2.97 points, and made maximum drawdown 9.98 points worse.

Daily five-session confirmation created 48 allocation changes versus 30 for control; weekly two-week confirmation created 40. Turnover increased from 60 to 96 and 80, respectively.

## Upside/downside participation
Conditional on SPY's adjusted-close daily direction, mean-return participation was:
- Monthly control: 56.46% of SPY up-day return; 51.24% of SPY down-day loss.
- Daily five-session: 54.70% up; 51.59% down.
- Weekly two-week: 55.03% up; 52.47% down.

Both challengers captured slightly less upside and slightly more downside than the monthly control.

## Conclusion
**Do not change Leading Candidate A.** Higher-frequency observation of the same 10-month SPY/XLU ratio, even with short persistence confirmation, did not improve portfolio results. It increased turnover and reduced ending wealth, CAGR, Sharpe, and drawdown protection. The favorable March–April 2026 example did not generalize across the full sample.

This remains an adjusted-open proxy comparison, not issuer-distribution cashflow validation. Candidate A remains frozen; the 100% QQQ overlay remains a separate challenger and was not changed or tested here.
