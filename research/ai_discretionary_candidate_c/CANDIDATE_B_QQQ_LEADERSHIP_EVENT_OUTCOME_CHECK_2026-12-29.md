# Candidate B QQQ Leadership Event Outcome Check — 2026-12-29

## Decision

The current QQQ leadership overlay has a directionally favorable but statistically inconclusive event-level outcome pattern. The available event count is too small and clustered to justify changing the rule, adding a stronger RSI threshold, or adding a confirmation filter. **No change to Settled Candidate B is proposed.**

This test addresses a narrow question: after a completed month-end signal selects QQQ rather than SPY during the monthly risk-on regime, does QQQ actually outperform SPY over subsequent holding periods?

## Data and method

- Source: canonical event ledger and daily adjusted-price panel from the retained event-centered A/B artifact, workflow run [52577815202](https://github.com/kschuyler64-web/sp500-data/actions/runs/52577815202), artifact ID `18169277808`.
- QQQ-selected sample: 10 `B_monthly_risk_on_QQQ` events, April 2009 through June 2025.
- SPY-selected comparison sample: 12 Candidate A `monthly_risk_on` events not selected as QQQ by Candidate B, January 2000 through April 2026.
- Entry price: adjusted open on the next eligible session after the signal date.
- Outcomes: QQQ and SPY adjusted-close total-return proxy from that execution open to the close after 21, 63, 126, or 252 subsequent sessions.
- Relative return is the simple difference between QQQ and SPY holding-period returns, not a compounded long-short return.
- Only events with a complete horizon are included. The 252-session comparison has 10 events in each group.
- Event windows may overlap and market episodes cluster. The small samples are not independent observations.

## Results

| Holding period | QQQ-selected n | QQQ-selected median QQQ minus SPY | QQQ-selected positive | SPY-selected n | SPY-selected median QQQ minus SPY | SPY-selected positive | Exact MW p |
|---|---:|---:|---:|---:|---:|---:|---:|
| 21 sessions | 10 | +0.30 pp | 60% | 12 | -0.10 pp | 50% | 0.872 |
| 63 sessions | 10 | +1.02 pp | 80% | 12 | -0.20 pp | 50% | 0.418 |
| 126 sessions | 10 | +1.64 pp | 70% | 12 | +1.77 pp | 50% | 0.722 |
| 252 sessions | 10 | +5.15 pp | 80% | 10 | +0.52 pp | 50% | 0.436 |

The QQQ-selected events have higher median relative performance at 21, 63, and 252 sessions. At 126 sessions, the SPY-selected group has a slightly higher median relative return. None of the group comparisons is statistically persuasive. The small sample and overlapping horizons make p-values only descriptive.

The result is compatible with the settled QQQ leadership overlay being useful over longer holding periods, but it does not establish that the overlay can be improved with a larger RSI spread, additional persistence requirement, or post-entry confirmation.

## Data integrity issue discovered

The event ledger records a QQQ-selected signal on 2014-07-31, but the associated daily context panel's `monthly_qqq_rsi_spread` is -0.811 and `monthly_qqq_lead` is false on that date. This conflicts with the QQQ-selected event classification under the controlling rule (QQQ RSI strictly greater than SPY RSI).

This is a material event-level provenance mismatch. Therefore:
- The analysis above uses the event ledger to define which asset the settled model selected and adjusted prices to measure subsequent relative returns.
- It does **not** use the daily context panel's RSI spread to test spread magnitude or threshold refinements.
- The original December 10 controlling model definitions and event generation need to be recovered and reconciled before any RSI threshold or persistence experiment can be trusted.
- This mismatch does not invalidate the arithmetic of the subsequent price-return calculations, but it limits confidence in the signal-level diagnostic.

## Interpretation

The settled overlay's selected periods show a modestly better median relative result at the 63- and 252-session horizons, but the evidence is not strong enough to support a refinement. The strongest next action is data provenance repair: recover the exact signal calculations, monthly RSI series, month-end values, and event ledger from the controlling December 10 run, then reconcile every QQQ entry/exit event to its month-end RSI spread and execution date.

Until that audit is complete, do not search for RSI spread cutoffs, add a persistence rule, or claim an improved QQQ overlay. Do not change Settled Candidate A or B.

## Governance

- Settled Candidate A unchanged.
- Settled Candidate B unchanged.
- No challenger rule or portfolio backtest run.
- No allocation recommendation.

## Reproducibility

- Canonical source artifact: [workflow run 52577815202](https://github.com/kschuyler64-web/sp500-data/actions/runs/52577815202), artifact ID `18169277808`.
- Repository branch: `research/ai-discretionary-candidate-c-charter-2026-12-29`.
