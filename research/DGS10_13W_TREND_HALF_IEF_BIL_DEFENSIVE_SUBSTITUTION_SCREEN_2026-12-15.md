# DGS10 13-Week Yield Trend — Half IEF-to-BIL Defensive Substitution — 2026-12-15

> **Superseded for DGS10 timing.** This initial screen used a one-calendar-day availability shortcut that was too early for H.15's 4:15 p.m. ET release. Use the authoritative H.15 release-aware rerun in [DGS10_H15_RELEASE_AWARE_HALF_IEF_BIL_SCREEN_2026-12-15.md](DGS10_H15_RELEASE_AWARE_HALF_IEF_BIL_SCREEN_2026-12-15.md), run 49564885833. The corrected run preserves the 2021-2026 improvement but modestly changes full-sample results and the latest as-of yield signal. This original artifact remains only as an audit trail.


**Status: PROMISING RISK-REDUCTION CHALLENGER; not adopted pending validation.** Candidate A and Candidate B remain unchanged.

## Rule tested

At each completed month-end risk-off signal:
- If the latest DGS10 available by that close is above its value 65 XNYS sessions earlier (approximately 13 weeks), replace **half of the 75% IEF sleeve** with BIL: **37.5% IEF / 37.5% BIL / 25% XLP**.
- If the 13-week yield change is zero or negative, retain **75% IEF / 25% XLP**.
- This affects only the defensive allocation. Risk-on SPY/QQQ rules and the frozen 4%/1% early-entry state machine are unchanged. Early entry saves/restores the exact pre-entry allocation, including the IEF/BIL mix.
- DGS10 is treated as available the next calendar day; the signal uses only values available by month-end close. Execute next eligible XNYS open.
- BIL uses Yahoo split-adjusted dividend-excluded OHLC plus the reconciled SSGA distribution ledger. Cost remains 5 bps per traded side.

## Full-sample results

Test period: **2007-06-01 through 2026-12-14**, 4,916 XNYS sessions.

| Model | Version | Ending value | CAGR | Max drawdown | Annualized volatility | Sharpe (rf=0) |
|---|---|---:|---:|---:|---:|---:|
| A | Existing IEF/XLP control | $925,706 | 12.0645% | -17.3093% | 12.5382% | 0.9731 |
| A | Half IEF-to-BIL | $895,450 | 11.8741% | -17.3093% | 12.4492% | 0.9654 |
| B | Existing IEF/XLP control | $1,066,200 | 12.8779% | -19.2470% | 14.4436% | 0.9127 |
| B | Half IEF-to-BIL | $1,031,345 | 12.6861% | -18.1281% | 14.3664% | 0.9050 |

- Ending wealth fell about **3.27%** for both models; full-sample CAGR fell about **0.19 percentage points**.
- Candidate A's full-sample maximum drawdown was unchanged. Candidate B's improved by **1.12 percentage points**.
- Volatility declined modestly, but full-sample Sharpe was slightly lower.

## Regime comparison

| Period | Model | Control CAGR | Half-substitution CAGR | Control max DD | Half-substitution max DD |
|---|---|---:|---:|---:|---:|
| 2007-2010 | A | 9.07% | 8.91% | -15.70% | -15.70% |
| 2011-2020 | A | 13.94% | 13.47% | -17.31% | -17.31% |
| 2021-2026 | A | 11.15% | 11.40% | -15.64% | -14.67% |
| 2007-2010 | B | 10.04% | 9.88% | -15.61% | -15.61% |
| 2011-2020 | B | 15.99% | 15.51% | -16.10% | -16.10% |
| 2021-2026 | B | 9.63% | 9.88% | -19.25% | -18.13% |

During the 2021-2026 overlap:
- Candidate A CAGR improved **0.25 percentage points**, max drawdown improved **0.97 points**, and Sharpe improved from 0.8979 to 0.9337.
- Candidate B CAGR improved **0.25 percentage points**, max drawdown improved **1.12 points**, and Sharpe improved from 0.6694 to 0.6919.

In 2011-2020, CAGR fell about 0.47-0.48 percentage points for both models. The effect remains regime-dependent.

Selected correction windows:
- 2022 bear market peak-to-trough: A improved from -12.37% to -10.55%; B from -15.81% to -14.07%.
- 2018 Q4 peak-to-trough worsened: A from -9.39% to -10.37%; B from -10.07% to -11.04%.

The half-substitution challenger used a BIL defensive target on 752 sessions (about 15.3% of the sample), with average target BIL weight of 4.28%.

## Current signal

Latest DGS10 observation available by the 2026-12-14 close was **4.88%** (2026-12-11 observation). Its 13-week change was **-0.07 percentage points**. The yield trend is therefore not positive; if the base model were defensive at this signal, it would retain 75% IEF / 25% XLP.

## Interpretation and next action

This is a better balance than replacing all of IEF: it preserves much of the 2021-2026 improvement while reducing the full-sample CAGR penalty from about 0.40 to about 0.19 percentage points. It also improves Candidate B's full-sample maximum drawdown by 1.12 points.

However, it is **not yet a proven overall improvement**: full-sample CAGR and Sharpe remain slightly lower, and the 2018 Q4 correction worsens. Do not adopt it yet.

Because it is the strongest risk-reduction challenger in this research batch, it now merits the targeted validation the user requested after a promising theory:
1. Audit the BIL Yahoo OHLC against an independent price/NAV source and the reconciled distribution ledger.
2. Verify the DGS10 release-time/availability convention against Treasury H.15 and ALFRED where possible.
3. Re-run the half-substitution challenger through the explicit-cashflow accounting engine used for the client-ready model benchmarks.
4. Only then decide whether the trade-off is worth retaining as a candidate.

## Data provenance and limitations

- Price snapshot SHA-256: `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`.
- FRED DGS10 CSV SHA-256: `a7fd97300ceab88575e387043854d621e6bdfad10d8a31e70de268d02a8dd8f5`.
- BIL Yahoo split-adjusted OHLC SHA-256: `b7dcf23d3a8faf54faf387dab1a0d536564c68b045a21e2b256082f032a7afd5`.
- BIL reconciled SSGA distribution ledger SHA-256: `a630442ac2452eed9a822298f4926b2487d89752714d8a77e7d353109c420d6a`.
- DGS10 is a current FRED history download, not an ALFRED point-in-time vintage. The next-calendar-day availability lag is conservative but should be confirmed.
- Core ETFs use adjusted-open / adjusted-close proxy accounting; BIL uses split-adjusted raw OHLC plus distribution cashflow. This is not the explicit-cashflow audit engine. Absolute performance figures are preliminary.

## Reproducibility

- Script: `research/dgs10_yield_trend_defensive_bil_half_substitution_screen.py`
- Workflow: `.github/workflows/dgs10-yield-trend-defensive-bil-half-substitution-screen.yml`
- Successful run: `49562264312`
- Workflow URL: https://github.com/kschuyler64-web/sp500-data/actions/runs/49562264312
- Artifact ID: `16892395572`
- Artifact SHA-256 digest: `efac7084db81394bbc51b846262708e60a66df2bbb50c79f105c1dba57543a01`
- Code/workflow commit: `9b61bc97e6a99ee8c9ca72337ef5d4b525674c2d`
