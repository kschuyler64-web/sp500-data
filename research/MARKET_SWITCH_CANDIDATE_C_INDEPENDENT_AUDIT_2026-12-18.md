# Month-End SPY/XLP Signal + 75/25 Defensive Sleeve — Independent Audit Results — 2026-12-18

## Status

This is the strongest Market Switch challenger tested to date and has passed an independent second implementation. It is preserved as **Market Switch Candidate C (research challenger only)**. It is not promoted over frozen Candidate A or B pending correction-stress review.

## Strategy definition

- Risk-on: 100% SPY.
- Defensive: 75% IEF / 25% XLP.
- Signal: 12-month (252-session) relative momentum of the SPY/XLP issuer-distribution total-return ratio, observed only at completed month-end.
- State carried forward until the next completed month-end; execution at next eligible XNYS session open.
- No scheduled rebalancing within a state; defensive holdings drift.
- Ex-date entitlement from prior-close shares; payable-date cash reinvested at close into current target.
- 5 bps per traded side.
- 2007-01-03 through 2026-12-14; 5,019 sessions; same pinned snapshot and issuer distribution ledger as Candidate A/B.
- No BIL.

## Matched full-period results

| Strategy | Ending value | CAGR | Max drawdown | Volatility | Sharpe rf=0 | Sortino | Switches | Fees |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Market Switch Candidate C | $870,548 | 11.460% | -19.482% | 11.569% | 1.000 | 0.929 | 29 | $7,601 |
| Candidate A | $809,342 | 11.053% | -17.317% | 12.277% | 0.920 | 0.859 | — | $10,822 |
| Candidate B | $935,122 | 11.860% | -19.232% | 14.185% | 0.865 | 0.806 | — | $19,422 |
| SPY buy and hold | $698,937 | 10.240% | -55.089% | 19.534% | 0.599 | — | 0 | $91 |

Candidate C has higher Sharpe and Sortino than both frozen candidates and lower volatility. It beats Candidate A on ending wealth and CAGR. Compared with Candidate B, it ends about $64,574 lower and has a CAGR about 0.40 percentage points lower, but it has materially lower volatility and higher Sharpe/Sortino. Its max drawdown is slightly worse than Candidate B by about 0.25 percentage points and worse than Candidate A by about 2.17 points.

Additional drawdown diagnostics:
- Candidate C Calmar: about 0.588 (Candidate A 0.638; Candidate B 0.617).
- Candidate C Ulcer index: about 0.0518 (Candidate A 0.0471; Candidate B 0.0583).
- Longest underwater spell: 488 sessions (Candidate A 482; Candidate B 597).
- Max drawdown: 2022-01-03 to 2022-10-20; recovery 2023-12-13.

## Correction-by-correction comparison

Peak-to-trough returns using the project's pre-defined event windows:

| Event | Candidate A | Candidate B | Candidate C |
|---|---:|---:|---:|
| 2011 correction | -9.12% | -5.53% | -5.01% |
| 2015 correction | -11.86% | -11.09% | -1.71% |
| 2018 Q4 decline | -7.17% | -7.89% | -19.30% |
| COVID decline | -1.37% | -1.37% | -1.37% |
| 2022 bear market | -14.06% | -17.45% | -18.10% |
| 2023 correction | -9.94% | -9.86% | -9.94% |
| 2025 correction | +0.52% | +0.52% | -10.64% |
| 2026 correction 1 | -8.87% | -8.87% | -8.87% |
| 2026 correction 2 | -11.45% | -11.45% | -2.34% |

This is the central caveat: Candidate C was substantially worse than A/B in 2018 Q4 and the 2025 correction, despite its stronger full-period Sharpe. It performed very well in 2015 and 2026 correction 2, but the lagging exits in 2018 and 2025 show that month-end-only relative momentum can be slow to respond to abrupt deterioration.

## Independent implementation verification

A separately written implementation, `research/audit/market_switch_monthly_blend_independent.py`, reconstructed the signal total-return indices and position/share/cash/receivable accounting from the same frozen price CSV and official distribution ledger. It did not import the primary Market Switch adapter.

Results:
- 5,019 sessions reproduced.
- Allocation-state mismatches: 0.
- Maximum absolute daily NAV difference between primary and independent implementations: $0.00.
- Independent NAV bridge maximum residual: 2.33e-10.
- Rows with bridge residual above $1e-6: 0.

This materially raises confidence in the backtest arithmetic and accounting. It does not establish future predictive power or eliminate the need for out-of-sample testing.

## Decision and next test

Candidate C is a credible risk-adjusted alternative, not yet a replacement for Candidate A or B. It has the highest Sharpe and Sortino among the three, but Candidate B retains higher ending wealth and Candidate A retains a smaller maximum drawdown. Candidate C's 2018 and 2025 event losses are unacceptable without further investigation.

One pre-registered next test is justified: retain the month-end SPY/XLP relative-momentum state as the base rule, but add a fast risk-control override using SPY's 50-day moving average, requiring two consecutive completed closes below the average to move defensive and two consecutive closes back above it to permit re-entry when the monthly base state is risk-on. The test must be judged on the 2018 and 2025 events as well as full-period wealth, drawdown, Sharpe, turnover, and fees. Do not optimize the SMA length or persistence.

## Reproducibility

- Final successful workflow run: 50376851722 (attempt 2).
- Artifact: 17261804656.
- Primary adapter: `research/audit/market_switch_spy_xlp_explicit_cashflow.py`.
- Independent implementation: `research/audit/market_switch_monthly_blend_independent.py`.
- Test protocol: `research/MARKET_SWITCH_MONTHLY_SIGNAL_DEFENSIVE_BLEND_PROTOCOL_2026-12-18.md`.


## Chronological and rolling-window robustness

The full-sample advantage in Sharpe is not uniform across decades.

| Period | Candidate A CAGR / Sharpe | Candidate B CAGR / Sharpe | Candidate C CAGR / Sharpe |
|---|---:|---:|---:|
| 2007–2016 | 8.55% / 0.836 | 8.14% / 0.777 | 7.48% / 0.716 |
| 2017–2026 | 13.85% / 1.058 | 13.92% / 0.942 | 15.65% / 1.255 |
| 2021–2026 | 11.71% / 0.930 | 13.04% / 0.943 | 16.00% / 1.303 |

The split is descriptive, not a true untouched holdout: the signal family was selected after viewing the full sample. Still, it shows that Candidate C's relative advantage is concentrated in the more recent period; it lagged both frozen candidates in the first decade.

Across overlapping five-year rolling windows (1,260 sessions):
- Candidate C's median rolling Sharpe was 1.108, versus 0.983 for Candidate B and 1.038 for Candidate A.
- Candidate C had a higher rolling Sharpe than Candidate B in 74.3% of valid windows, but a higher rolling CAGR than Candidate B in only 34.7% of windows.
- Candidate C had a higher rolling Sharpe than Candidate A in 46.7% of windows and a higher rolling CAGR in 49.8% of windows.
- Median five-year rolling CAGR was 11.73% for Candidate C, 13.43% for Candidate B, and 12.46% for Candidate A.

These rolling windows overlap and are not independent statistical observations. The result reinforces the tradeoff: Candidate C has tended to deliver a better return per unit of volatility, but Candidate B more often delivers the higher compounded return. Candidate C's strong post-2017 period should not be extrapolated without further forward data.
