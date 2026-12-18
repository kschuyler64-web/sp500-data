# 50-Day SMA Guard on Market Switch Candidate C — Results — 2026-12-18

## Result

The fixed 50-day SMA override reduced losses in the two weakest Candidate C correction windows, but the full-period result was unacceptable. Reject and close this branch.

| Strategy | Ending value | CAGR | Max drawdown | Volatility | Sharpe rf=0 | Switches | Fees |
|---|---:|---:|---:|---:|---:|---:|---:|
| Candidate C, unguarded month-end SPY/XLP signal + 75/25 IEF/XLP defensive | $870,548 | 11.460% | -19.482% | 11.569% | 1.000 | 29 | $7,601 |
| Candidate C + 50-day SMA two-close override | $441,195 | 7.726% | -19.167% | 9.193% | 0.856 | 134 | $30,973 |
| Frozen Candidate A | $809,342 | 11.053% | -17.317% | 12.277% | 0.920 | — | $10,822 |
| Frozen Candidate B | $935,122 | 11.860% | -19.232% | 14.185% | 0.865 | — | $19,422 |

All results use the same 2007-01-03 through 2026-12-14 period, 5,019 sessions, pinned snapshot, issuer distribution ledger, explicit cashflow accounting, and 5 bps per traded side.

## What improved

The 50-day guard did reduce two notable correction losses:

| Event | Candidate C unguarded | 50-day guard |
|---|---:|---:|
| 2018 Q4 decline | -19.30% | -4.31% |
| 2025 correction | -10.64% | -4.09% |

It also modestly improved 2022, 2023, and 2026 correction 1.

## Why it failed

- Switches rose from 29 to 134.
- Modeled fees rose from $7,601 to $30,973.
- SPY exposure fell from 58.3% to 45.0%.
- Ending wealth fell by about $429,353.
- CAGR fell by 3.73 percentage points.
- Sharpe fell from 1.000 to 0.856.
- It finished far below both frozen candidates and SPY buy-and-hold.

The override was too reactive. It improved individual corrections but repeatedly moved defensive during recoveries and risk-on periods. Lower volatility and a slightly smaller maximum drawdown did not compensate for the large loss in compounded wealth.

NAV bridge checks passed: maximum absolute residual $1.75e-10; zero daily rows above $1e-6.

## Decision

Reject the 50-day SMA guard. Do not search other SMA lengths or confirmation counts to rescue it. Candidate C remains the unguarded month-end relative-momentum / 75-25 defensive-sleeve challenger with an independently reproduced NAV path. Candidate A and Candidate B remain frozen.

The next decision should be whether Candidate C merits retention as a higher-Sharpe alternative to Candidate B, not further optimization of the failed fast-trend guard.
