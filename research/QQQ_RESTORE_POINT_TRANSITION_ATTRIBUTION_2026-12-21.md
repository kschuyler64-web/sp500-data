# QQQ-to-SPY Restore Point Transition Attribution
**Date:** 2026-12-21  
**Status:** Descriptive event audit; too few events for a timing rule or promotion.

## Question
When the frozen Candidate A is risk-on and QQQ loses its 14-month monthly Wilder RSI leadership over SPY, what happens to QQQ relative to SPY afterward? This evaluates the existing binary Restore Point transition, not a new strategy.

## Method
- Source signals: archived `monthly_signal_ledger.csv` from explicit-cashflow audit workflow 50383327381.
- Price source: archived `five_etf_daily_ohlc_actions_1995-01-01_2026-12-14.csv`.
- Identify a transition only when the prior completed month was Candidate A risk-on with QQQ RSI > SPY RSI, and the current completed month remains Candidate A risk-on but QQQ RSI is no longer strictly greater.
- Forward relative returns are QQQ adjusted-close total-return proxy minus SPY adjusted-close total-return proxy from the signal month-end to 1, 3, 6, and 12 calendar month-ends.
- These are relative ETF returns, not portfolio returns. No new parameters were fitted.

## Events and forward relative returns
Positive values mean QQQ outperformed SPY after the Restore Point signal; negative values mean SPY outperformed QQQ.

| Signal month-end | Restore execution | SPY RSI lead (points) | 1m | 3m | 6m | 12m | Months until QQQ led again |
|---|---|---:|---:|---:|---:|---:|---:|
| 2012-10-31 | 2012-11-01 | 2.14 | +0.74 | −3.13 | −4.53 | +2.18 | 10 |
| 2014-03-31 | 2014-04-01 | 1.64 | −1.01 | +2.25 | +6.90 | +9.25 | 4 |
| 2017-06-30 | 2017-07-03 | 4.88 | +2.01 | +1.49 | +2.17 | +11.43 | 8 |
| 2022-01-31 | 2022-02-01 | 2.71 | −1.52 | −5.47 | −5.09 | −10.07 | 14 |
| 2023-04-28 | 2023-05-01 | 0.82 | −1.09 | +6.59 | +6.77 | +9.64 | 1 |
| 2024-07-31 | 2024-08-01 | 1.17 | −1.23 | −0.70 | +1.24 | +4.43 | 11 |
| 2026-07-31 | 2026-08-03 | 6.87 | +1.50 | −0.95 | Not yet available | Not yet available | Not yet available |

## Descriptive totals
| Horizon | Available events | QQQ beat SPY | Mean QQQ−SPY |
|---|---:|---:|---:|
| 1 month | 7 | 3 / 7 | −0.09 pp |
| 3 months | 7 | 3 / 7 | +0.01 pp |
| 6 months | 6 | 4 / 6 | +0.41 pp |
| 12 months | 6 | 5 / 6 | +4.48 pp |

The apparent 12-month positive average is heavily influenced by several post-transition QQQ rebounds and should not be treated as evidence that restoring SPY was a mistake. Conversely, the 2022 event shows the Restore Point avoided continued QQQ relative weakness. Seven events are far too few to infer a dependable rule, and their forward windows overlap.

## Interpretation
1. The Restore Point has mixed short-horizon results. It does not consistently identify a near-term SPY advantage.
2. At 12 months, QQQ outperformed in five of six completed observations, but this is a tiny sample, includes overlapping periods, and may reflect later QQQ leadership resumption. It does not prove that the initial SPY restoration was harmful.
3. The 2022 transition is the clearest example where QQQ's loss of leadership preceded a sustained relative setback: QQQ lagged SPY by 5.09 percentage points over six months and 10.07 points over 12 months.
4. QQQ regained RSI leadership after 1 to 14 months in the six events where the next leadership state is observable. The Restore Point is therefore not a permanent exit; it is a temporary relative-leadership switch.
5. This event study does not quantify portfolio-level costs, compounding, drawdown protection, or missed recovery upside. The original portfolio audit found the 100% QQQ overlay increased CAGR but worsened drawdown, volatility, and Sharpe versus Candidate A.

## Decision
**Keep the Restore Point unchanged as a research challenger; do not add a persistence delay, early re-entry, or alternative RSI threshold from this seven-event sample.** The evidence is too sparse and mixed. The next decision-grade work should be a full portfolio audit of the existing A/B and partial-sizing controls under one consistent explicit-cashflow engine, rather than further tuning the seven transition events.

## Reproducibility and limitations
- Signal and price inputs are the archived files named above.
- Price source in the pinned snapshot is Yahoo Finance adjusted close; this is a total-return proxy, not the issuer-level distribution cashflow ledger.
- Signal dates are completed month-ends; execution dates are next common XNYS sessions.
- The last event (July 2026) has only 1- and 3-month forward outcomes in the snapshot through December 14, 2026.
