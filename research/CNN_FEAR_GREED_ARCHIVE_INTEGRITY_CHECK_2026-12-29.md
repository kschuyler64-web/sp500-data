# CNN Fear & Greed Archive Integrity Check — 2026-12-29

## Purpose and scope

This is a source-readiness check for the proposed CNN Extreme-Fear early-entry assist against the two controlling settled strategies, Candidate A and Candidate B. It is not a backtest, not a model change, and not authorization to alter either candidate.

## Source inspected

Third-party archive CSV:

`https://raw.githubusercontent.com/whit3rabbit/fear-greed-data/main/datasets/cnn_fear_greed.csv`

The archive has columns `Date`, `Fear Greed`, and `Rating`. It begins on 2021-02-01 and, at inspection on 2026-12-29, its last dated observation was 2026-12-28.

CNN's page uses the JSON graph-data endpoint:

`https://production.dataviz.cnn.io/index/fearandgreed/graphdata/2021-02-01`

This endpoint is not a documented public API. Public implementations report that browser-like request headers are needed and that the payload contains `fear_and_greed_historical.data` with millisecond timestamps and numeric scores. See:
- https://github.com/wildsurfer/cnn-fear-and-greed-parse
- https://github.com/whit3rabbit/fear-greed-data/blob/main/scripts/fetch_cnn.py

The official endpoint was not successfully fetched and reconciled during this integrity check. The archive is therefore a provisional research input, not an independently authenticated official extract. Preserve this distinction in every subsequent report.

## Structural findings

- Raw CSV rows: **1,485**
- Unique dates: **1,484**
- First date: **2021-02-01**
- Last date: **2026-12-28**
- Score range observed: **2.9 to 82.9714285714**
- Rows with score <= 25: **205**
- The final date, 2026-12-28, appears twice with exactly the same score (52.2857142857143) and rating (neutral).
- Dates are nondecreasing in the archive.
- The duplicate is an exact duplicate, not a conflicting same-date observation. Deduplicate identical rows for analytical joins, but retain the original raw response/file unchanged for provenance.

### Count of rows with score <= 25 by calendar year

| Year | Count |
|---|---:|
| 2021 | 30 |
| 2022 | 64 |
| 2023 | 10 |
| 2024 | 6 |
| 2025 | 58 |
| 2026 | 37 |
| **Total** | **205** |

These are daily observations, not independent fear episodes. They must not be interpreted as 205 separate market signals.

## Interpretation and controls

1. The archive is sufficiently current to prepare the CNN-era research sample through 2026-12-28, but the latest observation is not evidence of point-in-time availability by itself.
2. For every strategy decision, use only the CNN observation available from the **previous completed XNYS session**. Do not use same-day or future observations.
3. Before accepting the series for a performance test, retrieve and archive a raw official-endpoint payload with request timestamp, headers/endpoint provenance, and SHA-256. Compare overlapping dates against the archive and report all mismatches, especially the previously observed 2026-12-11 archive/API discrepancy. Never silently replace one source with the other.
4. De-duplicate exact duplicate dates only in the normalized analytical table. If same-date values conflict, stop and investigate; do not average or select one silently.
5. Join only to actual XNYS sessions and explicitly report missing sessions, duplicate sessions, stale observations, and non-trading-day records.
6. Preserve the proposed threshold as frozen at **score <= 25** for the first exact retest. Do not optimize thresholds, add lookbacks, or search nearby cutoffs before the prespecified test is complete.

## Candidate A/B retest remains unchanged

- Reconstruct settled Candidate A and Candidate B with the audited explicit cashflow engine first; each paired baseline must reproduce the settled reference NAV within the established tolerance.
- Keep the existing 4% rebound trigger, 1% buffered reversal, exact saved defensive allocation restoration, and fresh-lower-close rearm.
- The CNN observation can only waive the existing 20-session SPY realized-volatility decline gate when the prior XNYS session's score is <=25. It cannot initiate an entry without the mandatory 4% rebound and has no exit authority.
- Candidate B's early-entry sleeve remains SPY; its monthly risk-on selection remains unchanged.
- Use official issuer distribution ledgers, prior-close-share ex-date entitlement, payable-date reinvestment at close into current holdings, raw OHLC, and 5 bps per traded side.
- No BIL, no substitute assets, and no changes to either settled model.

## Current disposition

**Data status: provisional / structurally usable, not yet authenticated against the live CNN endpoint.**

**Research status: preparation only.** The exact settled Candidate A/B retest has not started because the synchronized ETF price and issuer-distribution refresh is still blocked behind the nightly data-pipeline repair. The membership-source smoke tests passed on the repair PR, but they do not validate price retrieval, distributions, or the full release.

**Strategy status: no change.** Candidate A and Candidate B remain the only controlling models. No allocation or rule has been changed.
