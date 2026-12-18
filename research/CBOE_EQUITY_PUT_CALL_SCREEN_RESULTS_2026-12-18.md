# CBOE Equity Put/Call Ratio Exploratory Screen Results — 2026-12-18

## Decision

**NOT PROMOTED.** The exploratory CBOE Equity put/call test showed a small improvement for the 5% / 20-session target but no robust gain: AUC remained near random, month-end diagnostics worsened, and 2023+ diagnostics deteriorated. The 8% / 60-session target worsened materially, including a sharp collapse in AUC and top-decile precision/recall. Do not adopt this feature or run a portfolio test.

This was an **exploratory pilot, not preregistered before the initial calculation**. The results are recorded transparently as exploratory, not confirmatory. Leading Candidates A and B remain unchanged.

## Data

- CBOE legacy Equity Volume and Put/Call Ratio CSV plus daily options JSON archive.
- Combined 5,061 XNYS sessions, 2006-11-01 through 2026-12-15; no missing/extra XNYS dates or duplicate observations.
- Combined CSV SHA-256: 95dd869cf3fcddcecc3746a35cf63d5f298a5ac82a84e719d8b37c051ace3b70.
- Model starts 2012-06-11 because CBOE's legacy source documents an equity-volume definition change on that date. Daily ratio is available at the next XNYS session open.
- Training: 2012-06-19 through 2018-09-28, 1,581 matched observations.
- Holdout: 2019-01-02 through 2026-09-18, 1,939 observations.

## Fixed features and design

- Five-session trailing mean of CBOE Equity put/call ratio.
- Five-session absolute change in the ratio.
- Same four price features used in the comparable CBOE index-ratio screen: 20-session momentum, 20-session annualized volatility, distance from 252-session high, and distance from 50-session average.
- Price-only and price-plus-equity-ratio models use identical dates/rows.
- StandardScaler fit on training only; L2 logistic regression C=1.0; fixed top-decile alert budget; no holdout tuning.
- Targets: next-20-session minimum SPY adjusted close <= -5%; next-60-session minimum <= -8%.

## Full holdout results

| Target / model | Brier | AUC | Top-decile precision | Recall | FPR |
|---|---:|---:|---:|---:|---:|
| 5% / price only | 0.13949 | 0.49893 | 16.49% | 10.60% | 9.90% |
| 5% / price + equity PCR | 0.13884 | 0.50329 | 21.13% | 13.58% | 9.35% |
| 8% / price only | 0.15453 | 0.50184 | 22.68% | 13.06% | 9.36% |
| 8% / price + equity PCR | 0.16392 | 0.40943 | 6.19% | 3.56% | 11.36% |

The 5% target has modest full-holdout gains in Brier, AUC and top-decile statistics, but the absolute AUC is only 0.503. The month-end result worsens (Brier 0.16536 to 0.16789; AUC 0.52090 to 0.47910), and 2023+ AUC falls from 0.62607 to 0.59750. The small full-holdout improvement is not stable.

The 8% target deteriorates: Brier rises by 0.00938, AUC falls by 0.09241, top-decile precision falls by 16.49 percentage points, recall falls by 9.50 points, and FPR rises by 1.997 points.

## Stability diagnostics

| Target | Sample | Price-only Brier / AUC | Price + equity PCR Brier / AUC |
|---|---|---:|---:|
| 5% / 20d | Month-end | 0.16536 / 0.52090 | 0.16789 / 0.47910 |
| 5% / 20d | 2019–2022 | 0.18008 / 0.46017 | 0.17851 / 0.45675 |
| 5% / 20d | 2023+ | 0.09554 / 0.62607 | 0.09588 / 0.59750 |
| 8% / 60d | Month-end | 0.16438 / 0.44892 | 0.17081 / 0.39087 |
| 8% / 60d | 2019–2022 | 0.19262 / 0.43990 | 0.20284 / 0.44469 |
| 8% / 60d | 2023+ | 0.11330 / 0.67135 | 0.12177 / 0.42463 |

## Interpretation

The equity-options ratio may reflect a different participant mix from the index-options ratio, but this fixed five-session level/change representation does not produce a reliable improvement in the longer-horizon downside target. The short-horizon improvement is too small and unstable to justify promotion, particularly given the exploratory nature of the test and the very weak absolute AUC.

**Disposition: NOT PROMOTED / close this feature definition.** No thresholds, lookbacks, subseries or transformations should be tuned against this holdout. No portfolio test. Leading Candidates A and B remain frozen.

## Reproducibility

- Exploratory specification: research/CBOE_EQUITY_PUT_CALL_EXPLORATORY_SPEC_2026-12-18.md.
- Data readiness: research/CBOE_EQUITY_PUT_CALL_DATA_READINESS_2026-12-18.md.
- Retrieval/audit script and workflow: research/cboe_equity_put_call_retrieve_audit.py; .github/workflows/cboe-equity-put-call-audit.yml.
- Screen script and workflow: research/cboe_equity_put_call_incremental_screen.py; .github/workflows/cboe-equity-put-call-incremental-screen.yml.
- Audit run 50318501328; artifact 17234334805; ZIP SHA-256 bb232c391e6d4b0b3083280697622ca52b761242460c07afd1784eabdc6af5eb.
- Screen run 50318569586; artifact 17235866927; ZIP SHA-256 4c673fb6d272d4df1eb8a46de1835bf417d6b1009a05f6a5f63661e4b4cd0b4a.
- Output file hashes are in artifact run_manifest.json.

## Limitations

Exploratory, not preregistered. The legacy/current API source transition has no overlap date. CBOE disclaims guaranteed accuracy. The screen is predictive, not a portfolio backtest. Daily observations and forward labels overlap, so adjacent observations are dependent.
