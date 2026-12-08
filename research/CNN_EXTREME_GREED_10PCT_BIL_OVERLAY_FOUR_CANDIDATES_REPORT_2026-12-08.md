# CNN Extreme Greed 10% BIL Overlay — Four Candidate Test
**Date:** 2026-12-08  
**Status:** Completed exploratory overlay; no candidate rules changed  
**Sample:** 2021-02-01 through 2026-12-03; 1,468 XNYS valuation sessions (1,467 daily return observations)  
**Initial capital:** $100,000 per candidate, reset at the close of 2021-02-01  
**Transaction costs:** 5 bps per traded side

## Executive result

The CNN overlay did **not** materially improve any of the four candidates. Maximum drawdown was unchanged for every candidate. Volatility fell modestly and Sharpe improved slightly, but ending wealth fell for Candidate A, Challenger 2, and Challenger 3. Challenger 1 gained only $128 on a $100,000 starting portfolio over nearly six years, an economically negligible difference.

The result does not support adopting this overlay in its tested form.

## Frozen candidate definitions preserved

1. **Leading Candidate A:** monthly SPY adjusted-close / XLU adjusted-close ratio; 100% SPY when the ratio is above its level 10 completed months earlier; otherwise 75% IEF / 25% XLP.
2. **Challenger 1:** Candidate A regime gate; when risk-on, 100% QQQ if QQQ 14-month monthly Wilder RSI is strictly above SPY's, otherwise 100% SPY.
3. **Challenger 2:** same gate and RSI comparison; when QQQ leads, 50% QQQ / 50% SPY, otherwise 100% SPY.
4. **Challenger 3:** same gate and RSI comparison; when QQQ leads, 25% QQQ / 75% SPY, otherwise 100% SPY.

All base rules, month-end signals, next-common-XNYS-open executions, and defensive allocations were preserved. No candidate was modified.

## Overlay specification tested

- CNN Fear & Greed score **75 or higher** (Extreme Greed): after that day's close, move 10% of portfolio NAV to BIL at the next XNYS session open.
- The 10% BIL sleeve is funded pro-rata from the candidate's contemporaneous target allocation, leaving 90% invested in the same model allocation and preserving its internal proportions.
- Once in BIL, the sleeve stays there through greed, fear, and extreme fear. No repeated trims occur while the sleeve is already in BIL.
- CNN score **45 through 55 inclusive** (Neutral): if the sleeve is in BIL, restore it pro-rata to the candidate's then-current base-model allocation at the next XNYS session open.
- The overlay has no authority to change the underlying candidate's signals or allocation. It only controls the separate 10% sleeve.
- CNN observations are used only after their published date closes; execution is next session open. The latest available published CNN observation is carried forward to the next XNYS session when needed.
- 5 bps per traded side applies to all portfolio turnover, including overlay entry and re-entry.

## Paired results

All values below start at $100,000 at the 2021-02-01 close and end 2026-12-03. The first return observation is 2021-02-02.

| Candidate | Variant | Ending value | CAGR | Max drawdown | Volatility | Sharpe rf=0 |
|---|---|---:|---:|---:|---:|---:|
| Leading Candidate A | Base | $187,894.42 | 11.4162% | -15.3812% | 12.2580% | 0.9453 |
| Leading Candidate A | CNN/BIL overlay | $187,014.45 | 11.3266% | -15.3812% | 12.1170% | 0.9482 |
| Challenger 1 — 100% QQQ | Base | $171,996.10 | 9.7406% | -19.0680% | 15.2167% | 0.6884 |
| Challenger 1 — 100% QQQ | CNN/BIL overlay | $172,124.44 | 9.7547% | -19.0680% | 14.9969% | 0.6972 |
| Challenger 2 — 50% QQQ | Base | $180,222.76 | 10.6230% | -17.1934% | 13.4957% | 0.8174 |
| Challenger 2 — 50% QQQ | CNN/BIL overlay | $179,849.35 | 10.5837% | -17.1934% | 13.3209% | 0.8237 |
| Challenger 3 — 25% QQQ | Base | $184,134.36 | 11.0309% | -16.2496% | 12.8064% | 0.8831 |
| Challenger 3 — 25% QQQ | CNN/BIL overlay | $183,507.69 | 10.9660% | -16.2496% | 12.6503% | 0.8878 |

### Incremental overlay effect

| Candidate | Ending value change | CAGR change | Max DD change | Volatility change | Sharpe change |
|---|---:|---:|---:|---:|---:|
| Leading Candidate A | -$879.97 | -0.0896 pp | 0.00 pp | -0.1410 pp | +0.0029 |
| Challenger 1 — 100% QQQ | +$128.34 | +0.0140 pp | 0.00 pp | -0.2198 pp | +0.0087 |
| Challenger 2 — 50% QQQ | -$373.41 | -0.0393 pp | 0.00 pp | -0.1748 pp | +0.0063 |
| Challenger 3 — 25% QQQ | -$626.67 | -0.0649 pp | 0.00 pp | -0.1561 pp | +0.0047 |

The overlay triggered seven exits and seven re-entries, identical across the four candidates. The 10% sleeve spent 207 return sessions (14.11% of the 1,467 return observations) in BIL. Overlay turnover increased by 2.7 portfolio-weight turnover units in every candidate.

## Trigger and re-entry log

| CNN signal date | Score | Action at next XNYS open |
|---|---:|---|
| 2021-02-09 | 75.40 | Exit 10% to BIL — 2021-02-10 |
| 2021-02-22 | 52.48 | Neutral re-entry — 2021-02-23 |
| 2021-11-09 | 77.17 | Exit 10% to BIL — 2021-11-10 |
| 2021-12-23 | 50.49 | Neutral re-entry — 2021-12-27 |
| 2022-12-01 | 75.60 | Exit 10% to BIL — 2022-12-02 |
| 2022-12-09 | 52.09 | Neutral re-entry — 2022-12-12 |
| 2023-02-01 | 82.17 | Exit 10% to BIL — 2023-02-02 |
| 2023-03-02 | 52.46 | Neutral re-entry — 2023-03-03 |
| 2023-06-02 | 75.43 | Exit 10% to BIL — 2023-06-05 |
| 2023-08-15 | 54.50 | Neutral re-entry — 2023-08-16 |
| 2023-12-19 | 82.97 | Exit 10% to BIL — 2023-12-20 |
| 2024-04-04 | 53.80 | Neutral re-entry — 2024-04-05 |
| 2025-07-03 | 77.63 | Exit 10% to BIL — 2025-07-07 |
| 2025-08-01 | 49.80 | Neutral re-entry — 2025-08-04 |

## Validation and reproducibility

- The CNN series used in this experiment starts 2021-02-01 and runs through 2026-12-03 for the test window. Therefore this is an overlap-period comparison, not a full 2007–2026 test.
- 1,468 XNYS valuation sessions were used, with 1,467 daily return observations.
- All five core ETFs were checked against the independent XNYS calendar; BIL daily observations were also checked for every session in the overlap.
- Crucially, each of the four new matched base simulations reproduces the corresponding archived QQQ sizing diagnostic's rebased 2021-02-01–2026-12-03 ending value to within approximately one cent. This confirms that the overlay comparison did not alter the underlying candidate returns.
- No missing price data were forward-filled.
- BIL return calculation used the user's preserved daily BIL OHLC file plus official SSGA distribution records, crediting distributions to prior-close BIL holders on ex-date before the open. This is a useful exploratory proxy, not a fully reconciled four-asset explicit-cashflow engine.
- Core ETF returns used the canonical Parquet adjusted-open proxy: adjusted_open = raw_open × adjusted_close / raw_close.
- The user authorized ignoring minor data inconsistencies for this exploratory test. The accounting limitations remain disclosed rather than silently treated as exact.

## Input provenance

- Canonical price Parquet SHA-256: `2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`
- CNN Fear & Greed CSV SHA-256: `6a62024e6d3b699ad8caf3934794d3fb8a234dd711b01ff83e5f80a51b3bc937`
- BIL daily OHLC slice SHA-256: `94950d1016b8d74ba1de2445ee95077825930539d36945fa17442b5bf6646663`
- BIL official distribution slice SHA-256: `b98446de5d10b97a2f819953e3f1d10d77c9d97d6a3e84fd977aa071a22022ab`
- CNN source: https://raw.githubusercontent.com/whit3rabbit/fear-greed-data/main/datasets/cnn_fear_greed.csv
- Canonical price source: https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet
- BIL price source: user Library file `/BIL_day_adj_2007-05-30_2026-12-04.csv`
- BIL distribution source: user Library file `/Research_Artifacts_2026-12-07/BIL_official_SSGA_distribution_ledger_2007-2026.csv`

## GitHub Actions and artifact

- User fork: https://github.com/kschuyler64-web/sp500-data
- Script: `research/cnn_extreme_greed_bil_overlay_four_candidates.py`
- Workflow: `.github/workflows/cnn-extreme-greed-bil-overlay.yml`
- Script commit: `d2fba8b690f64255c3133cbaeaaaa6479514597e`
- Workflow commit: `803046b8380923b447ee0d2f1960d3258f118162`
- BIL daily source commit: `67e0798956f8559271edba27e54709f58e1ddbd0`
- BIL distribution source/header commit: `cde57ea6fd4795f5697a49603da6aeef1ae90603`
- Successful run: `48116845176`
- Artifact ID: `16193343180`
- Artifact ZIP SHA-256: `5f946977f841e4f10d0dccb7280fb6ca49b9588a0f56090f934a072fbc83f3fa`
- Artifact size: 344,129 bytes; GitHub expiration 2027-03-08.
- Output hashes are preserved in `output_hashes.json` within the artifact.

## Decision

**Exclude the CNN Extreme Greed 10% BIL overlay in the tested form.** It did not improve maximum drawdown for any candidate, did not materially improve risk-adjusted performance, and reduced ending wealth for three of the four candidates. Challenger 1's $128 increase is too small to treat as a meaningful improvement. The four base candidates remain unchanged; Challenger 1 remains the user's preferred higher-growth challenger from the earlier QQQ sizing diagnostic, but this CNN overlay does not strengthen its case.

Do not optimize the CNN thresholds or add persistence rules based on this same sample. Preserve this as a completed, rejected overlay experiment.
