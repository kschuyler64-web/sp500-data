# SPY/XLP 12-Month Relative-Momentum Chronological Review — 2026-12-18

## Status

Exploratory discovery only. This is not a validated portfolio challenger and has not been compared against frozen Candidate A or Candidate B. Do not promote or trade from these results.

## Reproducible first-screen baseline

Source: Yahoo Finance through yfinance, `auto_adjust=True`; common SPY/XLP sessions; completed adjusted close signal; next session adjusted open target; open-to-next-open returns; 5 bps per traded side; full switch incurs 10 bps of NAV turnover; initial purchase fee 5 bps.

For SPY/XLP, 12-month relative momentum (`SPY/XLP > value 252 sessions earlier`) produced:

- 5,022 open-to-next-open observations, 2007-01-03 through 2026-12-17.
- Ending value from $100,000: $912,147.13.
- CAGR: 11.7314%.
- Maximum drawdown: -33.4480%.
- Annualized volatility: 16.4422%.
- Sharpe, risk-free rate zero: 0.7574.
- Switches: 120.
- SPY target exposure: 56.133% of sessions.
- SPY buy-and-hold comparator on the same dates: $722,107.68 ending value, 10.4292% CAGR, -55.4229% max drawdown.
- XLP buy-and-hold comparator on the same dates: $574,052.71 ending value, 9.1650% CAGR, -33.4480% max drawdown.

These values are the output of the exploratory Yahoo-adjusted-price screen, not the canonical audited project accounting system.

## Chronological blocks

The daily path was compounded separately within five preselected chronological blocks, resetting each block's return calculation to 1.0. The table is the strategy only; matched SPY and XLP block comparators are being added to the next artifact.

| Period | Strategy return | Strategy max drawdown | SPY target share | Switches in block |
|---|---:|---:|---:|---:|
| 2007–2010 | +21.40% | -33.45% | 25.10% | 17 |
| 2011–2014 | +78.31% | -15.36% | 56.86% | 37 |
| 2015–2019 | +61.38% | -22.62% | 53.82% | 35 |
| 2020–2022 | +39.04% | -24.06% | 61.90% | 17 |
| 2023–2026* | +87.80% | -16.59% | 85.41% | 14 |

*Through 2026-12-17. Periods are calendar-year blocks; 2026 is partial. They are descriptive, not independent holdout tests.

The strategy was positive in each block, but the first block had a deep drawdown. The result is not simply a recent bull-market artifact, but matched block-level benchmarks are still needed before drawing conclusions.

## Important turnover/whipsaw diagnostic

The 120 switches correspond to 121 uninterrupted holding spells: 60 SPY spells and 61 XLP spells. Median spell duration was only 5 sessions for SPY and 3 sessions for XLP; minimum spell duration was one session for both. This indicates the daily 12-month relative-momentum sign can oscillate around its zero threshold and is likely generating avoidable churn.

A single, pre-specified persistence challenger is being tested: retain the current holding state until two consecutive completed daily closes confirm the opposite 12-month relative-momentum state. This is a fixed two-close confirmation rule, not a parameter grid. It must be judged on return, drawdown, turnover, and timing tradeoffs, not just reduced switches.

## Data-quality issue requiring resolution

The project's official distribution reconciliation summary records an XLP distribution conflict on 2009-12-18:

- Issuer/SSGA amount: $0.171410 per share.
- Yahoo amount: $0.249000 per share.
- Difference: $0.077590 per share.

This is a material one-event discrepancy in the historical XLP distribution record. The Yahoo auto-adjusted-price discovery test may reflect Yahoo's treatment of that event. Before a total-return portfolio comparison, resolve the event using issuer evidence and use one consistent, audited price/distribution basis. Do not assume the discrepancy is immaterial merely because it is one event.

Other previously documented reconciliations show SPY has one 2021 amount conflict, IEF has one issuer-only event and XLP has the above material amount conflict. The official-only audit manifest also flags QQQ's historical price/action reconciliation as pending; that is relevant to Candidate B comparisons and must be respected.

## Next gates

1. Inspect the new artifact containing matched daily SPY and XLP buy-and-hold paths; compare each chronological block on identical sessions.
2. Inspect the two-close persistence challenger and quantify whether it reduces churn without surrendering the return/drawdown advantage.
3. Resolve the 2009-12-18 XLP distribution discrepancy against issuer records.
4. Build the challenger only from the frozen canonical price snapshot and audited distribution inputs, with 5 bps per traded side and next XNYS session open execution.
5. Compare on exactly matched dates against frozen Candidate A, frozen Candidate B, and SPY buy-and-hold. Keep BIL out of the Market Switch universe.
6. Preserve all exploratory results and do not alter Candidate A or B.

## Reproducibility

- Repository: `kschuyler64-web/sp500-data`
- Exploratory script: `research/market_switch_pair_screen.py`
- Workflow: `.github/workflows/market-switch-pair-screen.yml`
- Initial successful daily-path workflow run: 50372460048
- Initial artifact: 17260369317
- First daily path export was strategy-only; subsequent workflow revision adds matched buy-and-hold paths and the fixed persistence challenger.
