# Market Switch Defensive Blend Test Results — 2026-12-18

## Result

The pre-registered 100% SPY versus 75% IEF / 25% XLP challenger with two-close daily relative-momentum confirmation failed. It is not promoted.

| Strategy | Ending value | CAGR | Max drawdown | Volatility | Sharpe (rf=0) | Switches |
|---|---:|---:|---:|---:|---:|---:|
| SPY vs 75% IEF / 25% XLP, two-close daily momentum | $425,089 | 7.525% | -27.870% | 12.818% | 0.634 | 62 |
| SPY/XLP, two-close daily momentum | $913,558 | 11.730% | -33.440% | 15.549% | 0.795 | 67 |
| Frozen Candidate A | $809,342 | 11.053% | -17.317% | 12.277% | 0.920 | — |
| Frozen Candidate B | $935,122 | 11.860% | -19.232% | 14.185% | 0.865 | — |
| SPY buy and hold | $698,937 | 10.240% | -55.089% | 19.534% | 0.599 | 0 |

All results cover 2007-01-03 through 2026-12-14 (5,019 sessions), using the same pinned source snapshot, issuer distributions, explicit cashflow accounting, and 5 bps per traded side.

The 75/25 blend held SPY on about 70.63% of sessions, IEF on 22.09%, and XLP on 7.14%. It switched 62 times. Its maximum drawdown occurred from 2022-01-03 to 2022-10-20 and recovered 2024-06-13. Its NAV bridge maximum residual was 1.16e-10, with zero rows over $1e-6.

## Interpretation

The defensive blend reduced volatility and maximum drawdown versus the 100% SPY / 100% XLP switch, but it materially damaged long-run return. It failed to beat SPY buy-and-hold, both frozen candidates, and the original SPY/XLP Market Switch. The drawdown was also still materially worse than Candidate A and B.

The synthetic signal index is a daily-rebalanced 75/25 IEF/XLP total-return blend, while actual defensive holdings are bought at 75/25 on entry and allowed to drift. That distinction is documented in the pre-registered protocol. It does not explain away the poor result.

## Decision

Close this specific 75% IEF / 25% XLP defensive-blend daily-momentum branch. Do not optimize lookback periods, confirmation days, or sleeve weights to rescue it. Candidate A and B remain frozen.

The 100% SPY / 100% XLP two-close switch remains a useful research finding because it beats SPY buy-and-hold on ending wealth and CAGR, but it does not improve on Candidate B's return/risk tradeoff. No Market Switch challenger has yet earned promotion.

## Reproducibility

- Successful workflow run: 50375007318
- Artifact: 17260574566
- Challenger script: `research/audit/market_switch_spy_xlp_explicit_cashflow.py`
- Protocol: `research/MARKET_SWITCH_DEFENSIVE_BLEND_TEST_PROTOCOL_2026-12-18.md`
- Results include daily portfolio and signal ledgers, trade ledger, distribution entitlements, and NAV bridge checks.
