# Next Incremental Research Priority — CNN Extreme-Fear Early-Entry Assist on Settled A/B

**Date:** 2026-12-29  
**Status:** PRIORITY FOR RE-TEST AFTER DATA PIPELINE RESTORATION; not adopted.  
**Controlling models:** Settled Candidate A and Settled Candidate B only.

## Why this is the next candidate to revisit

The 2026-12-15 preliminary CNN Extreme-Fear Entry Assist screen is a more directly relevant return-enhancement hypothesis than the NFCI exit overlay. It targets the existing early-entry mechanism's confirmation delay rather than adding a broad defensive exit that can remain latched through a recovery.

The tested preliminary rule was:
- Keep the mandatory 4% SPY rebound from the running low.
- Keep the existing 1% buffered reversal, exact saved-allocation restoration, and fresh-lower-close rearm.
- Normally require the existing 20-session realized-volatility decline confirmation.
- If that volatility gate is false, permit the same early-entry sleeve only when the prior XNYS session's CNN Fear & Greed score is <=25 (Extreme Fear).
- No entry without the 4% rebound; no sentiment exit authority; no change to monthly allocation rules.
- CNN-era data only from 2021-02-01; exact prior-session observations required; 5 bps per traded side.

## Preliminary evidence — not transferable as settled-candidate performance

The earlier matched adjusted-open/adjusted-close proxy screen reported:

| Model | Control ending value | Fear-assist ending value | Change | CAGR change | Max DD change |
|---|---:|---:|---:|---:|---:|
| Earlier A version | $672,619 | $695,325 | +3.38% | +0.235 pp | unchanged |
| Earlier B version | $745,141 | $770,293 | +3.38% | +0.236 pp | worsened ~0.067 pp |

The CNN-era overlap also showed higher CAGR and Sharpe for both. However, the assist increased early-entry exposure, and the 2022 bear-market peak-to-trough loss worsened materially:
- Earlier A: -12.37% to -14.26%.
- Earlier B: -15.81% to -17.63%.

This is a promising return-participation hypothesis, not a demonstrated improvement to the current settled candidates. Those prior values came from a preliminary adjusted-open/adjusted-close proxy, a different tested period, and earlier baseline implementation/reporting. They must not be combined with or substituted for the settled A/B explicit-cashflow benchmarks.

## Required retest — exact settled candidates

Once the synchronized data pipeline is restored:

1. Reconstruct Settled Candidate A and B exactly, with their current 2007–latest daily target weights and explicit cashflow accounting.
2. Use the current settled baselines as paired controls; first reproduce the known baseline ending NAVs to within the established tolerance.
3. Add only the frozen Extreme-Fear assist rule above. Do not test new thresholds or lookbacks.
4. Use the official CNN graphdata endpoint where available, archive the raw payload and hash, and apply the prior-XNYS-session availability rule. Preserve the known archive/API mismatch (2026-12-11 third-party archive 24.457 versus official API 27.8); do not silently substitute one source for another.
5. Keep Candidate A's and B's base monthly rules and the existing early-entry state machine unchanged. Candidate B's early-entry sleeve remains SPY.
6. Use official issuer distribution ledgers and raw split-adjusted, dividend-excluded OHLC; prior-close holders receive ex-date receivables, payable-date cash is reinvested at close into then-current targets, and 5 bps per traded side applies.
7. Compare paired ending NAV, CAGR, max drawdown, annualized volatility, Sharpe (rf=0), fees, turnover, early-entry counts, reversal counts, and event-level performance in 2020, 2022, and subsequent corrections/recoveries.
8. Explicitly report whether the assist improves recovery participation at the cost of greater exposure during prolonged declines. A/B results must be judged separately.

## Data readiness blocker discovered 2026-12-29

The repository's 2026-12-28 nightly market-data update failed in `build_universe.py` because the upstream `fja05680/sp500` maintainer renamed and moved both historical and current membership CSV files in a December 2026 repository reorganization. The failure occurred before price retrieval, so the published data was not refreshed.

A draft repair PR is open:
https://github.com/kschuyler64-web/sp500-data/pull/6

The repair branch updates only the two source URLs and adds a membership-source smoke-test workflow. The replacement upstream files were retrieved and their CSV headers verified, but the full workflow has not yet completed successfully. Do not declare the prospective NFCI shadow period or the CNN assist retest started until a fresh price snapshot and matching issuer distribution ledger are archived and verified.

## Disposition

- Candidate A and Candidate B remain unchanged.
- CNN Extreme-Fear early-entry assist: priority exploratory challenger for exact settled-model retest after data refresh.
- NFCI bidirectional overlay: remains separate exploratory shadow challenger under its frozen protocol.
- NFCI exit-only: rejected.
- No BIL allocation or BIL substitution is included in this research priority.
- No rule, parameter, or live allocation is changed by this note.
