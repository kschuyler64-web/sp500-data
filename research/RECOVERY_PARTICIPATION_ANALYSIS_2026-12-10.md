# Recovery Participation Analysis — 2026-12-10

## Status and scope
Descriptive follow-up to the December 10 robustness/concentration audit. No strategy rules, thresholds, execution conventions, or allocations were changed. This compares the existing 4% running-low / 1% buffered-reversal temporary early-entry overlay, unfiltered versus the existing 20-session realized-volatility gate, for frozen Candidate A and the separate QQQ100 challenger. Candidate A remains frozen.

## Fixed specifications
- Sample: 2007-01-03 through 2026-12-03; 5,012 common XNYS sessions.
- Market episode: a completed SPY adjusted-close peak-to-trough drawdown of at least 10%, followed by recovery to or above the preceding peak. Episodes are non-overlapping; a new episode begins only after the prior peak is recovered.
- Recovery return: trough close through first subsequent close at or above the preceding peak. SPY return uses adjusted close; portfolio return uses the existing independently reconstructed explicit-distribution daily NAV ledgers.
- Unfiltered temporary entry: 4% rebound from running low; temporary portfolio = 50% SPY plus 50% of exact saved pre-entry holdings.
- Gated entry: same rules, plus annualized 20-session SPY close-to-close realized volatility strictly below its value three completed sessions earlier.
- Failed-entry reversal: completed SPY close below 99% of actual entry-session raw SPY open; restore exact saved holdings at next eligible open; rearm only after a fresh lower close.
- Ordinary Candidate A month-end authority unchanged. QQQ leadership applies only after ordinary Candidate A risk-on; QQQ is not purchased in the temporary sleeve.
- Completed-close signals; next eligible XNYS open execution; 5 bps per traded side; $100,000 initial capital in source ledgers.

## Six major completed recoveries
Portfolio returns are trough-close to prior-peak-recovery-close. Exposure is SPY + QQQ weight (SPY alone for Candidate A). Exposure timing is counted in trading sessions from the trough date. A dash means the exposure threshold was not reached before the recovery endpoint.

| Episode | Peak → trough → recovery | Drawdown | SPY recovery return | A unfiltered | A gated | Gated minus unfiltered | Avg equity weight U/G | Sessions to 50% U/G | Sessions to 90% U/G |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GFC | 2007-10-09 → 2009-03-09 → 2012-08-16 | -55.20% | +124.17% | +81.16% | +57.07% | -24.08 pp | 77.1% / 65.4% | 3 / 7 | 38 / 38 |
| 2015–16 | 2015-07-20 → 2016-02-11 → 2016-04-18 | -13.01% | +15.01% | +5.01% | +5.71% | +0.70 pp | 46.4% / 45.6% | 6 / 5 | — / — |
| 2018 Q4 | 2018-09-20 → 2018-12-24 → 2019-04-12 | -19.34% | +24.36% | +13.10% | +12.78% | -0.32 pp | 50.8% / 48.7% | 2 / 5 | — / — |
| COVID | 2020-02-19 → 2020-03-23 → 2020-08-10 | -33.70% | +51.18% | +31.45% | +31.90% | +0.45 pp | 84.9% / 82.5% | 2 / 8 | 28 / 28 |
| 2022 | 2022-01-03 → 2022-10-12 → 2023-12-13 | -24.50% | +34.05% | +25.95% | +18.93% | -7.02 pp | 83.1% / 75.7% | 7 / 12 | 95 / 95 |
| 2025 | 2025-02-19 → 2025-04-08 → 2025-06-26 | -18.76% | +23.61% | +8.47% | +8.09% | -0.38 pp | 42.6% / 38.8% | 11 / 15 | — / — |

## QQQ100 challenger cross-check
| Episode | QQQ100 unfiltered | QQQ100 gated | Gated minus unfiltered |
|---|---:|---:|---:|
| GFC | +96.68% | +70.72% | -25.96 pp |
| 2015–16 | +5.01% | +5.71% | +0.70 pp |
| 2018 Q4 | +13.10% | +12.78% | -0.32 pp |
| COVID | +40.40% | +40.88% | +0.48 pp |
| 2022 | +28.24% | +21.10% | -7.14 pp |
| 2025 | +8.47% | +8.09% | -0.38 pp |

## Findings
1. Unfiltered early entry restored at least 50% equity exposure sooner in four of six recoveries. The gate was one session faster in 2015–16. The largest lag was six sessions in the COVID recovery; it lagged by five sessions in 2022 and four in 2025.
2. In the four episodes where either version reached at least 90% equity before the prior SPY peak was recovered, both versions reached that threshold on the same session. In the other two episodes, neither reached 90% before recovery. The gate therefore mainly affects the temporary sleeve's initial participation, not the later ordinary monthly regime transition.
3. The gate reduced average equity exposure during all six recoveries. It was costly in the GFC and 2022 recoveries, while results were close in 2018 Q4 and 2025 and marginally favored the gate in 2015–16 and COVID.
4. Largest recovery givebacks: GFC (-24.08 percentage points for A) and 2022 (-7.02 points). The full-sample gate advantage is not a broadly consistent recovery edge; it reflects protection in selected acute stress windows offset by lower participation in subsequent recoveries.
5. QQQ100 does not reverse the conclusion. It magnifies the GFC and 2022 recovery givebacks while retaining the same general pattern.

## Limitations
- These six episodes are descriptive historical events, not independent statistical observations or an out-of-sample validation set.
- The GFC recovery is unusually long: SPY total return did not regain its preceding peak until August 2012.
- The latest 2026 decline (peak 2026-10-06, trough 2026-11-20, about -11.46% as of available data) had not recovered by 2026-12-03. It is right-censored and excluded.
- Portfolio return is the actual explicit-distribution NAV change from trough through recovery. It is not pure attribution to the early-entry sleeve; ordinary monthly regime transitions, market returns, distributions and costs also contribute.
- Episode boundaries use SPY adjusted close; portfolio NAV uses independently reconciled issuer-distribution cashflow ledgers. Monthly Candidate A signal series remain on the archived adjusted-close lineage; signal-source robustness remains a separate validation issue.
- No parameters were retuned. No strategy rule was adopted or changed.

## Conclusion
The gate reduces temporary equity exposure during volatile early rebounds. It sometimes avoids damaging exposure, but also delays or reduces participation in sustained recoveries. The largest recovery costs occurred in the GFC and 2022. Retain the gate as a challenger only; these results do not establish it as a universal improvement over unfiltered early entry or frozen Candidate A.

## Reproducibility and provenance
Inputs: Library archive `INDEPENDENT_CASHFLOW_AUDIT_2026-12-09.zip` (daily NAV ledgers, raw OHLC/actions, event and reconciliation files) and `five_etf_daily_ohlc_actions_1995-01-01_2026-12-03.csv`. Calculation source and machine-readable outputs are stored alongside the dated Library report. SHA-256 of this report: `fb42a03e1bfa2e34a900795558aacf837213fe424455a40ada278840fa7158b0`.
