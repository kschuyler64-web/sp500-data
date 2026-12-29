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

## Signal provenance cross-check and RSI-spread diagnostic

An initial check against the event-study context panel appeared to show a contradiction on 2014-07-31: the panel reported a negative monthly RSI spread and a false QQQ-lead flag. I recovered the earlier, frozen `qqq-rsi-sizing-diagnostic` artifact from workflow run [48073029405](https://github.com/kschuyler64-web/sp500-data/actions/runs/48073029405), artifact ID `16173965560`. Its `monthly_signals.csv` is the signal-level reference produced by the original 14-month Wilder RSI implementation.

That original signal file confirms **all 10 QQQ-selected event dates** in the event ledger had both a positive Candidate A monthly risk-on signal and QQQ RSI strictly greater than SPY RSI. For 2014-07-31 specifically, QQQ RSI was 79.366 versus SPY RSI 75.896, a +3.469-point spread. The apparent mismatch was in the later event-study context panel, not in the original monthly signal artifact.

The context panel's RSI fields therefore must not be used as a substitute for the original monthly signal ledger. I retained this provenance warning, but the event classifications are now cross-checked against the original monthly signal file.

### Does a larger RSI lead predict stronger QQQ outperformance?

Using the original monthly signal file, I matched each of the 10 QQQ-selected spell starts to its exact month-end RSI spread and compared that spread with subsequent QQQ-minus-SPY relative return:

| Horizon | Spearman correlation: RSI spread vs subsequent relative return | p-value |
|---|---:|---:|
| 21 sessions | +0.055 | 0.881 |
| 63 sessions | +0.006 | 0.987 |
| 126 sessions | -0.006 | 0.987 |
| 252 sessions | -0.127 | 0.726 |

There is no evidence in this tiny sample that a larger RSI spread predicts better subsequent QQQ relative performance. In particular, the largest spread did not reliably precede the strongest relative outcomes. This does not invalidate the strict greater-than selection rule; it does argue against increasing the RSI threshold based on these data.

The recovered monthly signal artifact's SHA-256 for `monthly_signals.csv` is `c614ab385a7f76f9a3d915aea0a56d4d6d116a8521c6da05f8b69d9193a63757`. Its methodology specifies 14-month monthly Wilder RSI, arithmetic seed then Wilder smoothing, two-year pre-start RSI warm-up, strict QQQ RSI greater-than-SPY comparison, completed month-end signals, and next-session-open execution. The artifact was generated by the December 8 QQQ RSI sizing diagnostic and is a source reference for the RSI calculation, not a full reproduction of the settled early-entry state machine.

## Monthly persistence check

I also evaluated each completed risk-on month from the original monthly signal file. For each month-end signal, the holding-period proxy runs from the next eligible session's adjusted open through the final trading session of the following calendar month. This creates non-overlapping monthly holding periods, although observations within the same leadership spell remain serially related.

- QQQ leadership active: 98 risk-on months (16 first months of a new leadership spell; 82 persistent months).
- SPY selected: 41 risk-on months when the QQQ RSI lead condition was false.

| Monthly state | Months | Median QQQ minus SPY return | Positive relative months |
|---|---:|---:|---:|
| QQQ lead active | 98 | +0.32% | 59.2% |
| SPY selected | 41 | +0.60% | 58.5% |
| First month of QQQ lead | 16 | +0.06% | 50.0% |
| Persistent QQQ lead | 82 | +0.38% | 61.0% |

The first-month versus persistent-month relative-return comparison has an exact Mann–Whitney p-value of 0.658. The QQQ-versus-SPY selected monthly state comparison has p=0.376. RSI spread magnitude has a Spearman correlation of -0.133 with the next-month QQQ-minus-SPY return (p=0.193).

These monthly figures do not show that persistence or a larger RSI spread is a useful enhancement. They are descriptive, and p-values do not account for clustering within the nine QQQ-lead spells. In particular, the QQQ-lead months do not have a higher median next-month relative return than the SPY-selected months in this sample.


## Relative drawdown trade-off

I also measured the maximum peak-to-trough drawdown of QQQ and SPY from the next-session execution open through each forward horizon. These are event-window drawdowns, not portfolio maximum drawdowns.

| QQQ-selected spell horizon | Median QQQ max drawdown | Median SPY max drawdown | Median QQQ-minus-SPY drawdown difference |
|---|---:|---:|---:|
| 21 sessions | -3.61% | -3.19% | -0.29 pp |
| 63 sessions | -5.19% | -6.32% | -0.54 pp |
| 126 sessions | -10.08% | -7.66% | -1.93 pp |
| 252 sessions | -14.18% | -11.12% | -2.03 pp |

A negative drawdown difference means QQQ's worst interim decline was deeper. In the QQQ-selected spells, QQQ had the deeper maximum drawdown in 7 of 10 events over 252 sessions. Thus the observed positive median relative return at one year came with a greater interim drawdown in most spells.

For comparison, during SPY-selected risk-on starts, QQQ's median 252-session drawdown was -14.91% versus -8.78% for SPY, and QQQ had the deeper drawdown in all 10 complete windows. This illustrates why the existing leadership filter may be useful as a state selector, but the samples remain too small to infer reliable conditional risk reduction.

These are descriptive event-window metrics; overlapping periods, path dependence, and small samples prevent strong statistical conclusions.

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
