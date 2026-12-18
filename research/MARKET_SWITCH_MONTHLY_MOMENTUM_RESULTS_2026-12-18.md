# SPY/XLP Month-End Momentum Market Switch Results — 2026-12-18

## Result

The pre-registered month-end 12-month relative-momentum switch produced the strongest Market Switch result tested so far, but it is not promoted over frozen Candidate A or B.

| Strategy | Ending value | CAGR | Max drawdown | Volatility | Sharpe (rf=0) | Switches | Fees |
|---|---:|---:|---:|---:|---:|---:|---:|
| SPY/XLP month-end 12-month relative momentum | $987,451 | 12.166% | -35.572% | 15.769% | 0.811 | 29 | $8,220 |
| SPY/XLP daily 12-month momentum, two-close persistence | $913,558 | 11.730% | -33.440% | 15.549% | 0.795 | 67 | $16,746 |
| SPY/XLP MACD(12,26,9), two-close persistence | $376,044 | 6.866% | -50.631% | 16.465% | 0.484 | 363 | $68,757 |
| SPY vs 75% IEF / 25% XLP, daily 12-month momentum, two-close persistence | $425,089 | 7.525% | -27.870% | 12.818% | 0.634 | 62 | $12,514 |
| Frozen Candidate A | $809,342 | 11.053% | -17.317% | 12.277% | 0.920 | — | $10,822 |
| Frozen Candidate B | $935,122 | 11.860% | -19.232% | 14.185% | 0.865 | — | $19,422 |
| SPY buy and hold | $698,937 | 10.240% | -55.089% | 19.534% | 0.599 | 0 | $91 |
| XLP buy and hold | $574,987 | 9.166% | -32.399% | 14.605% | 0.672 | 0 | $122 |

All results use the same 2007-01-03 through 2026-12-14 period (5,019 sessions), pinned source snapshot, issuer distribution ledger, explicit cashflow accounting, and 5 bps per traded side.

## Interpretation

The month-end signal produced:

- About $52,329 more ending wealth than Candidate B and a CAGR about 0.31 percentage points higher.
- About $178,109 more ending wealth than Candidate A.
- About $288,513 more ending wealth than SPY buy-and-hold.
- Only 29 switches, versus 67 for daily MOM12 with two-close persistence, and fees about $8,220 versus $16,746 for the daily version.
- A maximum drawdown of -35.57%, however, versus -19.23% for Candidate B and -17.32% for Candidate A.
- Sharpe 0.811, below Candidate B's 0.865 and Candidate A's 0.920.

The maximum drawdown ran from 2007-10-09 to 2009-03-09 and recovered 2010-04-05. The monthly model's superior ending wealth is not a superior risk-adjusted result. It accepts a much deeper drawdown than either frozen candidate. It does beat SPY buy-and-hold on ending wealth, CAGR, and drawdown.

The final partial month (December 2026) is excluded from monthly signal updates; the last completed signal is November 30. The strategy's NAV bridge maximum residual was 2.33e-10, with zero rows above $1e-6.

## Decision

Keep the month-end SPY/XLP switch as the strongest Market Switch challenger discovered, but do not replace Candidate A or Candidate B. It is a higher-return, higher-drawdown alternative, not an improvement in risk-adjusted performance over Candidate B.

The Market Switch branch has now tested:
1. Daily 12-month SPY/XLP relative momentum with two-close persistence.
2. Month-end 12-month SPY/XLP relative momentum.
3. Daily MACD(12,26,9) on the SPY/XLP total-return ratio with two-close persistence.
4. Daily SPY versus 75% IEF / 25% XLP defensive blend using two-close relative momentum.

Only the first two beat SPY buy-and-hold on the full matched period. Neither beats Candidate B on the overall risk/return tradeoff. MACD and the defensive blend failed decisively. Avoid further parameter searches on these variants.

## Reproducibility

- Successful workflow run for the month-end variant and matched comparison: 50375655882.
- Artifact: 17262241004.
- Final month-end calendar-validation run: 50375739486, artifact 17260264663.
- The final metadata-only correction is being rerun separately; the portfolio metrics above are unchanged by that label correction.
- Script: `research/audit/market_switch_spy_xlp_explicit_cashflow.py`
- Protocol: `research/MARKET_SWITCH_MONTHLY_MOMENTUM_TEST_PROTOCOL_2026-12-18.md`
