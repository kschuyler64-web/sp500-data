# Event-Centered Money-Flow Study — Settled Candidates A and B
Date: 2026-12-29
Status: Completed 2026-12-29; stop condition reached; no strategy rules changed

## Research question

At every point when Settled Candidate A or B called for an allocation change, what did money-flow and volume-participation indicators do in the sessions leading up to the signal? Did any indicator provide earlier, more reliable, or useful confirming information that could improve the timing of the existing call?

Start with the candidates' actual historical decisions. Do not begin by optimizing generic indicator thresholds or searching the entire history for attractive-looking signals.

## Controlling models and governance

Use only the controlling definitions in `SETTLED_CANDIDATES_CONTROL_REGISTER.md`:
- Settled Candidate A: monthly SPY/XLU 10-completed-month relative-strength regime, defensive 75% IEF / 25% XLP, and the 4% rebound / declining 20-session volatility early-entry state machine with 1% buffered reversal and exact saved-allocation restoration.
- Settled Candidate B: Candidate A plus the monthly QQQ-vs-SPY Wilder RSI(14) leadership choice during risk-on months.
- 5 bps per traded side; completed-close signal; next eligible XNYS session open execution.

Keep A and B unchanged as controls. All indicator tests are challengers only. Do not revive other model families or change live allocation. Do not let data reconciliation become a separate research program: use the best existing common history, record material limitations, and proceed with exploratory findings clearly labelled.

## Event ledger: the unit of analysis

Create one canonical event ledger with separate signal date and execution date. Use completed-session information only.

Capture every event in both candidate paths, including:

1. Monthly regime transition: risk-on to defensive.
2. Monthly regime transition: defensive to risk-on.
3. Early-entry signal and next-session 50% SPY entry.
4. Early-entry reversal signal and next-session restoration of saved defensive holdings.
5. Rearm event after a fresh lower close (diagnostic state event, not itself an allocation change).
6. Monthly Candidate B QQQ-to-SPY and SPY-to-QQQ leadership changes while risk-on.
7. Monthly override of an active early-entry state, where applicable.

Deduplicate shared A/B events for pooled diagnostics but retain model labels. Distinguish a change in equity exposure from a change in equity instrument (SPY vs QQQ). Report both signal dates and execution dates; never attribute a signal to the execution day's close.

For each event, record prior state, target state, weights before/after, event type, signal close, execution open, and the saved defensive allocation where relevant. Include all events, not only the large market corrections.

## Event-centered observation windows

For each signal date D, calculate indicator values and changes at:
- D-20 through D-1 sessions (daily trajectory);
- summary snapshots at D-20, D-10, D-5, D-3, and D-1;
- signal close D, shown separately for descriptive context but not treated as pre-signal evidence.

Primary predictive test uses only information available by D-1 when asking whether the call could have been anticipated before the model signalled. A second same-close test may ask whether the indicator could confirm or veto the completed-close signal, with execution still at the next open. No use of D+1 or later information to explain a signal.

Use matched non-event control dates from the same broad market regime and similar SPY trend/volatility conditions. This helps distinguish a genuine event precursor from indicators that are almost always elevated in volatile periods.

## Indicator families

### 1. Broad S&P 500 constituent volume breadth — first priority
Using point-in-time constituents and existing daily OHLCV:
- advancing volume / declining volume ratio;
- net-volume share = (advancing volume - declining volume) / (advancing volume + declining volume);
- 5- and 10-session averages of net-volume share;
- counts and persistence of strong up-volume and down-volume sessions;
- normalized cumulative net-volume flow and its 20-session slope;
- price/flow divergence at 20- and 60-session highs/lows.

This is the highest-priority family because it measures whether volume participation is broad rather than dominated by the index's largest names. Show eligible constituent coverage alongside every reading. For this exploratory phase, do not halt the study to repair every missing observation; mark unavailable dates and report coverage.

### 2. SPY price-volume indicators
Calculate independently:
- Chaikin Money Flow, 20 and 21 sessions;
- Money Flow Index, 14 sessions;
- On-Balance Volume: 20-session slope and price/OBV divergence;
- Accumulation/Distribution line: normalized 20-session slope and divergence.

Use consistent OHLCV conventions. Do not assume conventional thresholds such as CMF +0.05 or MFI 50 are optimal; first examine actual pre-event distributions and percentile ranks.

### 3. Relative flow for Candidate B
For QQQ-versus-SPY leadership transitions, calculate the same available price-volume measures for QQQ and SPY, plus their relative changes/spreads. The question is whether money-flow leadership shifts before the monthly RSI leadership signal. This is a separate sub-analysis from broad risk-on/risk-off timing.

### 4. TRIN / exchange-wide volume breadth
Include only if a usable historical series already exists in the repository or can be obtained with minimal effort. Do not block the primary work or start a new lengthy source-repair effort to obtain it.

## Analysis sequence

### Stage A — Event diagnostics (no strategy changes)
For each event type and candidate:
- Plot/describe indicator trajectories over the 20 sessions before signal.
- Compare D-20, D-10, D-5, D-3, D-1 readings and changes.
- Report median, interquartile range, percentiles, and the fraction of events where the indicator moved in the hypothesized direction.
- Compare event windows with matched non-event dates.
- Separate early-entry, early-exit, monthly risk-on, monthly defensive, and QQQ leadership transitions. Do not average unlike decisions together.

This stage answers whether the indicator tends to move before the model's call and how consistently.

### Stage B — Isolated indicator tests
Test each indicator alone, with a small predeclared set of representations:
- level / sign;
- 5- or 10-session change and persistence;
- rolling percentile/rank;
- divergence flag.

For entry events, test whether it identifies higher-quality rebounds or allows earlier entries. For exit events, test whether it warns of deterioration before the existing signal or helps avoid false exits. Avoid optimizing dozens of thresholds on the same sample.

### Stage C — Confirmation tests
Only after Stage B, test a limited number of two-indicator confirmations. Prefer distinct information sources, for example:
- broad constituent net-volume flow + SPY CMF;
- broad up/down volume + MFI;
- broad cumulative flow slope + OBV divergence.

Do not combine highly correlated SPY-only transforms and call that independent confirmation. Compare each pair against both individual components.

### Stage D0 — Forward-return timing diagnostic

Before full portfolio challengers, evaluate the first and latest three-session persistent flow runs in the 60-session pre-event window. Enter at the next eligible session open and measure 5-, 10-, and 20-session incremental returns for the relevant allocation change. Use adjusted open/close total-return prices and the frozen 5 bps per traded side cost assumption. Exclude left-censored first runs from forward-return scoring because their true first trigger predates the observation window; retain them in trigger-rate diagnostics. Compare event observations with state-matched controls, equal-weighting controls within each event. This is an event study, not a portfolio backtest; only promising signals advance to full portfolio challengers.

### Stage D — Portfolio impact
For any promising signal, implement a narrowly defined challenger against both settled controls:
- earlier action: move the relevant existing transition forward only when the indicator condition was already satisfied at D-k;
- confirmation: require the indicator at D-1 or D to confirm the existing call;
- delay/veto: delay an existing action only under a predeclared contrary-flow condition.

Preserve all unrelated rules, the exact saved-allocation behavior, next-session execution, and 5 bps costs. A money-flow overlay must not independently invent new allocations.

Calculate ending wealth, CAGR, maximum drawdown, annualized volatility, Sharpe (rf=0), turnover/transition count, fees, time in each allocation, and event-level attribution. Show what happened to missed rebounds, whipsaws, and false warnings.

## Evaluation and safeguards

- Use the same dates, candidate state histories, execution convention, and cost model for each paired baseline/challenger.
- Start with the full available common history for discovery, but clearly label in-sample findings.
- Use chronological splits for confirmation: develop on earlier events, validate on later events, and preserve a final holdout where sample size permits.
- Report event counts and coverage; small samples must be called exploratory, not statistically conclusive.
- Test nearby thresholds to see whether an apparent improvement is stable rather than a single lucky cutoff.
- Require incremental value beyond the settled candidates' existing price, volatility, and monthly regime information.
- A result that raises CAGR but materially worsens drawdown/Sharpe must be presented as a tradeoff, not an improvement.
- Do not accept an overlay solely because it reduces one historical drawdown. Assess full-period compounding and multiple market regimes.
- No changes to either settled candidate without explicit user approval.

## Practical scope and data policy

Use existing repository price/volume history, membership history, daily state outputs, and prior event ledgers wherever possible. The existing source data need not be made perfect before the first event study. Do not spend additional cycles trying to reconcile every historical vendor discrepancy. Flag the affected feature/date, continue with the usable sample, and do not claim precision beyond the data.

The currently running isolated full-pipeline validation is separate infrastructure work. It must not hold up the event-centered money-flow research. If it remains stuck in verification, preserve whatever artifact it produces and move on with existing inputs rather than repeatedly rebuilding the full dataset.

## Decision rule for ending the research

If no isolated indicator or small confirmation pair produces a robust, incremental improvement in CAGR, Sharpe, drawdown, or a clearly superior risk/return tradeoff across multiple periods, conclude that money-flow overlays have not added value. Do not continue adding indicators indefinitely. At that point, report that the settled candidates may be as good as the evidence supports and recommend ending this line of model refinement unless new evidence or a genuinely new hypothesis emerges.


## Final disposition — 2026-12-29

All planned event-centered indicator, confirmation-pair, persistence, 60-session, forward-return, and bounded portfolio-challenger tests are complete. The event-level signals did not translate into robust full-portfolio improvements in CAGR, Sharpe, and drawdown. The money-flow research stop condition has been reached; no further threshold expansion within this indicator family is justified.

See research/money_flow_event_study/MONEY_FLOW_PORTFOLIO_CHALLENGER_RESULTS_2026-12-29.md and workflow run https://github.com/kschuyler64-web/sp500-data/actions/runs/52577815202.
