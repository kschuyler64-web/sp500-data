# DGS10 13-Week Yield Trend — Defensive BIL Substitution Screen — 2026-12-15

> **Preliminary timing only; superseded for DGS10 availability.** This 100% IEF-to-BIL screen used a one-calendar-day availability shortcut that was too early for H.15's 4:15 p.m. ET release. The corrected H.15-aware half-substitution screen is authoritative for the current challenger: [DGS10_H15_RELEASE_AWARE_HALF_IEF_BIL_SCREEN_2026-12-15.md](DGS10_H15_RELEASE_AWARE_HALF_IEF_BIL_SCREEN_2026-12-15.md), run 49564885833. The 100% replacement has not been rerun with corrected H.15 timing; do not use this report's current-signal reading as authoritative.


**Status: PROMISING REGIME-DEPENDENT CHALLENGER; not adopted.** Candidate A and Candidate B remain unchanged.

## Hypothesis

When the base model is risk-off, rising 10-year Treasury yields can create duration risk for the 75% IEF defensive sleeve. Test whether replacing that 75% IEF sleeve with 75% BIL when the 10-year yield has risen over the prior 13 XNYS weeks reduces drawdown in rising-rate regimes.

## Rule tested

- At each completed month-end risk-off signal, use the latest DGS10 observation available by that month-end close.
- Compare DGS10 with its value 65 XNYS sessions earlier (approximately 13 weeks).
- If the change is strictly positive, the challenger uses **75% BIL / 25% XLP** instead of **75% IEF / 25% XLP**.
- If the change is zero or negative, retain 75% IEF / 25% XLP.
- The signal affects only the defensive allocation. Risk-on SPY/QQQ rules remain unchanged.
- The frozen 4%/1% early-entry sleeve remains unchanged and saves/restores the exact pre-entry defensive allocation, including BIL when applicable.
- DGS10 observations are treated as available one calendar day after observation date; the model uses only values available by the month-end signal close. Execution is next eligible XNYS open.
- 5 bps per traded side.

## Full-sample results

Test period: **2007-06-01 through 2026-12-14**, 4,916 XNYS sessions. June 2007 is the first full month available after BIL began trading.

| Model | Version | Ending value | CAGR | Max drawdown | Annualized volatility | Sharpe (rf=0) |
|---|---|---:|---:|---:|---:|---:|
| A | Existing IEF/XLP control | $925,706 | 12.0645% | -17.3093% | 12.5382% | 0.9731 |
| A | 13-week yield / BIL switch | $863,851 | 11.6685% | -17.3093% | 12.4250% | 0.9522 |
| B | Existing IEF/XLP control | $1,066,200 | 12.8779% | -19.2470% | 14.4436% | 0.9127 |
| B | 13-week yield / BIL switch | $994,946 | 12.4790% | -17.0494% | 14.3454% | 0.8932 |

Full-sample ending wealth fell about **6.7%** for both models and CAGR fell about **0.40 percentage points**. Candidate A's maximum drawdown was unchanged; Candidate B's maximum drawdown improved by about **2.20 percentage points**. Full-sample Sharpe was slightly lower.

## Regime comparison

| Period | Model | Control CAGR | Yield/BIL CAGR | Control max DD | Yield/BIL max DD |
|---|---|---:|---:|---:|---:|
| 2007-2010 | A | 9.07% | 8.72% | -15.70% | -15.70% |
| 2011-2020 | A | 13.94% | 13.00% | -17.31% | -17.31% |
| 2021-2026 | A | 11.15% | 11.64% | -15.64% | -13.73% |
| 2007-2010 | B | 10.04% | 9.68% | -15.61% | -15.61% |
| 2011-2020 | B | 15.99% | 15.02% | -16.10% | -16.10% |
| 2021-2026 | B | 9.63% | 10.11% | -19.25% | -17.05% |

The effect is strongly regime-dependent:
- In the **2021-2026** overlap, Candidate A CAGR improved by about 0.49 percentage points and max drawdown improved by 1.91 points. Candidate B CAGR improved by about 0.48 points and max drawdown improved by 2.20 points. Sharpe improved for both.
- In 2011-2020, CAGR fell by about 0.94-0.96 points for both candidates, with no max-drawdown improvement.
- The selected 2022 bear-market window improved materially: A peak-to-trough loss changed from -12.37% to -8.73%; B from -15.81% to -12.32%.
- The selected 2018 Q4 window worsened: A changed from -9.39% to -11.33%; B from -10.07% to -12.00%.

The challenger used a BIL defensive target on 752 sessions (about 15.3% of the test period). Average target weights shifted from 23.09% IEF / 0% BIL in the control to 14.52% IEF / 8.57% BIL in the challenger.

## Current signal

Latest DGS10 observation available by the 2026-12-14 close: **4.88%**, observation dated 2026-12-11. Its 13-week change was **-0.07 percentage points**, so the rule is currently **not** in the rising-yield regime. If the base model were defensive at this latest signal, it would retain 75% IEF / 25% XLP.

## Disposition

This is the first challenger in this batch to show a meaningful improvement in a specific regime, including better 2021-2026 CAGR, drawdown, and Sharpe for both candidates. However, the full-sample CAGR penalty and weaker 2011-2020 performance mean the full 75% IEF-to-BIL substitution is **not** ready for adoption.

**Next fixed robustness test:** substitute only half of the 75% IEF sleeve when the same 13-week DGS10 signal is positive, producing 37.5% IEF / 37.5% BIL / 25% XLP. This is a single predeclared partial-substitution test, not a threshold sweep. If it preserves much of the 2021-2026 benefit while reducing the earlier-period return penalty, it may merit deeper data/accounting validation.

## Data provenance and limitations

- Price snapshot SHA-256: `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`.
- FRED DGS10 CSV SHA-256: `a7fd97300ceab88575e387043854d621e6bdfad10d8a31e70de268d02a8dd8f5`.
- BIL Yahoo split-adjusted OHLC SHA-256: `b7dcf23d3a8faf54faf387dab1a0d536564c68b045a21e2b256082f032a7afd5`.
- BIL reconciled SSGA distribution ledger SHA-256: `a630442ac2452eed9a822298f4926b2487d89752714d8a77e7d353109c420d6a`.
- BIL uses dividend-excluded Yahoo OHLC plus SSGA distributions credited to prior-close BIL holders in the overnight gap. The ledger is reconciled, but the Yahoo BIL OHLC/ledger alignment was not re-audited in this run.
- DGS10 uses a current FRED history download, not a point-in-time ALFRED vintage reconstruction. A next-calendar-day availability lag is applied.
- Core ETF returns use adjusted-open / adjusted-close proxy accounting. This is not the previous explicit-cashflow audit engine. Absolute performance figures are preliminary; matched comparisons are the relevant screening result.

## Reproducibility

- Script: `research/dgs10_yield_trend_defensive_bil_screen.py`
- Workflow: `.github/workflows/dgs10-yield-trend-defensive-bil-screen.yml`
- Successful run: `49561624289`
- Workflow URL: https://github.com/kschuyler64-web/sp500-data/actions/runs/49561624289
- Artifact ID: `16891100417`
- Artifact SHA-256 digest: `37892c0e22dc2e128cd01247cd9e8a0e4e61dc2a96924f79b7739ab255dac848`
- Code/workflow commit: `e14af692c259d2f401dec5a9418b3d16dc9255e8`
