# True S&P 500 New-High/New-Low Breadth — Preliminary Validation and Signal Screen
**Date:** 2026-12-15  
**Status:** Diagnostic only; no Candidate A/B rule change

## 1. Method correction and successful execution

The original builder used each ticker's preceding 251 available rows. That did not prove the rows were the preceding 251 actual SPY trading sessions. A ticker with missing bars could therefore use a stale, longer calendar lookback.

The builder was corrected to:
- Create a canonical SPY trading-session ordinal.
- Calculate the prior 251 sessions with a numeric RANGE window ending at the prior session.
- Require 251 valid high and low observations; missing constituent bars are not forward-filled.
- Report current missing member bars separately from incomplete 251-session histories.
- Preserve strict new-high/new-low thresholds, source-selection convention, split treatment, and membership intervals.

The correction is in `research/true_new_high_low/build_true_new_high_low_breadth_v1.py`, merged in commit `f8a37e4a0024c34893fd568ed6e9fcba0324237f`.

## 2. Input snapshot and reproducibility

The original Dec 12 workflow stopped at its checksum gate because the upstream GitHub `data` release assets had changed. The Dec 12 expected prices hash `6500676c1304b9989343e5c15dd49a0425e78fe33b99ffd05638b4e27b439ce5` no longer matched the downloaded asset.

Do not relabel the replacement asset as Dec 12. A successful separate workflow used the Dec 15 snapshot:
- prices.parquet: `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`
- membership_intervals.parquet: `bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa`
- recycled_tickers.csv: `58cf35bc54c5c7d93c5ea60039965bc4293cf8fdfb29bedef0b8aac369c16375`

The Dec 15 artifact was produced by successful GitHub Actions run `49570920962`, artifact `16896071905`, SHA-256 `5791828ae8d2e67e9c8765bcf4eb8264dfc8442b5edd4b4b3743fc9bec5a176b`. It contains baseline and BHF-corrected breadth CSVs, manifests, source-selection reports, and membership correction files.

## 3. Coverage and current reading

The corrected series contains 8,041 dates from 1995-01-03 through 2026-12-14. Applying both the 95% price-coverage and 95% complete-lookback eligibility gates leaves 3,312 dates, beginning 2011-10-11. The stricter exact-session requirement materially reduces the earlier usable sample; do not use this series to claim a 2007 start.

On 2026-12-14:
- Active members: 503
- Priced members: 502
- Complete 251-session histories: 499
- Price coverage: 99.80%
- Eligible coverage: 99.20%
- New 52-week highs: 2
- New 52-week lows: 15
- Net new highs: -13

## 4. Membership correction sensitivity

The separate BHF correction uses S&P DJI's March 26, 2019 announcement to include BHF in the April 2 composition and remove it from the April 3 snapshot. The paired run used identical prices and recycled-ticker inputs. The breadth outputs differed on April 2, 2019 only. Active members changed 505 to 506; eligible members 498 to 499; percent new highs 8.8353% to 8.8176%; percent new lows 0.6024% to 0.6012%. This is a small one-day effect, not a material change to the broad series.

## 5. Preliminary chronological signal screen

For an initial screen, the corrected breadth series was joined to the archived SPY Yahoo adjusted-close file available through 2026-12-03. The source-selection report for the Dec 15 breadth run identifies Yahoo as the dominant SPY source, so the vendor matches; however, this SPY file is not the exact Dec 15 release snapshot. Treat the results below as exploratory, not final matched-snapshot validation.

Common sample after both breadth coverage gates and full forward outcome windows:
- 2,686 observations, 2016-01-04 to 2026-09-09.
- Training: 2016-01-04 to 2021-12-31, 1,511 observations.
- Chronological holdout: 2022-01-03 to 2026-09-09, 1,175 observations.
- Holdout event rates: 18.55% for a future 20-session drawdown of at least 5%; 20.60% for a future 60-session drawdown of at least 8%.

A simple SPY price baseline used 20-session momentum, 20-session realized volatility, distance from the 252-session high, and distance from the 50-session SMA. Adding breadth did not improve the holdout results:

| Holdout outcome | Model | Brier | AUC |
|---|---|---:|---:|
| Next 20 sessions: drawdown >=5% | SPY price baseline | 0.1539 | 0.642 |
| Same | Price + percent new lows | 0.1665 | 0.334 |
| Same | Price + percent new highs and lows | 0.1642 | 0.422 |
| Next 60 sessions: drawdown >=8% | SPY price baseline | 0.1716 | 0.598 |
| Same | Price + percent new lows | 0.1764 | 0.538 |
| Same | Price + percent new highs and lows | 0.1759 | 0.556 |

The 60-session price baseline itself did not beat a constant-rate forecast on Brier score (0.1716 versus 0.1713). A binary high-new-low divergence flag (new lows above the training 90th percentile while SPY remained above its 50-day SMA) improved 60-session Brier only slightly (0.1716 to 0.1704), while AUC did not improve; 20-session Brier worsened. This is not enough to justify an overlay.

There is a conditional warning worth preserving for later research: within the 2022+ holdout, days above the 50-day SMA with new lows at or above the training 90th percentile (3.006% of eligible constituents) had a 27.6% 60-session >=8% drawdown rate versus 17.3% for all above-50-day-SMA days. But this was only 76 observations, and the signal generated many false positives. It is a hypothesis, not a reliable warning rule.

## 6. Recovery timing screen

A deliberately simple washout/recovery diagnostic used the same training 90th-percentile new-low threshold and then required the five-session average of net new-high breadth to turn positive and improve from its prior five-session average. In the 2022+ holdout it found 12 washout episodes; the recovery condition appeared within 20 valid sessions in all 12, after an average 6.75 sessions.

Average next-20-session SPY return was 5.17% from the washout date versus 3.34% from the later breadth-recovery date. Average next-60-session return was 10.04% versus 7.50%. The later confirmation therefore surrendered meaningful early participation and did not reduce the subsequent minimum drawdown. This is too small and exploratory to support a re-entry rule.

## 7. Disposition and next step

- Do not add true new highs/lows, net new highs, or the divergence flag to Candidate A or B.
- Do not use this series as a standalone exit or re-entry trigger.
- Preserve the data and results as a completed diagnostic elimination, not as a failed project.
- Before any portfolio overlay test, export SPY prices from the exact same Dec 15 Parquet snapshot and rerun the chronological screen. The dedicated workflow now pins the Dec 15 hashes and exports a matched SPY close/adjusted-close series; that matched export has not yet been confirmed by a successful run.
- If the matched-snapshot result remains weak, move to a more independent leading-information screen (credit spreads, forward earnings revisions, and options/volatility term structure) rather than tuning new-high/new-low thresholds.

Candidates A and B remain frozen. No portfolio simulation or allocation change was made from this diagnostic.
