# Independent second-engine fixed-sizing audit — 2026-12-27

## Result

**PASS.** The independent second engine independently read the normalized issuer distribution source and reconstructed all four fixed-sizing portfolios. Its results reproduce the primary engine's signals, daily portfolio paths, positions, trades, distribution entitlements, payable dates, and event-window calculations to floating-point precision.

This completes the source-to-portfolio independent audit that had remained outstanding. It does not approve or promote any challenger; Candidate A and Candidate B remain frozen.

## Reproducibility

- Repository: `kschuyler64-web/sp500-data`
- Independent engine: `research/audit/independent_second_fixed_sizing.py`
- Workflow: `.github/workflows/independent-second-fixed-sizing-audit.yml`
- Workflow run: [52133984715](https://github.com/kschuyler64-web/sp500-data/actions/runs/52133984715)
- Run result: completed successfully, all acceptance checks passed.
- Artifact: `independent-second-fixed-sizing-audit`, artifact ID `17985203095`, retained through 2027-03-27.
- Engine/workflow commit: `56acc0041040808bc28a429d29d64fdd73bc253c`
- Independent engine source: [independent_second_fixed_sizing.py](https://github.com/kschuyler64-web/sp500-data/blob/main/research/audit/independent_second_fixed_sizing.py)
- Workflow source: [independent-second-fixed-sizing-audit.yml](https://github.com/kschuyler64-web/sp500-data/blob/main/.github/workflows/independent-second-fixed-sizing-audit.yml)

### Input provenance and hashes

The independent workflow downloads the retained primary run's frozen price snapshot and reads the normalized issuer distribution CSV directly from the checked-out repository. It does not use the primary engine's distribution entitlement ledger as an input.

| Input | SHA-256 |
|---|---|
| Frozen five-ETF daily OHLC/action snapshot CSV | `1354b4751e43a539c23f0ecd6b82968cce96403a7a0c7751e527a0436c7bde4b` |
| Upstream canonical Parquet source | `e1e8c9b2223e1253e593884ab57aef9045fba5f56a214c7fe5ac169768c4a799` |
| Normalized issuer distribution CSV | `08bfa62b8558937a38e822b18e68c11b87d56b97c846a9779cb17f8b87fd5c46` |

The normalized distribution file contains 611 rows, all marked `ISSUER_OFFICIAL`, with no duplicate ticker/ex-date pairs. The portfolio-window entitlement ledger contains 2,228 strategy/ticker rows, representing 557 distinct ticker/ex-date events repeated across four strategy paths.

## Signal reproduction

- 239 overlapping completed month-end observations.
- Zero Candidate A base-signal mismatches.
- Zero QQQ RSI leadership mismatches.
- Zero signal-date or execution-date mismatches.
- Maximum absolute 10-month ratio-change difference: `4.00e-15`.
- Maximum absolute SPY RSI difference: `3.13e-13`.
- Maximum absolute QQQ RSI difference: `3.20e-13`.

The independent engine uses a separate monthly total-return construction and Wilder RSI implementation. All signals matched the archived reference.

## Portfolio results

Period: January 3, 2007 through December 14, 2026. Initial capital: $100,000. Trading cost: 5 bps per traded side.

| Strategy | Ending value | CAGR | Max drawdown | Ann. volatility | Sharpe (rf=0) | Fees |
|---|---:|---:|---:|---:|---:|---:|
| Candidate A | $809,342.01 | 11.053% | -17.317% | 12.277% | 0.920 | $10,822.22 |
| 25% QQQ challenger | $840,327.85 | 11.263% | -16.569% | 12.588% | 0.915 | $12,775.44 |
| 50% QQQ challenger | $871,651.51 | 11.467% | -17.447% | 13.022% | 0.903 | $14,856.69 |
| 100% QQQ overlay | $935,121.67 | 11.860% | -19.232% | 14.185% | 0.865 | $19,422.35 |

These match the first-engine figures already reported. This audit validates the calculation path; it does not change the economic interpretation or the frozen model rules.

## Reconciliation

| Check | Result |
|---|---:|
| Daily portfolio rows compared | 20,076 |
| Maximum absolute daily NAV difference | $0.0000000091 |
| Trade rows compared | 3,955 |
| Trade key mismatches | 0 |
| Distribution entitlement rows compared | 2,228 |
| Distribution key mismatches | 0 |
| Distribution amount differences | 0 |
| Entitled-share maximum difference | 4.01e-11 shares |
| Cash entitlement maximum difference | $2.01e-11 |
| Payable-date mismatches | 0 |
| Paid-session mismatches | 0 |
| Event-window rows compared | 44 |
| Event-window key mismatches | 0 |
| Maximum event-window return/drawdown difference | 5.28e-16 |
| Maximum NAV bridge residual (any strategy) | less than $0.000000001 |
| NAV bridge rows exceeding $0.000001 | 0 |

The daily portfolio comparison includes NAV, daily returns, overnight and intraday P&L, distributions accrued and paid, rebalance and reinvestment fees, cumulative fees, receivables, cash, shares, and weights.

## Synthetic allocation-transition tests

Seven synthetic transitions passed:
- 100% SPY → 25% QQQ / 75% SPY
- 25% QQQ / 75% SPY → 50% QQQ / 50% SPY
- 50% QQQ / 50% SPY → 100% SPY
- 100% SPY → 75% IEF / 25% XLP
- Defensive → 25% QQQ / 75% SPY
- 25% QQQ / 75% SPY → 100% QQQ
- Rebalance solver checks for target weights, cash closure, and fee/NAV conservation

Maximum synthetic target-weight error was approximately `1.11e-16`; post-trade cash was zero in every test.

## Interpretation and decision

1. The fixed-sizing portfolio results are now independently reproduced from the frozen price snapshot and the normalized issuer distribution source. The prior caveat about reusing the first engine's distribution schedule is resolved.
2. The 25% challenger remains the most balanced sizing candidate in this historical comparison: it had a modestly higher ending value and slightly better maximum drawdown than Candidate A, but slightly lower Sharpe and higher volatility.
3. The 50% and 100% QQQ versions delivered higher terminal wealth but progressively greater volatility and worse maximum drawdown.
4. The separate episode-concentration audit remains relevant: the 25% overlay's historical relative contribution was concentrated in a small number of favorable episodes. Independent accounting validation does not remove that robustness concern.
5. No model rule is changed. Candidate A and Candidate B remain frozen controls. The 25% and 50% versions remain research challengers, not approved replacements.

## Remaining limitations

- The independent engine uses the same frozen canonical price snapshot as the primary run; it independently reconstructs the portfolio from that fixed input rather than independently sourcing market prices from a second vendor.
- The normalized distribution file is an issuer-evidence-normalized repository input. This audit validates its ingestion and accounting treatment, not the legal/source provenance of every issuer record independently of the prior source-audit work.
- Fractional shares are used. Temporary dividend receivables/cash earn zero interest.
- Historical sample ends December 14, 2026. This is not prospective validation.

## Next step

Move the 25% challenger into a frozen prospective shadow comparison against Candidate A, Candidate B, and SPY buy-and-hold. Keep the rules unchanged and record each completed month-end signal and next-session execution. Do not conduct another threshold search or promote a model based solely on this historical result.
