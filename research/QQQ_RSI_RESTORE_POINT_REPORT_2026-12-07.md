# QQQ Monthly RSI Leadership / SPY Restore Point — Results

**Date:** 2026-12-07  
**Status:** Completed exploratory challenger; not adopted.  
**Workflow run:** `47927686642`  
**Workflow artifact:** `16108861549` (`xlu-ratio-momentum-results`)  
**Artifact SHA-256:** `74f8b4149e0fd8d219b4404f19042b481cf94e478f82268aa492e81633844ee5`  
**Workflow commit:** `50a0fd78c12fe7578851c5118be7bcbbbd6dc1f3`  
**Challenger script commit:** `09ce284daeacec1b3f9cf9940a8622ecc0eba2e7`

## Executive result

The monthly RSI leadership overlay improved long-run ending wealth and CAGR versus frozen Leading Candidate A, but it did **not** improve risk-adjusted performance or downside protection.

- Challenger ended at **$1,024,723.30**, versus **$886,913.76** for Candidate A: **+$137,809.54 (+15.54%)**.
- CAGR improved from **11.5825% to 12.3947%** (**+0.8122 percentage points**).
- Maximum drawdown worsened from **-17.3093% to -19.0680%** (**1.7587 percentage points deeper**).
- Annualized volatility increased from **12.2825% to 14.1864%**.
- Sharpe (risk-free rate zero) declined from **0.9552 to 0.8960**.
- The QQQ version therefore looks like a growth-enhancing overlay, not a risk-adjusted improvement. The simple Restore Point did not reliably protect against QQQ-led drawdowns.

## Test definition

### Frozen Candidate A control
- At completed month-end, calculate adjusted-close SPY / XLU.
- Compare the current ratio with its value 10 completed months earlier.
- Positive change: 100% SPY.
- Equal or negative: 75% IEF / 25% XLP.
- Execute at the next common trading-session open.
- Initial capital $100,000; transaction cost 5 bps per traded side.

### QQQ challenger
- The frozen SPY/XLU signal and defensive allocation remain unchanged.
- Only when the base model is risk-on, compare QQQ 14-month Wilder RSI with SPY 14-month Wilder RSI at completed month-end.
- If QQQ RSI is strictly greater, hold 100% QQQ.
- If QQQ RSI is equal to or below SPY RSI, revert to 100% SPY: the **SPY Restore Point**.
- When the frozen base signal is defensive, hold 75% IEF / 25% XLP regardless of RSI.
- Execute at the next common trading-session open.
- RSI is computed from monthly adjusted closes, with a 14-month arithmetic seed followed by Wilder smoothing.

**Warm-up correction:** The first run was discarded because it unintentionally allowed pre-2007 history to initialize Candidate A's 10-month SPY/XLU signal. The corrected run uses pre-start data only to initialize RSI. Candidate A's 10-month signal lookback begins at the portfolio start, exactly preserving its original in-sample warm-up behavior. The corrected run also computes the control and challenger on the same 5,012-session calendar. The paired Candidate A control exactly reproduces the original 5-bps result.

## Full-period results

Period: **2007-01-03 through 2026-12-03**; 5,012 common sessions; $100,000 initial capital.

| Metric | Frozen Candidate A | QQQ RSI Restore Point |
|---|---:|---:|
| Ending value | $886,913.76 | **$1,024,723.30** |
| CAGR | 11.5825% | **12.3947%** |
| Maximum drawdown | **-17.3093%** | -19.0680% |
| Annualized volatility | **12.2825%** | 14.1864% |
| Sharpe, rf=0 | **0.9552** | 0.8960 |
| One-way turnover | 60.0 | 86.0 |
| Allocation changes | 30 | 43 |
| Average SPY weight | 62.49% | 21.31% |
| Average QQQ weight | 0.00% | 41.18% |
| Average IEF weight | 28.13% | 28.13% |
| Average XLP weight | 9.38% | 9.38% |

For context, the SPY buy-and-hold row in the same canonical-data package reports **$749,938.50**, **10.6465% CAGR**, and **-55.2014% max drawdown** at **0 bps**. That benchmark is not perfectly cost-matched to the 5-bps strategies; preserve this caveat.

The two models had the same defensive exposure (37.51% of sessions) because the underlying Candidate A signal was unchanged. The challenger split the risk-on allocation between QQQ (41.18% of all sessions) and SPY (21.31%).

## Great Recession — reported separately

S&P 500 price decline: **-56.8%** (2007-10-09 to 2009-03-09). SPY total return: **-49.77%**.

| Metric | Frozen Candidate A | QQQ RSI Restore Point |
|---|---:|---:|
| Portfolio return | -4.31% | -4.31% |
| Worst drawdown within interval | -9.92% | -9.92% |
| Allocation at S&P peak → trough | SPY → 75/25 IEF/XLP | SPY → 75/25 IEF/XLP |

The results are identical because the base model moved to its defensive allocation on 2007-12-03 and remained defensive through the March 2009 trough. The QQQ overlay did not begin affecting the portfolio until the 2009 recovery.

## Ten previously used S&P 500 declines of 9% or more

Returns are measured from the S&P peak date to the trough date using strategy end-of-day equity. “Worst DD” is the strategy's drawdown from its own running peak within that event window.

| S&P decline window | S&P price decline | SPY total return | Candidate A return | QQQ challenger return | A worst DD | QQQ worst DD |
|---|---:|---:|---:|---:|---:|---:|
| May 21–Aug 25, 2015 | -12.4% | -11.86% | -11.86% | **-11.09%** | -11.91% | -13.94% |
| Nov 3, 2015–Feb 11, 2016 | -13.3% | -12.81% | **-0.99%** | -1.13% | -4.63% | -4.78% |
| Jan 26–Feb 8, 2018 | -10.2% | -10.10% | -10.10% | -10.10% | -10.10% | -10.10% |
| Sep 20–Dec 24, 2018 | -19.8% | -19.34% | **-7.35%** | -8.05% | -9.72% | -12.32% |
| Feb 19–Mar 23, 2020 | -33.9% | -33.70% | -1.65% | -1.65% | -5.42% | -5.42% |
| Jan 3–Oct 12, 2022 | -25.4% | -24.50% | **-13.91%** | -17.29% | -14.57% | -17.93% |
| Jul 31–Oct 27, 2023 | -10.3% | -9.97% | -9.97% | **-9.87%** | -9.97% | -10.30% |
| Feb 19–Apr 8, 2025 | -18.9% | -18.76% | +0.57% | +0.57% | -2.78% | -2.78% |
| Jan 27–Mar 30, 2026 | -9.1% | -8.88% | -8.88% | -8.88% | -8.88% | -8.88% |
| Oct 6–Nov 20, 2026 | -11.6% | -11.46% | -11.46% | -11.46% | -11.46% | -11.46% |

Across these ten declines, the QQQ challenger had a better peak-to-trough return in two, worse in three, and the same in five. Its event drawdown was deeper in several periods, particularly 2015 and 2022. The 2022 episode is the clearest warning: QQQ exposure worsened the event return by 3.38 percentage points versus Candidate A.

## Restore Point behavior

Among the 140 valid risk-on month-end observations during the test, QQQ's 14-month RSI was greater than SPY's in 98 months (70%). The portfolio held QQQ on 2,064 sessions (41.18% of the full sample).

The model made seven distinct QQQ-to-SPY Restore Point transitions, executed on:
- 2012-11-01
- 2014-04-01
- 2017-07-03
- 2022-02-01
- 2023-05-01
- 2024-08-01
- 2026-08-03

These are not defensive exits. The model returned to SPY because QQQ no longer had the higher monthly RSI while Candidate A remained risk-on. Separately, nine QQQ-to-defensive transitions occurred when the original Candidate A signal turned defensive.

## Interpretation

The experiment supports one limited claim: QQQ leadership, measured this way, added substantial long-run growth in this sample. It does **not** support the stronger claim that the RSI Restore Point made the portfolio safer or improved risk-adjusted returns.

The added CAGR came with:
- a deeper maximum drawdown,
- higher annualized volatility,
- a lower Sharpe ratio,
- 43% more one-way turnover, and
- worse outcomes in important declines, especially 2018 Q4 and 2022.

The Restore Point did switch QQQ back to SPY on seven occasions, but moving from QQQ to SPY is not a defensive action. It cannot protect the portfolio when both growth and broad-market equities are falling. The base Candidate A defensive signal remains the only mechanism that moves the portfolio to IEF/XLP.

**Disposition:** Keep this as an isolated challenger. Do not change frozen Leading Candidate A. A decision to use QQQ would be a deliberate trade-off toward higher growth and greater drawdown/volatility, not a demonstrated improvement in risk-adjusted performance.

## Data and engine limitations

- Canonical upstream Parquet: https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet
- Required symbols SPY, XLU, QQQ, IEF, XLP were present.
- Both paired portfolios use 5,012 identical common sessions and 5 bps per traded side.
- Adjusted open is approximated as raw open × adjusted close / raw close, matching the existing Candidate A pipeline. This is not an explicit distribution cashflow ledger.
- Results are reproducible exploratory evidence, not final fully reconciled live-trading validation.
