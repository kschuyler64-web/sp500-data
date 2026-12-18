# CFTC TFF S&P 500 Positioning Incremental Screen Results — 2026-12-17

## Decision

**NOT PROMOTED.** The four preregistered TFF positioning features did not improve the fixed SPY price-only warning model. The combined model deteriorated on both downside targets across the full holdout, and the deterioration was especially pronounced for the 60-session / 8% drawdown target. No portfolio test is warranted from this result. Leading Candidates A and B remain unchanged.

## Data retrieval and integrity

- Official source: CFTC public reporting dataset **TFF - Futures Only**, view gpe5-46if.
- Contract: **E-MINI S&P 500**, CFTC code 13874A.
- Retrieved 855 records, 855 unique report dates, 2010-07-27 through 2026-12-08.
- No duplicate dates, contract mismatches, missing required values, nonpositive open interest, or negative positions.
- Six intervals were 8 calendar days; none exceeded 14 days. These are retained and disclosed, not filled with synthetic weekly rows. The interval dates are 2012-12-31→2013-01-08, 2017-07-03→2017-07-11, 2018-12-31→2019-01-08, 2020-12-21→2020-12-29, 2023-07-03→2023-07-11, and 2025-11-10→2025-11-18.
- The CFTC's TFF backcast period before 2010-07-22 was excluded. The weekly sample excludes report dates on/after 2026-12-14 to avoid mixing in the new semiweekly regime.
- Raw JSON SHA-256: cc0ac39ecc9bdb05be85e557ece02e05b26c83f19a81a63e032eafcd9166c1bf.
- Normalized CSV SHA-256: 16e345c42c7dc74f33e9cf97bf04ba784ad7ab00e4674bb5604891e7005715a0.
- Validation workflow run: 50148082367; artifact 17160476882; ZIP SHA-256 5aa2e0a6bf1171efa9a19e70f4271da9f98eb8faf1dd96c5b3ec7db794f0b67a.

## Availability and features

For each report, availability was fixed at report date + 7 calendar days, then the next XNYS session on or after that date. This is a conservative proxy because a complete historical list of CFTC publication timestamps is not available. The first report date was 2010-07-27; its first modeled availability session was 2010-08-03.

Exactly four features were used:
1. Leveraged Money net position / total open interest.
2. Asset Manager net position / total open interest.
3. Four-report absolute change in Leveraged Money net / OI.
4. Four-report absolute change in Asset Manager net / OI.

Net position is long minus short. Between weekly releases, the daily panel carries forward only the latest report that had become available; no missing CFTC report rows were created or zero-filled. The maximum observed report age in the aligned daily panel was 14 calendar days.

## Matched test design

- SPY price input is the exact pinned panel from the prior audited downside-volume screen; CSV SHA-256 7d3e87cdf7b94478e58737252c63c81740bed7a8792df8cd5a1f4a174c0537f6.
- Fixed price features: 20-session momentum, 20-session annualized volatility, distance from 252-session high, and distance from 50-session average.
- Training: 2010-08-31 through 2018-09-28, 2,035 matched observations.
- Holdout: 2019-01-02 through 2026-09-18, 1,939 observations.
- The price-only comparator and price-plus-COT challenger use exactly the same training and holdout dates/rows.
- StandardScaler fit on training only; L2 logistic regression, C=1.0; fixed top-decile alert budget. No holdout tuning.
- Targets: next-20-session minimum adjusted close <= -5%; next-60-session minimum adjusted close <= -8%.
- This is a predictive screen, not a portfolio simulation.

## Full holdout results

| Target / model | Brier (lower better) | AUC (higher better) | Top-decile precision | Top-decile recall | Top-decile FPR |
|---|---:|---:|---:|---:|---:|
| 5% / price only | 0.1486 | 0.5309 | 26.29% | 16.89% | 8.74% |
| 5% / price + COT | 0.1578 | 0.5267 | 13.40% | 8.61% | 10.26% |
| 8% / price only | 0.1530 | 0.5500 | 22.68% | 13.06% | 9.36% |
| 8% / price + COT | 0.1853 | 0.4131 | 9.28% | 5.34% | 10.99% |

The 5% target's Brier score worsened by 0.0092 and AUC fell by 0.0042 after adding COT. Top-decile precision fell by 12.89 percentage points and recall by 8.28 points. The 8% target's Brier score worsened by 0.0323 and AUC fell by 0.1368; top-decile precision fell by 13.40 points and recall by 7.72 points. False-positive rates increased for both targets.

## Stability diagnostics

### 5% / 20-session target

| Sample | Model | N | Events | Brier | AUC |
|---|---|---:|---:|---:|---:|
| Month-end | Price only | 93 | 17 | 0.1785 | 0.4930 |
| Month-end | Price + COT | 93 | 17 | 0.1820 | 0.5101 |
| 2019-2022 | Price only | 1,008 | 203 | 0.1841 | 0.5343 |
| 2019-2022 | Price + COT | 1,008 | 203 | 0.1867 | 0.5283 |
| 2023+ | Price only | 931 | 99 | 0.1101 | 0.5154 |
| 2023+ | Price + COT | 931 | 99 | 0.1265 | 0.5658 |

### 8% / 60-session target

| Sample | Model | N | Events | Brier | AUC |
|---|---|---:|---:|---:|---:|
| Month-end | Price only | 93 | 17 | 0.1620 | 0.5464 |
| Month-end | Price + COT | 93 | 17 | 0.1905 | 0.4512 |
| 2019-2022 | Price only | 1,008 | 215 | 0.1900 | 0.4904 |
| 2019-2022 | Price + COT | 1,008 | 215 | 0.2022 | 0.3726 |
| 2023+ | Price only | 931 | 122 | 0.1129 | 0.6824 |
| 2023+ | Price + COT | 931 | 122 | 0.1670 | 0.5715 |

Month-end results are based on only 93 observations and 17 events per target; they do not overturn the full-holdout result. The combined model's Brier score is worse in every reported month-end and subperiod comparison. AUC improves marginally for the 5% event in 2023+, but Brier deteriorates; the 8% target's AUC declines in every diagnostic sample.

## Interpretation

The positioning variables may describe market structure, but this particular fixed representation of E-mini S&P 500 Leveraged Money and Asset Manager net positioning does not add usable warning information beyond the fixed SPY price features under this test. The challenger also becomes substantially overconfident in the upper predicted-risk tail. In the highest probability decile, the price-plus-COT model's mean predicted probability was 57.0% versus a 13.4% observed rate for the 5% event, and 58.3% versus a 9.3% observed rate for the 8% event. The price-only comparator was also imperfectly calibrated, but its highest-decile predicted/observed rates were 43.1%/26.3% and 26.9%/22.7%, respectively. The COT augmentation materially worsened this upper-tail overconfidence.

**Disposition: NOT PROMOTED / close this feature definition.** Do not optimize alternative lookbacks, thresholds, spreads, or categories against this holdout. Do not run a portfolio backtest. Keep Leading Candidate A and B frozen.

## Reproducibility

- Retrieval/validation script: research/cftc_tff_retrieve_validate.py.
- Incremental screen script: research/cftc_tff_incremental_screen.py.
- Retrieval workflow: .github/workflows/cftc-tff-retrieve-validate.yml.
- Screen workflow: .github/workflows/cftc-tff-incremental-screen.yml.
- Initial screen run: 50148508841; artifact 17161415832; ZIP SHA-256 f5d07a933e9dcaa79080a7caf4d17b65dc544152a58726c58a5c7eb8a10308b3.
- Final reproducibility run: 50148674114; artifact 17161150180; ZIP SHA-256 832e19686e9ebe29e972bca6ad3627ca53696399d941d09a19875a35f1b1dcb7. This run adds calibration-decile output and successfully re-runs retrieval, validation, source verification, and the complete model screen.

## Limitations

- CFTC does not maintain a complete historical archive of actual report publication timestamps. The fixed seven-calendar-day lag is intentionally conservative but remains a proxy.
- TFF categories are classifications based on trader business purpose, not a perfect measure of each trader's intent.
- The weekly-to-semiweekly reporting change requires a separate future live-data handling rule; it was excluded from this weekly historical screen.
- Daily observations and forward labels overlap, so adjacent observations are not statistically independent.
- A predictive warning screen cannot establish that a signal improves portfolio CAGR, drawdown, or risk-adjusted returns. No capital-allocation conclusion is drawn.


## Independent source re-audit — 2026-12-18

After the screen had completed, I ran a separate retrieval against the same official Socrata filtered view to independently confirm the selected contract and required position fields. It returned the same 855 report dates, 2010-07-27 through 2026-12-08, with the same six 8-calendar-day intervals and no duplicate report dates, null required positions, nonpositive open interest, contract mismatches, or negative long/short counts.

- Independent audit run: 50317691461.
- Artifact: 17235971045; ZIP SHA-256 17a03b1a5eede7897ac5a4c018100e41b34dc99919410a565e741e42adcea82b.
- Independent raw JSON SHA-256: 2ed028b6d6fb6c069a361dffd890258e01cb4111f75762c5fba3037d2325a6ec.
- Independent raw CSV SHA-256: 000fc8201144e0d6a431aa4f11d08b652fbe8370715bddc3d1b3bfe3afc6e74c.
- Independent audited CSV SHA-256: 921b13ad026780013eb4f4a97467f269e6db076caa8bd4bb6c88bf058865cfaf.
- The independent audit is a corroboration only; the original normalized CSV hash 16e345c42c7dc74f33e9cf97bf04ba784ad7ab00e4674bb5604891e7005715a0 remains the exact input to the already completed model screen. No model was rerun and no results changed.
