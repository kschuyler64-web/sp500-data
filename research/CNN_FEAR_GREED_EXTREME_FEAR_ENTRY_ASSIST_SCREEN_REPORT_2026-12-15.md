# CNN Fear & Greed Extreme-Fear Entry Assist — Current Client-Ready A/B — 2026-12-15

**Status: PROMISING RETURN-ENHANCEMENT CHALLENGER; not adopted.** Candidate A and Candidate B remain unchanged.

## Hypothesis and rule

Keep the mandatory 4% SPY rebound from the running low. Normally, an early entry also requires 20-session annualized realized volatility to be lower than its value three sessions earlier. Test whether a **prior-session CNN Fear & Greed score of 25 or lower** (Extreme Fear) can substitute for that declining-volatility confirmation when the 4% rebound has occurred.

- If the volatility gate is true, the existing early-entry rule proceeds unchanged.
- If volatility gate is false but the exact prior-session CNN score is 25 or lower, permit the same early-entry allocation: 50% SPY plus 50% of the saved pre-entry allocation.
- The existing 1% buffered reversal, saved-allocation restoration, and fresh-lower-close rearming remain unchanged.
- No early entry occurs without the 4% rebound.
- The sentiment assist is active only in the CNN-era sample beginning 2021-02-01. If an exact prior-session observation is missing, sentiment confirmation is disabled for that session.
- Signals are evaluated after the close and execute at the next eligible XNYS open. Trading cost is 5 bps per traded side.

## Full-sample results: 2011-01-03 through 2026-12-14

| Model | Version | Ending value | CAGR | Max drawdown | Annualized volatility | Sharpe (rf=0) |
|---|---|---:|---:|---:|---:|---:|
| A | Existing control | $672,619 | 12.6972% | -17.3093% | 12.3084% | 1.0340 |
| A | Extreme-fear assist | $695,325 | 12.9321% | -17.3093% | 12.3807% | 1.0455 |
| B | Existing control | $745,141 | 13.4233% | -19.2467% | 14.5579% | 0.9392 |
| B | Extreme-fear assist | $770,293 | 13.6596% | -19.3138% | 14.6190% | 0.9502 |

- Ending wealth increased about **3.38%** for both candidates.
- CAGR improved by **0.235 percentage points** for A and **0.236 percentage points** for B.
- Sharpe improved slightly for both.
- Candidate A maximum drawdown was unchanged. Candidate B maximum drawdown worsened by about **0.067 percentage points**.

## CNN-era overlap: 2021-02-01 through 2026-12-14

| Model | Version | CAGR | Max drawdown | Sharpe (rf=0) |
|---|---|---:|---:|---:|
| A | Existing control | 11.1518% | -15.6410% | 0.8979 |
| A | Extreme-fear assist | 11.7828% | -15.6382% | 0.9306 |
| B | Existing control | 9.6316% | -19.2467% | 0.6695 |
| B | Extreme-fear assist | 10.2539% | -19.3138% | 0.7004 |

The overlap CAGR improved by about 0.63 points for A and 0.62 points for B. Sharpe improved for both. Maximum drawdown was essentially unchanged for A and slightly worse for B.

## Behavior and important risk

- Early entries remained at 22 for each candidate.
- Buffered reversal exits declined from 16 to 15.
- The assist supplied confirmation for **7 additional entry signals** when the volatility gate was false.
- Unconfirmed 4% rebound signals fell from 55 to 32.
- Early-entry exposure increased from 773 to 828 sessions.
- Average SPY exposure rose by about 0.70 percentage points.

The most important adverse result is the **2022 bear market**: the assist allowed earlier exposure during a prolonged decline. The selected peak-to-trough loss worsened:
- Candidate A: -12.37% to -14.26%.
- Candidate B: -15.81% to -17.63%.

This is not a pure risk-reduction improvement. It appears to improve recovery participation and returns, while exposing the model to more risk in at least one important bear-market episode.

## Disposition

**Keep as a promising challenger, not an adopted rule.** It is the strongest sentiment-based return-enhancement result so far, but the 2022 drawdown penalty must be addressed. The half IEF-to-BIL rising-yield defensive challenger showed the opposite strength: it reduced 2022 losses, while the fear assist improves early-entry participation.

The next test should be a controlled 2×2 ablation:
1. Existing A/B control.
2. Extreme-fear entry assist only.
3. Half IEF-to-BIL substitution only.
4. Both together.

This will establish whether the two ideas complement each other, particularly whether the defensive BIL substitution offsets the fear-assist's 2022 drawdown penalty. Do not change the live model before that comparison and the required data validation.

## Data provenance and limitations

- Price snapshot SHA-256: `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`.
- Fear & Greed CSV SHA-256: `d21365e1ac273153c94661961ab1e8e458b9c345baf2e8f2182732e455b082b1`.
- Sentiment archive pinned to `whit3rabbit/fear-greed-data` commit `2e6bcba4cb7f7fd7d57c1f47738c68c1b80b67f2`.
- Dataset through 2026-12-11; latest value 24.4571 on 2026-12-11 was available for the 2026-12-14 session. Exact prior-session coverage in the CNN overlap was 99.9322%; the assist was disabled rather than using stale data on unmatched sessions.
- Pre-2021 archive values are third-party historical data; they were not used by the sentiment assist.
- Preliminary adjusted-open/adjusted-close screening engine, not the explicit-cashflow audit engine. Absolute performance figures are not a replacement for the established client-ready benchmarks.

## Reproducibility

- Script: `research/cnn_fear_greed_extreme_fear_entry_assist_screen.py`
- Workflow: `.github/workflows/cnn-fear-greed-extreme-fear-entry-assist-screen.yml`
- Successful run: `49563222280`
- Workflow URL: https://github.com/kschuyler64-web/sp500-data/actions/runs/49563222280
- Artifact ID: `16893051390`
- Artifact SHA-256 digest: `1618104a8779141d2009d276693cb5b5215bc3dacecf977c3edcea999b73a164`
- Code commit: `d61b535426b337a81687876c7b7408d2c55c424d`
