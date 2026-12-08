# CNN Extreme Greed 10% BIL Overlay — Four Candidates, 2011 Forward

**Run date:** 2026-12-08  
**Status:** CALCULATED exploratory historical extension; no candidate rules changed  
**Test period:** 2011-01-03 through 2026-12-03  
**Valuation sessions:** 4,004 XNYS sessions (4,003 daily return observations)  
**Initial capital:** $100,000 per candidate  
**Trading cost:** 5 basis points per traded side

## Executive result

The historical extension did not support adopting the CNN overlay. Across all four candidates, the overlay reduced ending wealth by 3.16%–3.43%, lowered CAGR by 0.226–0.247 percentage points, and did not improve maximum drawdown. Volatility declined modestly, but Sharpe also declined slightly for all four candidates.

The result is consistent with the earlier February 2021-forward diagnostic: this overlay, in the tested form, has not demonstrated a meaningful improvement in portfolio outcomes.

## Historical Fear & Greed dataset selected

The selected source is the combined file:

https://raw.githubusercontent.com/whit3rabbit/fear-greed-data/main/fear-greed.csv

Coverage begins **2011-01-03**, the earliest daily historical series located in this research. The frozen pre-2021 archive contains **2,514 observations** through 2021-01-29. The source repository documents:
- 2011-01-03 through 2021-01-29: frozen historical archive derived from the HackingtheMarkets and OpenStockAlert datasets.
- 2021-02-01 onward: data refreshed from CNN's published endpoint.
- Pre-2021 archive values are integer scores; the direct CNN series contains its own decimal scores and labels.

Per the user's instruction, the older archive is used as supplied for this experiment. It is not represented as a direct CNN endpoint record for the pre-2021 period. The source series is aligned to XNYS sessions by carrying the latest published observation forward where a session has no new observation.

## Overlay implementation used

The existing archived four-candidate implementation was retained:
- CNN score **75 or higher**: after the signal day's close, move 10% of portfolio NAV to BIL at the next XNYS session open.
- CNN score **45 through 55 inclusive**: restore the BIL sleeve at the next XNYS session open.
- One sleeve only; no repeated trims while active; remain in BIL until the re-entry band is reached.
- The 10% sleeve is funded pro-rata across the candidate's contemporaneous target allocation, preserving the remaining 90% allocation mix.
- Candidate rules are unchanged. The overlay only controls the separate BIL sleeve.
- Signals are acted on at the next session open; 5 bps per traded side applies to all turnover.

**Important specification distinction:** The original user wording referred to reducing 10% of the “currently held leading position.” This run preserves the prior archived implementation, which removes 10% of total portfolio NAV pro-rata across all current holdings. It does not yet test a literal trim of 10% of one selected holding. That interpretation remains unresolved and should not be silently conflated with this result.

## Paired full-period results

| Candidate | Variant | Ending value | CAGR | Max drawdown | Volatility | Sharpe (rf=0) |
|---|---|---:|---:|---:|---:|---:|
| Leading Candidate A | Base | $586,742.30 | 11.7594% | -17.3093% | 11.8581% | 0.9990 |
| Leading Candidate A | CNN/BIL overlay | $568,172.34 | 11.5338% | -17.3093% | 11.6701% | 0.9959 |
| Challenger 1 — 100% QQQ | Base | $652,724.56 | 12.5103% | -19.0680% | 14.1993% | 0.9031 |
| Challenger 1 — 100% QQQ | CNN/BIL overlay | $630,312.63 | 12.2636% | -19.0680% | 13.9433% | 0.9013 |
| Challenger 2 — 50% QQQ / 50% SPY | Base | $622,758.03 | 12.1785% | -17.1934% | 12.7913% | 0.9645 |
| Challenger 2 — 50% QQQ / 50% SPY | CNN/BIL overlay | $602,071.48 | 11.9407% | -17.1934% | 12.5730% | 0.9621 |
| Challenger 3 — 25% QQQ / 75% SPY | Base | $605,431.97 | 11.9798% | -16.5447% | 12.2573% | 0.9865 |
| Challenger 3 — 25% QQQ / 75% SPY | CNN/BIL overlay | $585,761.66 | 11.7477% | -16.5447% | 12.0553% | 0.9838 |

### Incremental effect of the overlay

| Candidate | Ending wealth change | Relative change | CAGR change | Max DD change | Volatility change |
|---|---:|---:|---:|---:|---:|
| Leading Candidate A | -$18,569.96 | -3.16% | -0.226 pp | 0.000 pp | -0.188 pp |
| Challenger 1 | -$22,411.93 | -3.43% | -0.247 pp | 0.000 pp | -0.256 pp |
| Challenger 2 | -$20,686.55 | -3.32% | -0.238 pp | 0.000 pp | -0.218 pp |
| Challenger 3 | -$19,670.31 | -3.25% | -0.232 pp | 0.000 pp | -0.202 pp |

## Trigger activity

- **30** Extreme Greed exits and **30** Neutral re-entries per candidate.
- The 10% BIL sleeve was active for **876 return sessions**, or **21.88%** of the sample.
- Overlay activity increased one-way turnover by approximately 10.7–10.9 portfolio-weight units, depending on the candidate.

## Interpretation

1. The overlay did not reduce maximum drawdown for any candidate.
2. It reduced realized volatility by only about 0.19–0.26 percentage points.
3. Sharpe declined slightly for all four candidates.
4. The reduction in ending wealth was material relative to the modest volatility reduction.
5. There is no evidence here that the historical extension turns the overlay into a useful portfolio improvement.

**Decision:** Exclude the 10% pro-rata CNN/BIL overlay in this tested form. Do not optimize thresholds or add persistence rules on this same sample. All four underlying candidate definitions remain unchanged.

## Cross-check against the February 2021-forward base runs

The full-history run's rebased February 2021–December 2026 **base** ending values reproduce the prior four-candidate base results (to rounding / cents), confirming that the underlying candidate paths were preserved.

The recalculated 2021-forward overlay values differ from the earlier archived overlay report because this extended run uses a different, more complete BIL input path: Yahoo split-adjusted, dividend-excluded OHLC plus the reconciled SSGA distribution ledger. Do not compare the old and new overlay wealth figures as if their BIL inputs were identical.

## Data and accounting methodology

- Core ETF prices: canonical S&P 500 / ETF Parquet release; adjusted-open proxy remains `adjusted_open = raw_open * adjusted_close / raw_close`.
- BIL: Yahoo Finance daily OHLC downloaded with `auto_adjust=False`; Yahoo OHLC is split-adjusted and dividend-excluded.
- BIL distributions: user's reconciled SSGA ledger, including reverse-split conversion to Yahoo share basis and the documented 2022-03-01 override. Ex-date distributions are credited to prior-close BIL holders before the open.
- Core and BIL observations were checked against the independent XNYS calendar for the full test period; missing price observations are not forward-filled.
- CNN scores are aligned by using the latest available published score on each XNYS session.
- This remains a mixed-source exploratory proxy, not a fully reconciled all-assets explicit-cashflow engine.

## Input provenance and hashes

- Combined Fear & Greed CSV: `ec603e64311dfd57bfc1e9bbe52caa146cd61d7fdeadb59b37ecdf01c3d8e76e`
- Canonical prices Parquet: `2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`
- BIL Yahoo daily OHLC: `1f1103f8ee5ce913cc63ab502a72d434d033eb0c10787ce3983155ac28400746`
- Reconciled BIL distribution ledger: `a630442ac2452eed9a822298f4926b2487d89752714d8a77e7d353109c420d6a`

## Reproducibility

- User fork: https://github.com/kschuyler64-web/sp500-data
- Script: `research/cnn_extreme_greed_bil_overlay_four_candidates.py`
- Workflow: `.github/workflows/cnn-extreme-greed-bil-overlay.yml`
- Reconciled BIL ledger added: `data/research_inputs/BIL_distribution_ledger_reconciled_2007-2026.csv`
- Workflow run: `48123863215`
- Artifact ID: `16197021982`
- Artifact ZIP SHA-256: `c9014d0e7fdced41f824bb8d51c80791d39f8bb0a1c5bd3c11882339c4de6af3`
- Artifact expires: 2027-03-08
- Workflow commit: `43c81298edc2a64db58f9c1e66cd1e117ee2420a`
- Script calculation commit: `51e0f4c96701594812446c91ab7caa9c0cd5fba6`
- Follow-up metadata clarification commit: `a1aeb8978cae2a8b0f97447a05a82c0446a60393`
- Reconciled BIL ledger commit: `db3bad30a5e58cea868745ade096f1bd68f08da3`

The artifact contains the summary, paired comparison, daily equity/weights, event log, aligned CNN observations, methodology, input hashes, and output hashes.
