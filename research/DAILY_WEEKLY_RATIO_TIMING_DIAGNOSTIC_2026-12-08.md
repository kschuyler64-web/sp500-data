# Daily/Weekly Timing Diagnostic — Leading Candidate A

**Date:** 2026-12-08  
**Status:** Preliminary descriptive diagnostic; not a portfolio backtest.  
**Frozen control:** Monthly SPY/XLU adjusted-close ratio, 10-calendar-month lookback; 100% SPY when the ratio change is strictly positive, otherwise 75% IEF / 25% XLP.  
**Costs for any future portfolio test:** 5 bps per traded side.  
**Input:** Canonical five-ETF daily OHLCV/action snapshot, Yahoo-source, through 2026-12-03. Signal uses adjusted close. Library copy: `five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv`.

## Question
Can the same SPY/XLU 10-month relative-strength condition provide earlier entry/exit information if observed daily or weekly, without changing the frozen monthly control?

## Diagnostic definitions
- Monthly control: month-end SPY/XLU adjusted-close ratio versus the ratio 10 completed calendar months earlier. The signal history is filtered to the same 2007-01-01 in-sample start used by the frozen Candidate A backtest before calculating the 10-month lookback; no pre-start signal warm-up is introduced.
- Daily raw: same ratio return recalculated at each daily close.
- Daily confirmation: daily raw state must persist for five consecutive trading sessions.
- Weekly raw: same calculation on the actual final XNYS session of each W-FRI week; the incomplete final week is excluded.
- Weekly confirmation: weekly raw state must persist for two consecutive completed weeks.
- A candidate transition is provisionally marked unconfirmed when its state differs from the monthly control at that same calendar month-end. This is only a screening proxy, not proof of an economically false signal.
- Signals use completed observations and would execute at the next common trading-session open.

## Full-sample results
| Method | Transitions | Exit transitions | Entry transitions | Unconfirmed at same month-end | Monthly transitions anticipated | Median lead |
|---|---:|---:|---:|---:|---:|---:|
| Daily raw | 141 | 70 | 71 | 58 (41.1%) | 29/29 | 23 days |
| Daily, 5-session confirmation | 47 | 23 | 24 | 12 (25.5%) | 23/29 | 15 days |
| Weekly raw | 73 | 36 | 37 | 24 (32.9%) | 28/29 | 15.5 days |
| Weekly, 2-week confirmation | 39 | 19 | 20 | 10 (25.6%) | 19/29 | 8 days |

The monthly control generated 29 transitions over the analyzed sample. Higher observation frequency created earlier indications, but raw daily and weekly versions generated materially more state changes. Persistence reduced the unconfirmed share, at the cost of fewer monthly transitions anticipated and less lead time.

## March–April 2026 illustration
The monthly control signalled defensive on 2026-03-31 (execution 2026-04-01), then risk-on on 2026-04-30 (execution 2026-05-01).

| Direction | Method | Signal | Next-session execution | Lead before month-end | SPY return from execution open to month-end close | 75% IEF / 25% XLP return | SPY excess |
|---|---|---|---|---:|---:|---:|---:|
| Exit | Daily raw | Mar 12 | Mar 13 | 19d | -2.559% | -0.983% | -1.576 pp |
| Exit | Daily, 5-session | Mar 18 | Mar 19 | 13d | -0.735% | -0.094% | -0.641 pp |
| Exit | Weekly raw | Mar 6 | Mar 9 | 25d | -2.138% | -1.546% | -0.592 pp |
| Exit | Weekly, 2-week | Mar 13 | Mar 16 | 18d | -2.429% | -1.235% | -1.195 pp |
| Entry | Daily raw | Apr 14 | Apr 15 | 16d | +3.366% | +0.391% | +2.974 pp |
| Entry | Daily, 5-session | Apr 20 | Apr 21 | 10d | +1.180% | +0.042% | +1.138 pp |
| Entry | Weekly raw | Apr 17 | Apr 20 | 13d | +1.394% | -0.194% | +1.588 pp |
| Entry | Weekly, 2-week | Apr 24 | Apr 27 | 6d | +0.770% | +0.018% | +0.752 pp |

These are episode-relative adjusted-open proxy returns, not full strategy results and not net of trading costs. The March/April example is encouraging for earlier exits and entries, but it is one episode and cannot establish a persistent advantage.

## Next required stage
Run a predeclared portfolio-level comparison of the monthly control against the daily five-session and weekly two-week-confirmed variants. Use identical assets, aligned dates, next-session-open execution, 5 bps per traded side, and disclose the adjusted-open proxy versus official-distribution cashflow limitation. Compare ending wealth, CAGR, maximum drawdown, turnover, extra round trips, false/early exits, late reentries, and upside/downside participation. Do not change Candidate A or adopt a challenger based on this diagnostic alone.
