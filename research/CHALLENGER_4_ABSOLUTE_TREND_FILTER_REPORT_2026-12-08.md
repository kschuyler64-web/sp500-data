# Challenger 4 — 10-Month Absolute Trend Filter (2026-12-08)

**Status: CALCULATED exploratory challenger; rejected in this tested form. No adoption. Leading Candidate A remains frozen.**

## Question and exact rule

Tested the proposed addition as a genuine alternative switching gate, not as an overlay layered on Candidate A. At each completed calendar month-end:

- Calculate each of SPY and QQQ's own 10-month simple moving average using adjusted month-end closes, including the current completed month.
- An ETF is eligible only when its adjusted close is strictly above its own 10-month SMA.
- Neither eligible: 75% IEF / 25% XLP.
- Only SPY eligible: 100% SPY.
- Only QQQ eligible: 100% QQQ.
- Both eligible: compare 14-month monthly Wilder RSI; if QQQ RSI is strictly higher, hold 50% QQQ / 50% SPY; otherwise 100% SPY.
- Signal at completed month-end; execute next common XNYS session open.

This version deliberately allows reentry when either equity regains its own trend, even if Candidate A's SPY/XLU ratio has not turned positive. It therefore **replaces Candidate A's SPY/XLU risk gate** for Challenger 4. Candidate A itself and the three previous challengers retain their original rules.

## Execution and validation

- GitHub Actions run: [48083613241](https://github.com/kschuyler64-web/sp500-data/actions/runs/48083613241) — completed successfully.
- Artifact: [absolute-trend-filter-challenger](https://github.com/kschuyler64-web/sp500-data/actions/runs/48083613241/artifacts/16178845638), artifact ID `16178845638`.
- Artifact ZIP: 602,501 bytes; SHA-256 `c367888683616cf0cfa85d26041ba2dbee1fc9f1c316f414d422a9971a23bb14`.
- Script: `research/absolute_trend_filter_challenger.py`; commit `8fc21bef8ccf0971ef397ae1e1bd1834634adcaa`.
- Workflow: `.github/workflows/absolute_trend_filter_challenger.yml`; commit `71d20c7192fa06c07406f8c34a944d763e59ec40`.
- Canonical Parquet: `https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet`.
- Five tickers: SPY, XLU, QQQ, IEF, XLP. Exact XNYS calendar validation passed for all five over 5,012 sessions, 2007-01-03 through 2026-12-03. Duplicate date/ticker, null/nonpositive required-price, and ticker-set checks passed.
- $100,000 starting capital; 5 bps per traded side; adjusted-open proxy = raw open × adjusted close / raw close.
- Candidate A control reproduced: $886,913.76 ending value, 11.5825% CAGR, -17.3093% max drawdown. The script stops if this baseline does not reproduce within tolerance.
- All five output-file SHA-256 values were independently checked against the artifact manifest. ZIP hash above.

## Full-period side-by-side results

| Strategy | Ending value | CAGR | Max DD | Ann. vol. | Sharpe rf=0 | One-way turnover | Changes |
|---|---:|---:|---:|---:|---:|---:|---:|
| Frozen Leading Candidate A | $886,913.76 | 11.5825% | -17.3093% | 12.2837% | 0.9553 | 60.0 | 30 |
| Challenger 1 — 100% QQQ when leading | $1,024,723.30 | 12.3947% | -19.0680% | 14.1878% | 0.8961 | 86.0 | 43 |
| Challenger 2 — 25% QQQ / 75% SPY | $924,614.77 | 11.8160% | -16.5447% | 12.5833% | 0.9522 | 66.5 | 43 |
| Challenger 3 — 50% QQQ / 50% SPY | $960,378.61 | 12.0293% | -17.1934% | 13.0086% | 0.9399 | 73.0 | 43 |
| **Challenger 4 — 10-month absolute trend filter** | **$484,391.55** | **8.2445%** | **-30.7095%** | **15.7734%** | **0.5823** | **97.0** | **63** |

Compared with Candidate A, Challenger 4:
- Ended $402,522 lower (45.4% less ending wealth).
- CAGR was lower by 3.3380 percentage points.
- Maximum drawdown was 13.4002 percentage points deeper.
- Annualized volatility was 3.4897 percentage points higher.
- Sharpe was lower by 0.3730.
- One-way turnover was 97 versus 60; allocation changes 63 versus 30.

Average weights: Challenger 4 held SPY 53.12%, QQQ 29.74%, IEF 12.85%, XLP 4.28%. Thus it was invested in equities approximately 82.86% of sessions, versus Candidate A's 62.49%. Candidate A's defensive sleeve averaged 37.51%; Challenger 4's defensive sleeve only 17.14%.

## Correction-window results

Peak-to-trough portfolio returns in the same 11 preselected review windows:

| Event | Candidate A | Challenger 4 |
|---|---:|---:|
| Great Recession | -4.31% | -23.17% |
| May-Aug 2015 | -11.86% | -11.44% |
| Nov 2015-Feb 2016 | -0.99% | -7.93% |
| Jan-Feb 2018 | -10.10% | -10.10% |
| Sep-Dec 2018 | -7.35% | -21.04% |
| COVID decline | -1.65% | -27.95% |
| 2022 bear market | -13.91% | -27.80% |
| Jul-Oct 2023 | -9.97% | -9.91% |
| Feb-Apr 2025 | +0.57% | -11.83% |
| Jan-Mar 2026 | -8.88% | -8.88% |
| Oct-Nov 2026 | -11.46% | -11.46% |

Challenger 4 was better in 2 windows, worse in 6, and effectively unchanged in 3. Its especially poor results in the Great Recession, 2018 Q4, COVID, and 2022 show that the monthly 10-month trend gate did not reliably move to defense early enough in abrupt or sustained declines. The worst full-sample drawdown for Challenger 4 was -30.71%, from December 27, 2021 to March 13, 2023.

## Interpretation and decision

**The proposed mechanism failed this test.** In this particular implementation, it did not improve switching. It reduced time in IEF/XLP substantially, remained exposed to equities through several major declines, and increased turnover. It produced lower wealth and materially worse risk-adjusted results than all three existing strategies except it was worse even than Candidate A by a wide margin.

The main structural issue is that the standalone SPY/QQQ trend gate replaced Candidate A's SPY/XLU ratio gate. The 10-month moving average can be slow to confirm a deterioration, while allowing either equity to remain eligible can keep the portfolio invested when Candidate A has already moved defensive. This is not evidence that every possible use of an absolute trend filter is ineffective; it is evidence against this exact replacement-gate version.

**Do not promote Challenger 4. Do not modify Candidate A or the existing challengers.** No additional variation (such as layering the filter over Candidate A) was tested or authorized by this run. The adjusted-open proxy is not a fully reconciled explicit-distribution cashflow engine; this limitation remains, although it does not explain away the large measured underperformance.

## Output hashes

- `summary.csv`: `2e77fdd320336281927501ac240fe3c6c1895c6500b8655d2ddd6665f2771991`
- `daily_equity.csv`: `1723ea6df475114a27402ba02436317c20921fb07592170988db2f443a26bfa8`
- `monthly_signals.csv`: `c74e9541f4a932fee54765236af0167961f88d4dac9cfaf0b0256d6e5ec955f3`
- `event_windows.csv`: `c8c0f38de090ae139f1d0366ace83e37e51c5b1bfba0718039692ef6d5b7655f`
- `methodology.json`: `1e81c77e5d88efd2337eca3fe0c3a7bda4ac0682fc8c1f5dc86697c69a73db8c`
