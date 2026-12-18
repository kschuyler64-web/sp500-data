# Market Switch — First Pair-Screen Results

**Run date:** 2026-12-18  
**Workflow run:** 50361430208 (success)  
**Artifact:** market-switch-pair-screen (artifact 17256220126)  
**Code commit tested:** 9d857e9883f9a5041a44ea75f93d190dded2d618  
**Status:** Discovery result only; not a portfolio challenger and not investment advice.

## Headline finding

The SPY/XLP 12-month relative-momentum rule was the only tested pair/rule that exceeded its risk-leg buy-and-hold benchmark on both ending wealth and maximum drawdown in this initial screen.

| SPY/XLP portfolio | Ending value from $100,000 | CAGR | Max drawdown | Switches |
|---|---:|---:|---:|---:|
| SPY/XLP 12-month relative momentum | $912,150 | 11.73% | -33.45% | 120 |
| SPY buy and hold | $722,108 | 10.43% | -55.42% | 0 |
| XLP buy and hold | $574,053 | 9.17% | -33.45% | 0 |

The strategy held SPY on approximately 56.1% of sessions and XLP otherwise. It therefore did not simply remain in the defensive leg. The result is economically interesting because the strategy's drawdown matched XLP buy-and-hold's worst drawdown while its ending wealth materially exceeded both legs' buy-and-hold outcomes.

## Other pair observations

- SPY/USMV 12-month relative momentum ended at approximately $689,112, below SPY buy-and-hold ($766,317). USMV's shorter history means this pair's common sample starts in 2011, unlike the other pairs' 2007 start.
- QQQ/SPY 12-month relative momentum ended at approximately $1,207,327, but QQQ buy-and-hold ended at approximately $1,786,964. Switching reduced both ending wealth and did not improve maximum drawdown.
- SPY/IEF rules substantially lagged SPY buy-and-hold in ending wealth. The combined MACD/EMA50 rule reduced drawdown but did not compensate for lost growth.
- VUG/VTV and VCR/VDC relative momentum rules did not beat their risk-leg buy-and-hold benchmarks on ending wealth in this screen.

## Method and limitations

- 5 bps per traded side; a full 100% switch costs 10 bps of NAV. Initial purchase costs 5 bps.
- Completed adjusted close signal; next session adjusted open implementation; open-to-next-open returns.
- Yahoo Finance via yfinance, auto-adjusted OHLC; no independent corporate-action validation.
- Daily signal: relative ratio (risk ETF adjusted close / defensive ETF adjusted close) compared with its value 252 sessions earlier. Positive ratio momentum selects the risk leg; otherwise the defensive leg.
- Evaluation dates differ for USMV because of ETF inception.
- The 12-month rule is a relative-strength state, not a MACD crossover.
- This is a small initial screen across six pairs and six signal rules. The apparent winner is subject to selection effects and must be validated chronologically and against frozen Candidates A and B using the audited portfolio engine.

## Required next validation

1. Export the SPY/XLP daily target and return path and evaluate chronological subperiods without parameter changes.
2. Inspect signal warm-up, execution alignment, dividend/corporate-action handling, and cost accounting.
3. Reconstruct the challenger through the audited portfolio accounting engine on the same frozen data snapshot as Candidates A and B.
4. Compare the full challenger portfolio with both frozen candidates and SPY buy-and-hold. Do not promote based on this pair screen.
