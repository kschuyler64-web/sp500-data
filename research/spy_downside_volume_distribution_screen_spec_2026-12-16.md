# SPY Downside-Volume Distribution-Day Incremental Screen

**Status:** Preregistered exploratory predictive screen. Candidates A and B remain frozen.

## Research question
Does a simple downside-volume distribution-day measure add warning information beyond the fixed SPY price-only baseline?

This tests the user's supplied hypothesis that market weakness accompanied by elevated volume can reveal deterioration. It is not a breadth measure and not a portfolio overlay.

## Frozen definition
A distribution day occurs when, at a completed SPY close:
- adjusted-close daily return is less than or equal to -0.20%; and
- raw SPY volume is greater than the prior XNYS session's volume.

Predeclared features:
1. Count of distribution days in the prior 20 sessions.
2. Count of distribution days in the prior 63 sessions.
3. Share of total SPY volume over the prior 20 sessions that occurred on distribution days.

No thresholds, windows, weights, or composite formula may be optimized after results.

## Fixed price comparator
- SPY 20-session momentum.
- SPY 20-session annualized realized volatility.
- Distance from trailing 252-session high.
- Gap versus 50-session simple moving average.

Compare PRICE_ONLY, VOLUME_ONLY, and PRICE_PLUS_VOLUME.

## Targets and sample
- At each completed SPY close, measure minimum adjusted close over the next 20 sessions (>=5% decline) and next 60 sessions (>=8% decline).
- Forward outcomes begin on the next session; same-close data is not treated as available before that close.
- Use pinned canonical Parquet snapshot, same SPY source for adjusted close and volume, no forward filling.
- Training begins 2007-01-01 and ends before 2018-10-01. The 60-session label horizon remains before the 2019 holdout.
- Holdout begins 2019-01-01; include only dates with complete forward labels, through 2026-09-18.
- StandardScaler fit on training only; L2 logistic regression C=1.0; fixed top-decile alert budget.
- Report AUC, Brier and Brier skill, top-decile event rate/recall, month-end-only diagnostic, and 2019–2022 / 2023–2026 subperiods.

## Decision discipline
The test is predictive only. A positive screen is not proof of an investable edge. Any potential candidate must be separately reviewed for chronological consistency and then tested in a paired portfolio simulation with exact frozen Candidate A/B state transitions, identical dates, explicit cashflows where applicable, and 5 bps per traded side. No threshold tuning on this holdout. No changes to Candidate A or B are authorized by this experiment.

## Limitations
- SPY volume is an ETF-level activity proxy, not full S&P 500 up/down volume breadth.
- Historical adjusted-close values may be revised; raw volume is taken from the pinned snapshot.
- Volume can be affected by ETF flows, hedging, and market microstructure, not only institutional distribution.
