# SPY/XLP Market Switch — Audited Comparison Against Frozen Candidates — 2026-12-18

## Status

The first same-data Market Switch portfolio comparison completed successfully. The challenger is **not promoted**. Candidate A and Candidate B remain frozen and unchanged.

## Audit design and data controls

- Portfolio period: 2007-01-03 through 2026-12-14, 5,019 common XNYS sessions.
- Canonical source Parquet SHA-256: `e1e8c9b2223e1253e593884ab57aef9045fba5f56a214c7fe5ac169768c4a799`.
- Frozen extracted five-ETF OHLC snapshot, with issuer distribution ledger `research/audit/official_distributions_normalized.csv`.
- Same price snapshot, portfolio dates, distribution source, position-level accounting, and 5 basis points per traded side for Candidate A, Candidate B, and Market Switch.
- Distribution entitlements accrue to prior-close shares; payable-date cash is reinvested at close into the current target, with 5 bps purchase cost.
- Market Switch target: 100% SPY or 100% XLP. Daily SPY/XLP total-return ratio momentum (252-session lookback); retain the current state until two consecutive completed closes confirm the opposite state; execute at next eligible open.
- Market Switch initial target uses the confirmed signal from the prior completed close (SPY at 2007-01-03 open).
- No BIL. No changes to Candidate A or B.

The Market Switch challenger produced a maximum NAV bridge residual of $2.33e-10 and zero daily rows with residual above $1e-6. The existing Candidate A/B audit and its independent second implementation also passed their reconciliation checks. The challenger itself has not yet been reproduced in a second independent implementation.

## Matched results

| Strategy | Ending value | CAGR | Max drawdown | Volatility | Sharpe (rf=0) | Total fees |
|---|---:|---:|---:|---:|---:|---:|
| SPY/XLP Market Switch, 2-close confirmation | $913,558 | 11.730% | -33.440% | 15.549% | 0.795 | $16,746 |
| Frozen Candidate A | $809,342 | 11.053% | -17.317% | 12.277% | 0.920 | $10,822 |
| Frozen Candidate B | $935,122 | 11.860% | -19.232% | 14.185% | 0.865 | $19,422 |
| SPY buy and hold | $698,937 | 10.240% | -55.089% | 19.534% | 0.599 | $91 |
| XLP buy and hold | $574,987 | 9.166% | -32.399% | 14.605% | 0.672 | $122 |

## Interpretation

1. The SPY/XLP Market Switch materially improved on SPY buy-and-hold: ending wealth was about $214,621 higher, CAGR was about 1.49 percentage points higher, and maximum drawdown was about 21.65 percentage points smaller.
2. It also beat XLP buy-and-hold on ending wealth and CAGR, with a similar but slightly worse maximum drawdown.
3. It beat Candidate A on ending wealth and CAGR, but its maximum drawdown was about 16.12 percentage points worse and its Sharpe was lower.
4. It did **not** beat Candidate B. Candidate B ended about $21,563 higher, had a slightly higher CAGR, a materially smaller maximum drawdown (19.23% vs 33.44%), and a higher Sharpe (0.865 vs 0.795).
5. The Market Switch had 67 allocation switches and $16,746 of modeled fees. It held SPY on about 58.85% of sessions and XLP on about 41.01%.
6. Its maximum drawdown ran from 2007-10-09 to 2009-03-09 and recovered on 2010-03-17. This reveals the central weakness of using XLP as the entire defensive destination: consumer staples reduced some equity risk, but did not provide the diversification that the Candidate A/B defensive sleeve receives from intermediate Treasuries.

## Decision

Do not promote the 100% SPY / 100% XLP switch as a replacement for Candidate A or B. It does beat SPY buy-and-hold, but it fails the stronger project hurdle of improving on both frozen candidates and is inferior to Candidate B on the key risk-adjusted measures.

## Next narrowly scoped test

Test the same fixed two-close daily relative-momentum logic with the existing defensive sleeve used by the frozen candidates: 75% IEF / 25% XLP when risk-off, 100% SPY when risk-on. This is a structural test of the defensive destination, not an optimization of the signal. Keep the two-close persistence rule unchanged. Compare against Candidate A, Candidate B, and SPY buy-and-hold using the same snapshot and explicit cashflow engine. If this variant does not improve the tradeoff, close this Market Switch branch rather than searching a large parameter grid.

## Reproducibility

- Repository: `kschuyler64-web/sp500-data`
- Challenger engine: `research/audit/market_switch_spy_xlp_explicit_cashflow.py`
- Frozen Candidate A/B engine: `research/audit/audit_backtest_explicit_cashflow_portable.py`
- Independent second implementation: `research/audit/independent_second_implementation.py`
- Workflow: `.github/workflows/candidate_a_qqq_full_audit.yml`
- Successful workflow run: 50374627202
- Artifact: 17261446759
- The workflow artifact includes the raw five-ETF snapshot, Candidate A/B daily and trade ledgers, Market Switch daily signals, portfolio ledger, trade ledger, distribution entitlements, event windows, matched buy-and-hold benchmarks, and comparison JSON.
