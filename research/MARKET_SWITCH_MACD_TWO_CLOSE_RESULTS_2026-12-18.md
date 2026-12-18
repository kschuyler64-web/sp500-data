# SPY/XLP MACD Two-Close Market Switch Results — 2026-12-18

## Result

The pre-registered MACD(12,26,9) state with two-close persistence failed decisively. Close this signal branch; do not optimize MACD periods or confirmation length.

| Strategy | Ending value | CAGR | Max drawdown | Volatility | Sharpe (rf=0) | Switches | Fees |
|---|---:|---:|---:|---:|---:|---:|---:|
| SPY/XLP MACD(12,26,9), two-close persistence | $376,044 | 6.866% | -50.631% | 16.465% | 0.484 | 363 | $68,757 |
| SPY/XLP 12-month relative momentum, two-close persistence | $913,558 | 11.730% | -33.440% | 15.549% | 0.795 | 67 | $16,746 |
| SPY vs 75% IEF / 25% XLP, two-close momentum | $425,089 | 7.525% | -27.870% | 12.818% | 0.634 | 62 | $12,514 |
| Frozen Candidate A | $809,342 | 11.053% | -17.317% | 12.277% | 0.920 | — | $10,822 |
| Frozen Candidate B | $935,122 | 11.860% | -19.232% | 14.185% | 0.865 | — | $19,422 |
| SPY buy and hold | $698,937 | 10.240% | -55.089% | 19.534% | 0.599 | 0 | $91 |

All results use the same 2007-01-03 through 2026-12-14 period (5,019 sessions), pinned source snapshot, issuer distribution ledger, explicit cashflow accounting, and 5 bps per traded side.

The MACD strategy began in XLP, held SPY on about 50.75% of sessions and XLP on about 49.11%, and switched 363 times. Its maximum drawdown ran from 2007-12-10 to 2009-03-09 and did not recover until 2013-04-02. NAV bridge maximum residual was 1.16e-10, with zero rows above $1e-6.

The two-close requirement did not solve the MACD state instability: fees were more than four times the 12-month momentum switch's fees, while ending wealth was less than half. It also failed SPY buy-and-hold and both frozen candidates.

## Decision

Reject the daily MACD(12,26,9) state for this SPY/XLP switch. No parameter search is justified. Candidate A and Candidate B remain frozen.

The only Market Switch signal that has demonstrated a positive return advantage over SPY buy-and-hold in the audited sample is the 12-month relative-momentum SPY/XLP switch with two-close persistence. However, it still fails to improve on Candidate B's risk-adjusted result. The defensive blend and MACD tests both failed.

## Reproducibility

- Successful workflow run: 50375392663
- Artifact: 17261781411
- Script: `research/audit/market_switch_spy_xlp_explicit_cashflow.py`
- Protocol: `research/MARKET_SWITCH_MACD_TWO_CLOSE_TEST_PROTOCOL_2026-12-18.md`
- Comparison includes the MACD and MOM12 variants, defensive blend, SPY/XLP buy-and-hold, and frozen Candidate A/B.
