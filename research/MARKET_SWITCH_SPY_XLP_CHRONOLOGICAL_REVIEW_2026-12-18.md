# SPY/XLP Relative-Momentum Review — 2026-12-18

## Status

Exploratory discovery only. Neither rule has been audited on the canonical portfolio accounting engine or compared with frozen Candidate A/B. Do not promote or trade from these results.

## Baseline data and execution

Source: Yahoo Finance through yfinance, `auto_adjust=True`; common SPY/XLP sessions; signal from completed adjusted close; next-session adjusted open target; open-to-next-open returns; 5 bps per traded side; full switch incurs 10 bps of NAV turnover; initial purchase fee 5 bps.

- 5,022 observations, 2007-01-03 through 2026-12-17.
- Relative momentum: SPY/XLP ratio compared with its value 252 sessions earlier.
- Initial state is XLP; the daily signal is shifted one session before execution.
- All results are exploratory and depend on Yahoo adjusted OHLC; no independent corporate-action validation in this screen.

## Full-period results

| Rule | Ending value | CAGR | Max drawdown | Volatility | Sharpe (rf=0) | Switches | SPY exposure |
|---|---:|---:|---:|---:|---:|---:|---:|
| Daily 12-month relative momentum | $912,148 | 11.731% | -33.448% | 16.442% | 0.757 | 120 | 56.13% |
| 12-month momentum, two-close persistence | $972,669 | 12.092% | -33.448% | 16.440% | 0.777 | 62 | 56.15% |
| SPY buy and hold | $722,108 | 10.429% | -55.423% | 18.960% | 0.618 | 0 | 100% |
| XLP buy and hold | $574,053 | 9.165% | -33.448% | 15.657% | 0.639 | 0 | 0% |

Two-close persistence means the existing holding is retained until two consecutive completed daily closes confirm the opposite 12-month relative-momentum state. This is one fixed challenger, not a parameter optimization.

The two-close version reduced switches from 120 to 62, raised ending wealth by about $60,521, raised CAGR by about 0.36 percentage points, improved the zero-rate Sharpe modestly, and did not worsen the historical maximum drawdown. Median uninterrupted holding spell increased from 4 sessions to 13 sessions. Both rules' maximum drawdown occurred during the 2008–09 financial crisis, with a peak on 2008-09-18 and trough on 2009-03-09; the two-close version recovered its prior high earlier (2010-03-22 vs 2010-04-23).

This is promising evidence that a modest persistence requirement may reduce daily sign-flip churn. It is not proof of robustness: the rule was tested on the same discovery sample and needs an out-of-sample/holdout evaluation.

## Matched chronological block returns

Each block compounds its own daily returns, resetting the block's start value to 1.0. The 2023–2026 block is partial through 2026-12-17.

| Period | Daily MOM12 | MOM12 + persistence | SPY buy & hold | XLP buy & hold |
|---|---:|---:|---:|---:|
| 2007–2010 | +21.4% | +28.3% | -3.1% | +25.2% |
| 2011–2014 | +78.3% | +77.5% | +76.8% | +84.4% |
| 2015–2019 | +61.4% | +63.9% | +73.0% | +48.4% |
| 2020–2022 | +39.0% | +35.1% | +24.6% | +27.8% |
| 2023–2026* | +87.8% | +92.8% | +95.6% | +31.1% |

The strategy did not beat SPY in every block: it lagged in 2015–19 and 2023–26. Persistence did not outperform the original rule in every block either; it surrendered some return in 2011–14 and 2020–22. Its overall advantage came from a combination of avoiding some switches and holding through favorable relative trends. It is important not to overstate the block consistency.

## Switch-frequency diagnostic

- Daily MOM12 generated 120 switches and 121 uninterrupted holding spells; median spell 4 sessions.
- Two-close persistence generated 62 switches and 63 spells; median spell 13 sessions.
- The original rule had one-session spells; the persistence version's minimum spell was two sessions.

This strongly supports testing a confirmation/hysteresis concept further. It does not justify searching many confirmation lengths or thresholds. Keep two consecutive closes as the sole persistence challenger until it has been tested against the frozen models and a chronological holdout.

## Pair-screen persistence comparison

The fixed two-close confirmation was applied to the same six-pair screen. Relative to the unconfirmed MOM12 rule, ending wealth/CAGR improved for five of six pairs; SPY/USMV was the exception. This may indicate that two-close persistence is a general churn-control improvement rather than an XLP-specific discovery. It remains an exploratory finding because pair samples and return histories differ.

| Pair | MOM12 CAGR | Persistence CAGR | MOM12 switches | Persistence switches |
|---|---:|---:|---:|---:|
| SPY/XLP | 11.73% | 12.09% | 120 | 62 |
| SPY/IEF | 6.05% | 6.99% | 121 | 75 |
| QQQ/SPY | 13.31% | 13.69% | 125 | 59 |
| SPY/USMV* | 13.61% | 13.16% | 66 | 38 |
| VUG/VTV | 10.92% | 11.47% | 148 | 68 |
| VCR/VDC | 10.22% | 11.17% | 148 | 88 |

*SPY/USMV begins later due to USMV's inception/history. Its sample is shorter and must not be ranked directly against the full-period pairs.

## Data-quality issue requiring resolution

The project's official distribution reconciliation summary records an XLP distribution conflict on 2009-12-18:

- Issuer/SSGA amount: $0.171410 per share.
- Yahoo amount: $0.249000 per share.
- Difference: $0.077590 per share.

This is a material one-event discrepancy. The Yahoo auto-adjusted-price discovery test may reflect Yahoo's treatment of that event. Before a total-return portfolio comparison, resolve the event using issuer evidence and use one consistent, audited price/distribution basis. Do not assume the discrepancy is immaterial merely because it is one event.

Other documented reconciliations include one SPY amount conflict (2021-12-17) and one IEF issuer-only event. QQQ's historical price/action reconciliation was still pending in the official-only audit manifest; that matters when comparing against Candidate B.

## Next gates

1. Resolve the 2009-12-18 XLP distribution discrepancy against issuer records.
2. Use the canonical frozen price snapshot and audited distributions to reconstruct SPY/XLP with ex-date entitlement, payable-date cashflow treatment, and 5 bps per traded side.
3. Run a chronological holdout without changing the two-close rule after seeing the results.
4. Compare the challenger against frozen Candidate A, frozen Candidate B, and SPY buy-and-hold on identical dates and data.
5. Include drawdown windows, recovery dates, turnover, time in each ETF, whipsaw count, and reentry/rotation lag.
6. Keep BIL out of this Market Switch workstream and do not modify Candidate A or B.

## Reproducibility

- Repository: `kschuyler64-web/sp500-data`
- Script: `research/market_switch_pair_screen.py`
- Workflow: `.github/workflows/market-switch-pair-screen.yml`
- Baseline daily-path artifact run: 50372460048, artifact 17260369317.
- Matched benchmark-path artifact run: 50373059825, artifact 17261370787.
- Two-close persistence artifact run: 50373147061, artifact 17259319055.
- Latest script exports daily strategy and benchmark paths, ratio values, raw MOM12 signal, and adjusted open prices for SPY/XLP.
