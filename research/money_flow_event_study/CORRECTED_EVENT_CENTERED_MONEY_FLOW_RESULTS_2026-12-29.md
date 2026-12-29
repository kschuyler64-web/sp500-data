# Corrected Event-Centered Money-Flow Results — Settled Candidates A & B
**Date:** 2026-12-29  
**Status:** Historical interim event-screen report; superseded by the completed portfolio-challenger report.  
**Final completed workflow:** [Run 52577815202](https://github.com/kschuyler64-web/sp500-data/actions/runs/52577815202)  
**Final report:** research/money_flow_event_study/MONEY_FLOW_PORTFOLIO_CHALLENGER_RESULTS_2026-12-29.md

## Final status note

The event-level tests described in this interim report were subsequently completed with forward-return diagnostics and full-period portfolio challengers. No money-flow overlay improved the settled candidates robustly. The final report above supersedes the interim next-step recommendations below; the stop condition has been reached and no candidate rules were changed.

## 1. Timing audit and correction

The first matched-control/AUC implementation accidentally selected signal-day close D instead of the strictly prior session D-1. Those first matched-control, AUC, and pair results are invalid and must not be used. The event-window extraction itself was correctly anchored D-20 through D-1. The corrected matched-control, isolated-indicator, and pair scripts now use dates strictly earlier than the signal date. The results below are based on that D-1 correction.

No D or later price/volume observations are used as predictors. Signal-day close is retained separately for descriptive reference only.

## 2. Event inventory

| Decision type | Event observations |
|---|---:|
| Early-entry trigger | 36 |
| Early-entry reversal | 27 |
| Monthly transition to defensive | 21 |
| Monthly transition to risk-on | 22 |
| Monthly risk-on override | 9 |
| Candidate B QQQ leadership entry | 9 |
| Candidate B QQQ leadership exit | 8 |

These are 132 event-type observations across 121 distinct signal dates. The 9 monthly overrides coincide with 9 monthly risk-on transition dates; two QQQ leadership changes also coincide with monthly risk-on dates. Common A/B SPY decisions are counted once for analysis, while Candidate B's QQQ switches are kept separate.

## 3. Data coverage

- 6,190,187 OHLCV rows across 1,050 tickers, 1990-01-02 through 2026-12-28.
- SPY history in the selected source begins 1995-01-03.
- 1,806 point-in-time membership intervals; median daily represented member count is 479, with 100% valid-return coverage among represented member rows. Missing constituents are not imputed.
- Daily feature panel contains 8,072 dates.
- Measures include constituent advancing/declining volume and counts, up/down-volume ratios, net-volume share, normalized cumulative net-volume flow, SPY CMF(20), MFI(14), OBV, true OBV/A-D divergences over 20/60 sessions, and QQQ-versus-SPY CMF/MFI/OBV flow measures.
- A normalized 20-session A/D-line slope is mathematically identical to CMF(20) under the implementation's formula. It is not treated as an independent indicator or confirmation.
- An S&P 500 constituent TRIN proxy is now computed directly from the same point-in-time breadth data: (advancers / decliners) divided by (advancing volume / declining volume), with 5- and 10-session smoothing, changes, and percentile ranks. This follows the standard Arms Index formula ([StockCharts reference](https://chartschool.stockcharts.com/table-of-contents/market-indicators/arms-index-trin)). It is an S&P 500 constituent measure, not NYSE-wide TRIN. No separate exchange-wide historical TRIN series was found in the repository.

## 4. Controls

The analysis uses two control designs.

### General matched controls
Five non-event dates per event where available (660 control observations), excluding the 20-session window around every signal. Controls are selected from the same five-year block and same SPY-above/below-200-day regime where enough observations exist, then matched on 20-session realized volatility and 20-session return.

### Candidate-state-matched controls
These are the more relevant incremental tests:

- **Early-entry triggers:** other defensive, armed sessions, same SPY 200-day regime and same D-1 volatility-gate status, with nearest rebound from the tracked low, volatility, and return. 36 events / 180 controls.
- **Reversal triggers:** other active early-entry sessions, same trend regime, matched on drawdown from the actual SPY entry fill, entry age, volatility, and return. 27 / 135.
- **Monthly defensive:** same prior monthly risk-on state and nearby prior SPY/XLU ratio momentum; 21 events / 81 controls.
- **Monthly risk-on:** same prior defensive state and nearby prior ratio momentum; 20 of 22 events found eligible controls / 84 controls.
- **QQQ leadership entry/exit:** same prior risk-on state and same prior QQQ-leadership state, matched on prior monthly RSI spread, trend, volatility, and return; 9 / 35 and 8 / 34 respectively.

The 9 monthly override observations are represented by the coincident monthly risk-on events rather than double-counted as a separate control group.

## 5. Valid D-20-to-D-1 trajectory observations

| Indicator trajectory | Event type | Moved in expected direction |
|---|---|---:|
| Constituent net-volume share (10-day) | Early entry | 78% |
| Constituent up/down-volume ratio (10-day) | Early entry | 75% |
| SPY MFI(14) | Early entry | 75% |
| SPY CMF(20) | Early entry | 64% |
| SPY OBV slope | Early entry | 69% |
| SPY MFI(14) | Reversal exit | 22% |
| SPY CMF(20) | Reversal exit | 37% |
| SPY OBV slope | Reversal exit | 30% |
| QQQ-minus-SPY CMF(20) | QQQ leadership entry | 100% |
| QQQ-minus-SPY MFI(14) | QQQ leadership entry | 67% |
| QQQ-minus-SPY CMF(20) | QQQ leadership exit | 100% |
| QQQ-minus-SPY MFI(14) | QQQ leadership exit | 75% |

The early-entry group generally shows improving breadth and flow before the candidate's trigger. The reversal group generally does not show broad money-flow deterioration; MFI and OBV often improve into the stop event. QQQ-relative CMF moves consistently with Candidate B's leadership transitions.

## 6. Isolated indicators with candidate-state-matched controls

AUC is oriented in the hypothesized direction: improving flow for bullish transitions and weakening flow for defensive/exit transitions. 0.50 indicates no separation. Values are screening statistics, not proof of causation.

| Event type | Strongest isolated features | AUC |
|---|---|---:|
| Early-entry trigger (36) | Constituent up-volume share (5-day) | 0.832 |
|  | S&P 500 constituent TRIN (10-day) | 0.718 |
|  | Constituent net-advancer share (5-day) | 0.826 |
|  | Constituent up/down-volume ratio (5-day) | 0.819 |
|  | Constituent net-volume share (5-day) | 0.819 |
|  | Advancer/decliner count ratio (5-day) | 0.812 |
| Reversal exit (27) | SPY CMF(20) | 0.682 |
|  | S&P 500 constituent TRIN (5-day change over 5 sessions) | 0.676 |
|  | Constituent cumulative-flow slope (20-day) | 0.632 |
| Monthly defensive (21) | Best tested feature: constituent up/down-volume ratio change | 0.608 |
|  | S&P 500 constituent TRIN (5-day change over 5 sessions) | 0.565 |
| Monthly risk-on (20 matched) | QQQ-minus-SPY MFI(14), 5-day change | 0.722 |
|  | S&P 500 constituent TRIN (5-day level) | 0.688 |
|  | QQQ-minus-SPY CMF(20), 5-day change | 0.680 |
|  | QQQ-minus-SPY OBV slope, 5-day change | 0.678 |
| QQQ leadership entry (9) | QQQ-minus-SPY CMF(20) | 0.889 |
|  | S&P 500 constituent TRIN (5-day change over 5 sessions) | 0.716 |
|  | QQQ-minus-SPY MFI(14) | 0.864 |
| QQQ leadership exit (8) | QQQ-minus-SPY MFI(14) | 0.969 |
|  | S&P 500 constituent TRIN (5-day level) | 0.906 |
|  | S&P 500 constituent TRIN (5-day change over 5 sessions) | 0.875 |
|  | QQQ-minus-SPY CMF(20) | 0.922 |
|  | QQQ-minus-SPY OBV slope | 0.906 |

The TRIN composite is derived from the same constituent advance/decline and up/down-volume inputs, so it is a compact breadth composite rather than an independent data source. Its short-term change is notable around reversal exits, while its level has moderate value around risk-on and early-entry events. The 252-session trailing percentile ranks were also tested using fixed 60th/40th percentile directional bands. They often rank well around QQQ transitions, but the 8–9-event samples make extreme AUCs unstable. No thresholds were optimized.

### True divergence tests

20- and 60-session OBV and A/D price/flow divergence flags, plus constituent cumulative-flow divergence at 20/60 sessions, were tested separately. They were infrequent and did not produce a robust, repeatable improvement over the level/slope indicators. The earlier A/D-slope/CMF duplicate was removed from the independent-feature set.

## 7. Fixed-threshold confirmation pairs

Thresholds were neutral and prespecified (net-volume share / CMF / OBV above or below zero; MFI above or below 50; up/down-volume ratio above or below 1). These are same-date D-1 confirmations, not optimized rules.

| Event type | Pair | Event rate | Matched-control rate | Difference |
|---|---|---:|---:|---:|
| Early entry | Constituent net-volume share + SPY CMF(20) | 52.8% | 21.7% | **+31.1 pp** |
| Early entry | Constituent TRIN (5-day) + SPY CMF(20) | 30.6% | 10.0% | +20.6 pp |
| Early entry | Constituent net-volume share + SPY MFI(14) | 41.7% | 16.1% | **+25.6 pp** |
| Early entry | SPY CMF(20) + SPY MFI(14) | 38.9% | 14.4% | +24.4 pp |
| Reversal exit | Constituent net-volume share + SPY CMF(20) | 7.4% | 32.6% | -25.2 pp |
| Reversal exit | Constituent net-volume share + SPY MFI(14) | 14.8% | 32.6% | -17.8 pp |
| Monthly defensive | Constituent net-volume share + SPY MFI(14) | 28.6% | 51.4% | -22.9 pp |
| Monthly risk-on | Up/down-volume ratio + SPY OBV slope | 80.0% | 57.0% | +23.0 pp |
| Monthly risk-on | Constituent TRIN (5-day) + SPY CMF(20) | 40.0% | 19.0% | +21.0 pp |
| QQQ leadership entry | QQQ-minus-SPY CMF(20) + MFI(14) | 88.9% | 30.6% | **+58.3 pp** |
| QQQ leadership exit | QQQ-minus-SPY CMF(20) + MFI(14) | 87.5% | 16.7% | **+70.8 pp** |
| QQQ leadership exit | Constituent TRIN (5-day) + SPY MFI(14) | 50.0% | 30.0% | +20.0 pp |

This is the clearest initial screen: constituent breadth plus SPY flow may add confirmation around Candidate A early entries; the QQQ-relative CMF/MFI pair strongly distinguishes Candidate B leadership changes. These findings still require persistence and portfolio-level testing.

## 8. Three-session persistence and timing

The first persistence pass asked whether a condition appeared at least once during D-20 through D-1. Many signals were already present at the start of that window, and some also appeared in controls. That "ever in the window" measure is not a useful timing rule by itself.

The refined test requires a condition to hold for three consecutive sessions and separately reports whether that three-session condition is still active at D-1. The D-1-active rates below are the more useful timing measure.

| Event type | Three-session condition active at D-1 | Matched controls | Lift |
|---|---|---|---:|
| Early entry | Constituent up/down-volume ratio 5-day trailing rank: 72.2% | 22.2% | **+50.0 pp** |
| Early entry | Constituent TRIN (10-day) | 19.4% | 1.1% | +18.3 pp |
| Early entry | Constituent up-volume share (5-day): 63.9% | 16.7% | **+47.2 pp** |
| Early entry | Constituent net-volume share (5-day): 63.9% | 22.2% | **+41.7 pp** |
| Early entry | Advancer/decliner count ratio (5-day): 55.6% | 18.3% | +37.2 pp |
| Reversal exit | Best individual: QQQ-minus-SPY MFI trailing rank | 51.9% | 37.0% | +14.8 pp |
| Reversal exit | Constituent TRIN (5-day change over 5 sessions) | 40.7% | 11.1% | **+29.6 pp** |
| Monthly defensive | Best individual: constituent up-volume share trailing rank | 38.1% | 21.0% | +17.1 pp |
| Monthly risk-on | SPY OBV slope (20-day) | 80.0% | 52.0% | +28.0 pp |
| Monthly risk-on | Constituent TRIN (10-day) | 25.0% | 14.0% | +11.0 pp |
| QQQ leadership entry | QQQ-minus-SPY CMF(20) | 100.0% | 35.0% | **+65.0 pp** |
| QQQ leadership entry | Constituent TRIN (5-day) | 33.3% | 13.3% | +20.0 pp |
| QQQ leadership entry | QQQ-minus-SPY MFI(14) | 77.8% | 39.4% | +38.3 pp |
| QQQ leadership exit | QQQ-minus-SPY MFI(14) | 100.0% | 26.7% | **+73.3 pp** |
| QQQ leadership exit | Constituent TRIN (5-day change over 5 sessions) | 87.5% | 14.2% | **+73.3 pp** |
| QQQ leadership exit | QQQ-minus-SPY CMF(20) | 87.5% | 30.8% | **+56.7 pp** |

For the leading pair confirmations, the three-session condition was still active at D-1 in:
- Early entry: constituent net-volume share + SPY MFI, 22.2% versus 10.0% controls; constituent net-volume share + SPY CMF, 22.2% versus 10.6%.
- Reversal exit: the same pairs were less common than controls (7.4% versus 17.8%; 0.0% versus 16.3%).
- Monthly defensive: both pairs were less common than controls (19.0% versus 35.2% and 36.2%).
- Monthly risk-on: net-volume share + CMF was 60.0% versus 42.0%.
- QQQ leadership entry: QQQ-relative CMF + MFI was 77.8% versus 21.7%.
- QQQ leadership exit: QQQ-relative CMF + MFI was 87.5% versus 11.7%.

The constituent TRIN(5-day change over 5 sessions) is a notable exception around reversal exits: it remains bearish for three sessions into D-1 in 40.7% of reversal events versus 11.1% of matched controls, with a median latest-run lead of five sessions. This is a promising warning candidate, not yet a justified exit veto. Around QQQ leadership exits, the same TRIN-change condition is active in 87.5% versus 14.2% of controls, but that group has only eight events. When a condition remained active at D-1, the latest three-session run necessarily ended at D-1 (one session before the candidate signal close). The earliest persistent occurrence often began much earlier in the 20-session window; that is not evidence of a precise 20-day lead. The useful observation is whether the condition remains active immediately before the signal and is uncommon in matched controls.

A 60-session sensitivity extension used a stricter 60-session event-exclusion window for controls. It retained 29/36 early-entry events with 102 controls, but only 12/27 reversal events with 17 controls and 7/8 QQQ exits with 16 controls. Many first persistent runs began 45–60 sessions before the event, indicating a long-lived market backdrop rather than a fresh timing trigger. The 60-session results are therefore sensitivity evidence; the better-powered 20-session state-matched D-1 comparison remains primary.

## 9. Current screening judgment and next tests

1. **Continue testing early-entry confirmation.** The strongest candidates are constituent net-volume share / up-volume share / advancer breadth paired with SPY CMF or MFI. Check whether three-session persistence remains active at D-1 and how often it appears in matched controls.
2. **Do not add a general money-flow exit veto yet.** CMF/MFI and their fixed confirmations generally do not deteriorate into the early-entry reversal signal. The TRIN 5-day change is a promising standalone warning (40.7% of exits versus 11.1% of controls, median latest-run lead five sessions); test it with carefully chosen independent confirmations and portfolio impact before considering any exit change.
3. **Continue conditional QQQ-relative testing.** QQQ-minus-SPY CMF/MFI are strong around leadership switches even after matching the prior RSI leadership state, but the sample remains small. Test whether the flow signals precede the RSI switch and add portfolio value.
4. **Do not add a broad monthly defensive overlay yet.** The isolated measures and pairs do not show a reliable improvement.
5. Only after the timing tests identify stable, persistent candidates should narrow challengers be run through the portfolio engine with the settled execution convention and 5 bps per traded side. Compare ending wealth, CAGR, Sharpe, max drawdown, turnover, false warnings, and missed recoveries.

All reported tests are in-sample discovery screens with small event counts and multiple indicators. AUCs and confirmation lifts are not multiple-testing-adjusted and do not establish portfolio performance. No settled rule, allocation, or live candidate has been changed.
