# Preliminary QQQ RSI/NFCI Claim Screen — 2026-12-28

## Status

The first reproducible GitHub Actions run completed successfully:
- Workflow run: 52339133341
- Artifact: 18066694424
- Price input SHA-256: 600dd2f649c1906c422ae1d5170abe123df2dff183e4112e6c6e5582bb38e164
- NFCI input SHA-256: 5984b72a9bb4998be3ce5184c9d2ecd239008e524fd0378cfb8d79e09e862b7a
- QQQ sample: 1999-03-10 through 2026-12-24
- NFCI latest observation: 2026-12-18

This is a preliminary screen, not an exact replication. The advertiser did not disclose RSI period, the frequency basis for its 50-period NFCI SMA, cash yield, or execution conventions.

## First-run results through 2026-09-01

All results start with $10,000. Signals are formed after close and applied the next session. 5 bps per position transition. Cash earns 0%. Returns use adjusted-close daily returns as a preliminary proxy.

| Variant | Ending value | CAGR | Max drawdown | Sharpe (rf=0) | Time invested | Switches |
|---|---:|---:|---:|---:|---:|---:|
| RSI(14)<40 OR NFCI<50-week SMA | $155,030 | 10.49% | -74.79% | 0.568 | 62.9% | 315 |
| RSI(14)<40 OR NFCI<10-week SMA | $383,099 | 14.19% | -72.38% | 0.705 | 65.3% | 411 |
| RSI(2)<40 OR NFCI<50-week SMA | $212,721 | 11.77% | -79.59% | 0.598 | 72.6% | 987 |
| NFCI<50-week SMA only | $56,832 | 6.53% | -81.69% | 0.444 | 56.4% | 43 |
| RSI(14)<40 only | $34,454 | 4.60% | -38.52% | 0.363 | 12.3% | 500 |
| QQQ buy-and-hold | $164,387 | 10.73% | -82.96% | 0.514 | 100.0% | 0 |

## Important sensitivity: 50 daily observations of carried-forward NFCI

The advertiser's phrase "NFCI < SMA50" may mean a 50-observation moving average after weekly NFCI is carried forward to each trading day, rather than a 50-week average. I calculated that interpretation separately from the daily signal export (rolling 50 QQQ trading sessions over the latest released NFCI value):

| Variant | Ending value | CAGR | Max drawdown | Sharpe (rf=0) | Time invested | Switches |
|---|---:|---:|---:|---:|---:|---:|
| RSI(14)<40 OR NFCI<50-trading-day SMA | $297,095 | 13.14% | -74.15% | 0.667 | 64.9% | 409 |

This sensitivity is materially better than QQQ buy-and-hold in this preliminary run, but it still does not reproduce the advertised $1,166,348 or 18.91% CAGR. It is a post-run calculation from the exported daily input series and should be added to the reproducible script before treating it as a formal result.

## Interpretation

1. The exact claim is **not validated** by the 50-week interpretation: it slightly trails QQQ buy-and-hold in CAGR and ending wealth.
2. The 50-trading-day interpretation produces a promising preliminary result: $297,095 versus $164,387 for buy-and-hold, with a higher preliminary Sharpe and a less severe maximum drawdown. It remains far short of the advertiser's result.
3. RSI(2) is not a robust improvement here: it generates nearly 1,000 switches and still has a very deep drawdown.
4. NFCI-only and RSI(14)-only controls do not explain the claimed outperformance.
5. The 50-day interpretation is the most interesting lead, but not yet evidence of a durable edge. The model still experienced a drawdown exceeding 74%.

## Limitations to resolve before relying on the result

- **Execution:** The current code charges 5 bps at position transitions but computes the daily strategy return from adjusted-close-to-adjusted-close returns. Although the methodology text describes an adjusted-open proxy, the return calculation does not yet implement next-session adjusted-open fills. This is a material implementation gap.
- **Cash yield:** Cash is modeled at 0%. An interest-bearing cash proxy may improve strategy wealth, but must be specified and applied consistently.
- **NFCI revisions:** Latest-history NFCI values are used. A point-in-time ALFRED vintage reconstruction is needed to eliminate revision/look-ahead concerns.
- **Exact SMA convention:** The company has not specified whether its SMA50 is 50 weekly observations or 50 daily observations after carrying forward weekly NFCI. The daily version is currently calculated as a sensitivity, not yet part of the committed script.
- **RSI convention:** Wilder RSI is used; the company did not disclose period or implementation.
- **Sharpe:** Preliminary annualization uses daily returns and a zero risk-free rate; it is not directly comparable unless the advertiser uses the same method.
- **Maximum drawdown:** The large drawdowns indicate that the OR rule can remain invested through extended bear-market weakness. The RSI oversold condition can keep the strategy invested during falling markets.

## Decision

Do not accept the advertised performance claim as verified. Preserve the 50-trading-day NFCI interpretation as the lead for the next controlled test. Before any conclusion, correct the execution-price accounting, place the daily-SMA interpretation in the committed script, reconstruct NFCI using ALFRED vintages, and test a stated cash-return assumption. Keep this side study separate from Settled Candidates A and B; no controlling model is changed.
