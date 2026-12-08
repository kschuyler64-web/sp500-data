# SPY Buy-and-Hold 5-BPS Cost Correction and Drawdown Review

**Run date:** 2026-12-08  
**Period:** 2007-01-03 through 2026-12-03  
**Sessions:** 5,012  
**Starting capital:** $100,000

## Executive result

The original SPY buy-and-hold benchmark ended at **$749,938.50** with no transaction cost. Applying one 5-bps buy-side cost at inception (no terminal sale because the portfolio is marked to market) reduces it to **$749,563.53** and CAGR from **10.6465% to 10.6437%**. The four candidate paths are unchanged and already include 5 bps per traded side on allocation changes.

## Matched-cost wealth and maximum drawdown

| Strategy | Ending value | CAGR | Maximum DD | Max-DD peak | Trough | Recovery | Trough-to-recovery days |
|---|---:|---:|---:|---|---|---|---:|
| Leading Candidate A | $886,913.76 | 11.5825% | -17.3093% | 2011-04-29 | 2011-08-08 | 2012-08-03 | 361 |
| 100% QQQ when leading | $1,024,723.30 | 12.3947% | -19.0680% | 2021-12-27 | 2022-10-20 | 2023-12-08 | 414 |
| 50% QQQ / 50% SPY when leading | $960,378.61 | 12.0293% | -17.1934% | 2021-12-27 | 2022-10-20 | 2023-07-18 | 271 |
| 25% QQQ / 75% SPY when leading | $924,614.77 | 11.8160% | -16.5447% | 2011-04-29 | 2011-08-19 | 2012-07-27 | 343 |
| SPY buy-and-hold, 5-bps entry | $749,563.53 | 10.6437% | -55.2014% | 2007-10-09 | 2009-03-09 | 2012-08-16 | 1,256 |

Relative to cost-adjusted SPY, ending wealth is higher by:
- Candidate A: **$137,350.23 (+18.32%)**.
- 100% QQQ: **$275,159.77 (+36.71%)**.
- 50% QQQ / 50% SPY: **$210,815.08 (+28.13%)**.
- 25% QQQ / 75% SPY: **$175,051.24 (+23.35%)**.

The 5-bps entry fee is $50 on the initial $100,000 purchase. Its terminal impact is $374.97 because the $50 would otherwise have compounded. The constant cost factor does not change SPY percentage drawdown or its peak, trough, or recovery dates.

## Same 11 completed market drawdown windows

Returns are each portfolio's close-valued equity from the listed S&P 500 peak date through the listed trough date. The same dates are used for every strategy; these are fixed market-event windows, not each portfolio's own peak/trough dates.

| Market event | Peak to trough | SPY, 5-bps entry | Candidate A | 100% QQQ | 50% QQQ / 50% SPY | 25% QQQ / 75% SPY |
|---|---|---:|---:|---:|---:|---:|
| Great Recession | 2007-10-09 to 2009-03-09 | -55.20% | -4.31% | -4.31% | -4.31% | -4.31% |
| 2015 correction | 2015-05-21 to 2015-08-25 | -11.86% | -11.86% | -11.09% | -11.44% | -11.64% |
| 2015-16 correction | 2015-11-03 to 2016-02-11 | -12.81% | -0.99% | -1.13% | -1.06% | -1.02% |
| 2018 volatility shock | 2018-01-26 to 2018-02-08 | -10.10% | -10.10% | -10.10% | -10.10% | -10.10% |
| 2018 Q4 decline | 2018-09-20 to 2018-12-24 | -19.34% | -7.35% | -8.05% | -7.67% | -7.50% |
| COVID decline | 2020-02-19 to 2020-03-23 | -33.70% | -1.65% | -1.65% | -1.65% | -1.65% |
| 2022 bear market | 2022-01-03 to 2022-10-12 | -24.50% | -13.91% | -17.29% | -15.60% | -14.75% |
| 2023 correction | 2023-07-31 to 2023-10-27 | -9.97% | -9.97% | -9.87% | -9.91% | -9.93% |
| 2025 correction | 2025-02-19 to 2025-04-08 | -18.76% | +0.57% | +0.57% | +0.57% | +0.57% |
| 2026 correction 1 | 2026-01-27 to 2026-03-30 | -8.88% | -8.88% | -8.88% | -8.88% | -8.88% |
| 2026 correction 2 | 2026-10-06 to 2026-11-20 | -11.46% | -11.46% | -11.46% | -11.46% | -11.46% |

### Interpretation

- The Great Recession remains the clearest separation: SPY lost 55.20%, while each candidate lost 4.31% over the same dates.
- The model did not avoid every correction. The 2015 correction, February 2018 shock, 2023, and both 2026 windows show little or no protection because the model was effectively in SPY.
- Candidate A lost 0.99% in 2015-16, 7.35% in 2018 Q4, 1.65% in COVID, and 13.91% in 2022, versus SPY losses of 12.81%, 19.34%, 33.70%, and 24.50%.
- The 100% QQQ challenger generated the most wealth but suffered larger losses than Candidate A in 2018 Q4 and 2022. The 25% QQQ challenger moderated those losses and had the shallowest full-sample maximum drawdown of the four candidates.
- Candidate A's own maximum drawdown occurred in 2011 (-17.31%), not during the Great Recession. The 100% and 50% QQQ variants' maximum drawdowns occurred in 2022.

## Method and limitations

- The SPY benchmark's original zero-cost terminal wealth was independently reproduced from the existing SPY split-adjusted, dividend-excluded OHLC plus dividend-action input using close-to-close total returns: (close_t + dividend_t) / prior_close - 1. The first valuation is the 2007-01-03 close, matching the candidate equity curves' starting valuation.
- One 5-bps buy-side cost is applied to the initial $100,000 SPY investment. No terminal sale cost is applied because portfolios are marked to market on 2026-12-03.
- Candidate daily equity curves are unchanged from the verified four-candidate diagnostic artifact; those candidates already use 5 bps per traded side on allocation turnover.
- This is a benchmark cost correction and event-window comparison, not a new strategy test. The 11 windows are the previously frozen review set, not an exhaustive list of every drawdown.
- SPY distributions are from the existing Yahoo action-field input, not a newly audited issuer-level SPY ledger. Candidate curves retain the adjusted-open approximation and exploratory mixed-source accounting. Explicit distribution reconciliation for SPY, QQQ, IEF, and XLP remains outstanding.

## Provenance

- Four-candidate artifact: run 48073029405, artifact 16173965560; ZIP SHA-256 c116d5b11ad01f18412288dd22c02b37d38bdd62709a0c602371d9ca1a303fb2.
- Candidate daily equity SHA-256: 941548964ac4c1284fb821d0ce2a0a9fde09b021e413477691182ee46636651d.
- SPY input CSV SHA-256: c64466137eb696f2f71547bf3bf07b04a274b52db19340ff0ca88ef96da5d3b9.
- Reproducibility script SHA-256: c1d52b582a21d5cab9bd1e4642eba451944129cec80ae645afd6f13a32652566.
- Costed SPY daily equity SHA-256: a7359ee62ab96ae2bdbb6df7ee810a736c1da15b9d6bf710a958b8d2fdd1bafb.
- Event returns SHA-256: 28938587edd6d7195bb1185cfe993e12de81e4c695b294dea14df8c76e0d377b.
- Event-window worst drawdowns SHA-256: bbe830b21d822de5774bffc6234c2e2d6f712c281783ceafa2ab34b315d5be3e.
- Matched-cost summary SHA-256: 6b076efe57a9273a1b57069fd4b9e477556cd6de57a757e4b3a14bdb60361fe3.

**Disposition:** The SPY benchmark cost mismatch is corrected. The four candidate definitions and results remain unchanged. No further theory test or optimization is initiated by this correction.
