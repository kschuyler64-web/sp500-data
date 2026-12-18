# Explicit-Cashflow QQQ Partial-Sizing Comparison — 2026-12-18

## Status
Completed GitHub Actions run: [50383327381](https://github.com/kschuyler64-web/sp500-data/actions/runs/50383327381). Artifact: `qqq-partial-sizing-explicit-cashflow-run` (artifact ID 17265312724).

## Frozen rules retained
- Candidate A monthly SPY/XLU total-return ratio, 10 completed-month lookback; risk-on only when ratio momentum is strictly positive.
- Defensive allocation remains 75% IEF / 25% XLP.
- When risk-on and monthly 14-period Wilder RSI(QQQ) > RSI(SPY), challenger holds the tested QQQ weight and the remainder in SPY: 25%, 50%, or 100%.
- When QQQ does not lead, risk-on allocation returns to 100% SPY.
- Month-end signal, next common XNYS session open; 5 bps per traded side.
- $100,000 initial capital; period 2007-01-03 through 2026-12-14; 5,019 daily observations.

## Results
| Strategy | Ending value | CAGR | Max drawdown | Annualized vol. | Sharpe (rf=0) | Total fees |
|---|---:|---:|---:|---:|---:|---:|
| Candidate A control | $809,342 | 11.053% | -17.317% | 12.277% | 0.9198 | $10,822 |
| 25% QQQ when RSI leads | $840,328 | 11.263% | -16.569% | 12.588% | 0.9151 | $12,775 |
| 50% QQQ when RSI leads | $871,652 | 11.467% | -17.447% | 13.022% | 0.9030 | $14,857 |
| 100% QQQ when RSI leads | $935,122 | 11.860% | -19.232% | 14.185% | 0.8651 | $19,422 |

## Increment over Candidate A
- 25% QQQ: +$30,986 ending wealth (+3.83%); +0.209 percentage points CAGR; max drawdown improved by 0.748 pp; volatility increased 0.312 pp; Sharpe lower by 0.0047; fees increased about $1,953.
- 50% QQQ: +$62,310 (+7.70%); +0.414 pp CAGR; max drawdown worsened by 0.130 pp; volatility increased 0.746 pp; Sharpe lower by 0.0168; fees increased about $4,034.
- 100% QQQ: +$125,780 (+15.54%); +0.807 pp CAGR; max drawdown worsened by 1.915 pp; volatility increased 1.908 pp; Sharpe lower by 0.0547; fees increased about $8,600.

## Interpretation
The 50% sizing test does what the earlier exploratory proxy suggested in terms of the trade-off: it generates more ending wealth than 25% sizing, but it gives up the 25% model's drawdown improvement and adds more volatility and turnover/cost. In this explicit-cashflow run, 25% QQQ is the strongest risk-adjusted challenger of the three overlay sizes; 50% is the stronger wealth-growth challenger. Neither dominates on all dimensions. 100% has the highest terminal wealth and CAGR but the weakest drawdown, volatility, and Sharpe profile.

The 50% model ends about $31,324 ahead of 25% sizing, but its max drawdown is about 0.878 pp deeper and annualized volatility about 0.434 pp higher. Thus the evidence does not support simply increasing the QQQ sleeve to 50% as an across-the-board improvement. It does support retaining 50% as a candidate to test conditionally, if a point-in-time quality filter can isolate periods when QQQ leadership has stronger follow-through.

## Validation and limitations
- 5,019 observations for all four strategies.
- The accounting bridge residual maximum was $0.0000000002; zero rows exceeded 1e-6.
- No unpaid terminal distribution receivables.
- Reference comparison covered 239 overlapping completed months. Candidate A base-signal mismatches: 0. QQQ-lead flag mismatches: 0. RSI numeric differences versus the archived reference were nonzero (max absolute SPY 0.00094; QQQ 0.16883), but did not change any QQQ-lead classifications in the overlap.
- Issuer/SEC confirmation remains outstanding for two secondary-only QQQ distribution claims dated 2010-06-25 and 2011-12-27; these are excluded from the audited inputs and retained in the exception ledger.
- This is the first run of this explicit-cashflow engine. Independent second implementation and full end-to-end synthetic tests remain outstanding.
- Fractional shares are used; temporary dividend cash/receivables earn zero interest. These assumptions and the distribution exceptions limit the result's audit finality.
- The run uses the specified reconstructed as-traded execution prices and 5 bps per traded side. Do not compare these absolute values directly with earlier adjusted-open-proxy reports as if they were the same accounting basis.

## Next controlled test
Keep Candidate A and the 25%/50% QQQ sizing rules unchanged. Test one narrowly scoped, point-in-time filter for the *quality of QQQ leadership* (first candidate: breadth/volatility confirmation at the same completed month-end) that determines when 50% rather than 25% is used. Do not use future data, do not change the base Candidate A signal, and compare against all four controls on identical data/accounting. Reject the filter if it materially delays reentry or improves terminal wealth only by materially worsening drawdown/Sharpe. No unrelated strategy branch is authorized.
