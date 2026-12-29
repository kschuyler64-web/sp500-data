# HYG/LQD Event Diagnostic — Preliminary Results (2026-12-29)

## Executive result

The first HYG/LQD event diagnostic completed successfully on GitHub Actions run **52585869997**. The adjusted-close panel passed its eight integrity assertions. The analysis joined the HYG/LQD daily ratio features to the frozen Candidate A/B event ledger and state-matched control dates.

**One preliminary pattern merits follow-up:** HYG underperformed LQD over the preceding 60 sessions at Candidate A early-entry signals, relative to matched observations in comparable Candidate A states. This pattern survives leave-one-period-out checks. The 20-session result is less robust. The result is an event-level diagnostic, not evidence that changing the model improves portfolio performance.

No rules or allocations in Settled Candidate A or B were changed.

## Data and sample

- Source: `manisahni/marketdata` daily adjusted-close panel; yfinance `auto_adjust=True` according to source README.
- HYG/LQD common history: 4,960 sessions, 2007-04-11 through 2026-12-24.
- SHA-256: `522020351e1dcffe359a43409f52cb85afaa4e570b465711c07b78c3d8eabf49`.
- 91 event-type rows were covered, across seven event labels. This total includes B monthly-risk-on-QQQ observations that overlap with A monthly risk-on events; do not treat these as independent observations.
- Core A events with matched controls: 16 early-entry signals, 27 early-entry reversals/exits, 13 monthly defensive transitions, 14 monthly risk-on transitions.
- B leadership subset: 6 QQQ leadership entries, 7 exits; B monthly-risk-on-QQQ subset: 8. These are very small and/or overlap A's shared regime changes.

Feature values were taken from the last completed daily close strictly before each event signal date. Matched controls were inherited from the frozen money-flow study and selected to represent comparable model states. Event-level comparisons use each event's control median; events, not individual control rows, are the unit of summary.

## Main finding: Candidate A early-entry signals

At 16 early-entry signals, the event-minus-matched-control median differences were:

| Feature | Median paired difference | Share of events with negative difference |
|---|---:|---:|
| HYG/LQD relative return, 20 sessions | -6.25 percentage points | 68.8% |
| HYG/LQD relative return, 60 sessions | -2.19 percentage points | 81.3% |
| HYG/LQD ratio drawdown from 20-session high | -0.37 percentage points | 56.3% |
| Change in 20-session relative return (acceleration) | -3.81 percentage points | 62.5% |

Negative relative return means HYG has underperformed LQD. This is consistent with credit-market risk appetite still being weak when Candidate A's early-entry signal appears.

### Crisis/period sensitivity

Predefined broad period clusters were used for sensitivity analysis (GFC 2007–09; 2010–13; 2014–19; COVID 2020–21; 2022; 2023–26). For early-entry events, the 60-session paired difference remained negative after omitting any one of the four periods with observations:

- Omit GFC 2007–09: median -1.99 pp (8 events remain).
- Omit COVID 2020–21: median -2.15 pp (15 remain).
- Omit 2022: median -2.19 pp (14 remain).
- Omit 2023–26: median -9.57 pp (11 remain).

A cluster bootstrap that resampled these four broad periods (rather than treating all 16 events as independent) gave a 95% interval of **-11.17 to -1.84 percentage points** for the median 60-session paired difference. The corresponding 20-session interval was **-7.35 to +1.47 percentage points**, crossing zero. The 60-session pattern is therefore the more stable of the two in this small sample, but the four-cluster basis remains a very small effective sample.

Interpretation: the 60-session relative credit trend may be a useful *recovery-quality confirmation* for Candidate A early entries. It may indicate that the equity rebound trigger can arrive while high-yield credit still lags investment grade. It does not yet establish the right threshold, whether waiting helps, or whether it would reduce missed V-shaped recoveries.

## Other Candidate A events

### Early-entry exits / reversals

For 27 exit signals, the median paired difference was -0.66 pp over 20 sessions and +0.40 pp over 60 sessions. Only 55.6% of events had lower 20-session relative strength than controls; 46.2% had lower 60-session relative strength. This is weak and inconsistent. HYG/LQD does not presently appear to provide a dependable early-exit confirmation.

### Monthly defensive transitions

For 13 events, median paired differences were +0.04 pp over 20 sessions and +0.17 pp over 60 sessions. Expected deterioration was not consistently present. No useful confirmation was identified.

### Monthly risk-on transitions

For 14 events, the median paired difference was +1.05 pp over 20 sessions and +0.29 pp over 60 sessions. The 20-session difference was positive in 64.3% of events; the period-cluster bootstrap interval was +0.24 to +2.26 pp. This may mean credit conditions are modestly firmer at monthly risk-on transitions, but it is not evidence of incremental predictive value or a timing improvement. The 60-session effect is weak.

## Candidate B leadership events

Candidate B's QQQ leadership entries (n=6) and exits (n=7) show no consistent separation in HYG/LQD relative strength. The samples are too small for a reliable conclusion. The eight B monthly-risk-on-QQQ observations overlap the shared A monthly risk-on state and must not be treated as independent validation.

## Research decision

**Do not create a portfolio overlay yet.** The early-entry 60-session result is sufficiently coherent to justify one narrowly scoped follow-up diagnostic, not a rule change:

1. Test whether weak HYG/LQD 60-session relative strength at A early-entry signals is associated with a higher rate of early-entry reversals or worse subsequent SPY outcomes than stronger-credit early-entry signals.
2. Use a single predeclared split based on sign (negative vs nonnegative 60-session relative return), not an optimized threshold.
3. Compare against the same matched-control framework and report crisis-cluster sensitivity.
4. Specifically inspect V-shaped recovery episodes so a proposed credit gate does not simply delay the strongest recoveries.
5. Only if this diagnostic shows stable outcome separation should one simple portfolio challenger be defined and tested against both A and B with identical dates, next-session execution, and 5 bps per traded side.

The exit and monthly-defensive findings do not justify separate research branches. Stop those subquestions unless new evidence emerges.

## Limitations

- Adjusted prices are sourced from a Yahoo Finance/yfinance-derived mirror, not an independent price vendor. Integrity assertions catch obvious corruption but do not independently validate every dividend adjustment.
- The HYG/LQD file has adjusted closes only. It does not provide next-session opens or dated distributions.
- The control dates and event-state construction are inherited from the prior event-study artifact; the controls are state matched, not randomized.
- Some events cluster within the same crisis. Confidence intervals must therefore be interpreted at the crisis/period level, not as conventional independent-event inference.
- This is not a portfolio backtest. No CAGR, drawdown, Sharpe, or turnover claim is made.

## Reproducibility

- Workflow run: https://github.com/kschuyler64-web/sp500-data/actions/runs/52585869997
- Diagnostic artifact: `hyg-lqd-event-diagnostic`, artifact ID `18171647151`, retained 90 days.
- Event-level output: `hyg_lqd_event_level.csv`.
- Summary output: `hyg_lqd_event_summary.csv`.
- Period sensitivity output: `hyg_lqd_era_sensitivity.csv`.
- SHA-256 output: `daily_adjclose.sha256`.
- Runner: https://github.com/kschuyler64-web/sp500-data/blob/research/ai-discretionary-candidate-c-charter-2026-12-29/research/ai_discretionary_candidate_c/run_hyg_lqd_event_diagnostic.py

**Bottom line:** HYG/LQD 60-session relative weakness is a credible candidate confirmation variable for Candidate A early entries, but it has not earned a portfolio overlay. The next test must establish whether it distinguishes failed/fragile rebounds from successful recoveries without sacrificing V-shaped reentries.
