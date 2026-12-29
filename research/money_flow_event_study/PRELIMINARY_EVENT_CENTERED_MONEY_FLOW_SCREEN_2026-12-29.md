> **SUPERSEDED / DO NOT USE THE SCREENING METRICS BELOW AS VALID RESULTS.** On 2026-12-29, review found that the first matched-control and isolated-indicator scripts selected the signal date D rather than the strictly prior session D-1. That introduced signal-day information and violated the pre-signal predictor rule. The event-window extraction D-20 through D-1 was correctly anchored, but the matched-control, AUC, and pair-confirmation numbers in this document are invalidated pending rerun. Corrected scripts now use dates strictly earlier than the signal date. This document will be replaced with corrected results after the rerun completes.

# Preliminary Event-Centered Money-Flow Screen — Settled Candidates A & B
**Date:** 2026-12-29  
**Status:** Discovery screen only; no candidate rule changes authorized or made.  
**Workflow:** [Run 52566553181](https://github.com/kschuyler64-web/sp500-data/actions/runs/52566553181)  
**Code commit:** \`4231a379efc6c76372baa8f3800fe3ddead7c26c\`

## 1. Scope and event inventory

The analysis uses the frozen Settled Candidate A/B definitions. Common SPY allocation events are counted once (Candidate A retained as the canonical common event stream); Candidate B QQQ leadership switches are kept separately.

| Signal type | Events |
|---|---:|
| Early-entry trigger (\`entry_signal\`) | 36 |
| Early-entry reversal trigger (\`exit_signal\`) | 27 |
| Monthly transition to defensive | 21 |
| Monthly transition to risk-on | 22 |
| Monthly risk-on override of early-entry state | 9 |
| Candidate B QQQ leadership entry | 9 |
| Candidate B QQQ leadership exit | 8 |
| **Total unique signal events** | **132** |

The raw event ledger has 373 rows because it preserves both Candidate A and B common events and distinguishes signals from next-session executions. The 132-event diagnostic set removes those duplicate representations. Signal predictors are measured at D-1; D close is not used as a pre-signal predictor.

## 2. Data and controls

- 6,190,187 OHLCV rows, 1,050 tickers, 1990-01-02 through 2026-12-28.
- SPY history in the selected source begins 1995-01-03.
- 1,806 point-in-time membership intervals; median daily member rows: 479; median valid-return coverage among available member rows: 100%. Missing constituents are not imputed.
- 8,072 daily feature dates.
- Five non-event control dates per signal (660 matched control observations). Controls exclude dates within 20 sessions of any signal and are selected from the same five-year block and same SPY-above/below-200-day regime when sufficient controls exist; nearest matches are selected using 20-session realized volatility and 20-session return. If fewer than 20 controls are available in that block/regime, the control pool relaxes to the same trend regime.
- These are exploratory matched comparisons, not randomized tests. Some control dates can be reused across different events. AUC and hit-rate differences are screening statistics, not causal estimates.

## 3. First-pass isolated indicator findings

AUC is oriented so that larger values indicate the hypothesized direction for the event type (bullish flow for entries/risk-on changes; weakening flow for exits/defensive changes). 0.50 is no separation. The strongest non-percentile features are:

| Event type | Indicator | Events | AUC |
|---|---|---:|---:|
| Early-entry trigger | 5-session change in constituent 10-day net-volume share | 36 | **0.890** |
| Early-entry trigger | 5-session change in SPY MFI(14) | 36 | 0.829 |
| Early-entry trigger | 5-session change in SPY CMF(20) | 36 | 0.817 |
| Early-entry trigger | 5-session change in SPY OBV slope | 36 | 0.804 |
| Early-entry reversal | 5-session change in constituent up/down-volume ratio | 27 | 0.698 |
| Monthly defensive transition | Best tested individual feature | 21 | 0.546 |
| Monthly risk-on transition | SPY OBV slope level | 22 | 0.620 |
| Monthly risk-on override | 10-session change in SPY CMF(20) | 9 | 0.753 |
| QQQ leadership entry | QQQ-minus-SPY CMF(20) | 9 | **0.840** |
| QQQ leadership entry | QQQ-minus-SPY MFI(14) | 9 | **0.840** |
| QQQ leadership exit | QQQ-minus-SPY CMF(20) | 8 | **0.844** |
| QQQ leadership exit | QQQ-minus-SPY MFI(14) | 8 | **0.844** |
| QQQ leadership exit | QQQ-minus-SPY OBV slope | 8 | 0.781 |

Trailing 252-session percentile ranks were also tested. The 5-session net-volume-share change percentile ranked especially well for early-entry triggers (AUC 0.910); relative QQQ/SPY CMF and MFI percentiles ranked well around QQQ leadership changes (AUCs roughly 0.89–0.94). The very small QQQ event counts make these estimates unstable.

### Interpretation by event type

1. **Early entries are the clearest positive result so far.** Constituent net-volume flow and several ETF flow measures tend to improve over the five sessions before the existing early-entry signal. This suggests a plausible confirmation or earlier-warning overlay worth testing further.
2. **Reversal exits are not reliably preceded by broad money-flow deterioration.** Most isolated indicators are close to 0.50 AUC. The one modestly better result is the five-session change in constituent up/down-volume ratio (0.698). The event-trajectory diagnostics also show that SPY MFI and CMF frequently remain firm or rise into the reversal trigger. Money flow may be poor as a veto on these exits.
3. **Monthly regime transitions are not strongly separated by the tested money-flow measures.** The monthly defensive group is essentially indistinguishable from controls in this first pass. Monthly risk-on results are weak.
4. **QQQ leadership changes show a consistent relative-flow pattern.** QQQ-versus-SPY CMF/MFI spreads move in the expected direction and distinguish the small set of leadership transition events from matched controls. This is promising but may simply duplicate information already embedded in Candidate B's monthly relative RSI rule. It must be tested conditional on the existing RSI signal before being considered incremental.

## 4. Limited confirmation-pair screen

Only pairs from distinct information sources or distinct flow calculations were considered. Thresholds were neutral and fixed in advance (net-volume share / CMF / OBV above or below zero; MFI above or below 50; up/down volume ratio above or below 1). No parameter optimization was performed.

| Event type | Pair | Event confirmation | Matched controls | Lift |
|---|---|---:|---:|---:|
| Early-entry trigger | Constituent net-volume share + SPY MFI(14) | 55.6% | 32.2% | **+23.3 pp** |
| Early-entry trigger | Constituent net-volume share + SPY CMF(20) | 55.6% | 33.9% | **+21.7 pp** |
| Early-entry reversal | Constituent net-volume share + SPY MFI(14) | 33.3% | 65.9% | -32.6 pp |
| Monthly defensive | Constituent net-volume share + SPY MFI(14) | 28.6% | 44.8% | -16.2 pp |
| Monthly risk-on | SPY CMF(20) + SPY MFI(14) | 68.2% | 50.9% | +17.3 pp |
| QQQ leadership entry | QQQ-minus-SPY CMF(20) + QQQ-minus-SPY MFI(14) | 88.9% | 37.8% | **+51.1 pp** |
| QQQ leadership exit | QQQ-minus-SPY CMF(20) + QQQ-minus-SPY MFI(14) | 87.5% | 35.0% | **+52.5 pp** |

The early-entry pair results reinforce the isolated-indicator screen. The pair tests do not support using money flow to delay or veto reversal exits or monthly defensive transitions. The QQQ relative-flow pair is promising but not yet proven incremental to the RSI leadership rule.

## 5. Important indicator-definition correction

In the current feature implementation, the normalized 20-session A/D-line slope is mathematically identical to CMF(20): both are the 20-session sum of close-location-value times volume divided by 20-session volume. They are not independent indicators and must not be counted as separate confirmations. The next pass will retain CMF(20) as the rolling measure and test genuine A/D-line price/flow divergence separately.

## 6. What this does—and does not—establish

- No portfolio return, CAGR, Sharpe, drawdown, or wealth improvement has been demonstrated.
- The screen uses the same historical observations for discovery and evaluation; it is in-sample.
- Many indicators and event groups were screened. Reported AUCs and matched-control comparisons are not multiple-testing-adjusted. The highest values are hypothesis generators, not statistically validated findings.
- The broad constituent history has a median of 479 represented members, not a complete 500 every day. Coverage is disclosed and no missing member volume is fabricated.
- Candidate B's relative-flow measures may be correlated with its existing 14-month monthly RSI leadership comparison. Incremental value must be tested after conditioning on that existing signal.
- The daily event history for early-entry/reversal events is the recovered event record. Monthly transitions were reconstructed from the frozen SPY/XLU 10-month ratio and QQQ leadership transitions from the frozen 14-month monthly Wilder RSI comparison.

## 7. Next tests (remain within the user's money-flow research track)

1. Expand isolated constituent breadth tests to every available measure: advancing/declining volume, advancing/declining counts, net-volume share, 5/10-day smoothing, 5/10-day changes, and rolling percentiles.
2. Test true OBV and A/D divergence flags separately, including price highs/lows not confirmed by flow; remove duplicate A/D-slope/CMF representation.
3. Add event-state-matched controls: early-entry opportunities should be compared with other defensive-state sessions meeting comparable rebound/volatility conditions; reversal triggers should be compared with comparable post-entry drawdowns. This tests whether flow adds information beyond the settled model's own conditions.
4. For Candidate B, compare QQQ-relative flow with controls matched on the pre-existing monthly RSI spread and risk-on state. Do not treat a flow signal that merely restates the RSI leadership switch as incremental.
5. Test a small number of prespecified confirmations only after these refinements. Then, and only then, translate survivors into narrow portfolio challengers using the frozen execution convention and 5 bps per traded side.

**Current screening judgment:** constituent net-volume change and SPY MFI/CMF changes merit further testing around early-entry signals; QQQ-relative CMF/MFI merit conditional incremental testing around leadership switches. The current evidence does not support money-flow-based exit vetoes or monthly defensive timing changes. No strategy change is recommended at this stage.
