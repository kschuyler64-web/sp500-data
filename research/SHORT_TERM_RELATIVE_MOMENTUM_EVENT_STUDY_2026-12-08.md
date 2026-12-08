# Theory 1 — Short-Term SPY/XLU Relative-Momentum Deterioration
**Date:** 2026-12-08  
**Status:** Initial event study completed; recommendation is provisional inclusion as an exit-warning research feature only. No model change.

## Question
Does deterioration in short-horizon SPY relative to XLU tend to appear before the frozen Leading Candidate A SPY/XLU 10-month relative-momentum signal changes allocation? Does it also help identify defensive-to-risk-on reentry?

## Data and source
- Reused the audited `monthly_signals.csv` from QQQ RSI sizing diagnostic, GitHub Actions run `48073029405`, artifact `16173965560`.
- Downloaded artifact ZIP SHA-256: `c116d5b11ad01f18412288dd22c02b37d38bdd62709a0c602371d9ca1a303fb2`; size 479,083 bytes.
- Source dataset: canonical Parquet release `https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet`.
- SPY, XLU, QQQ, IEF, and XLP each had 5,515 source rows, with exact 5,012-session XNYS calendar validation over 2007-01-03 through 2026-12-03 in the source workflow.
- Excluded the incomplete December 2026 month-end signal label; latest completed signal month included is 2026-11-30.
- The source artifact's monthly ratio series uses adjusted closes. The portfolio engine uses the established adjusted-open proxy, not explicit issuer cashflow accounting.

## Predeclared event-study definition
At each month-end, define short-horizon SPY/XLU ratio returns:
- 1-month: ratio at month-end divided by ratio one completed month earlier, minus one.
- 2-month: same over two completed months.
- 3-month: same over three completed months.

For a switch signaled at month-end M, measure these returns as of M-1, the prior completed month-end. This gives the proposed indicator a full month of lead time and prevents use of the signal month's closing data.

Events:
- Risk-on to defensive: 14 transitions after a prior valid Candidate A state.
- Defensive to risk-on: 15 transitions after a prior valid state.
- The initial 2007-11-30 assignment from the portfolio's starting 100% SPY to defensive is reported separately, not included in inferential statistics.

Controls:
- Exit controls: 124 months that were risk-on at the prior month-end and remained risk-on at the next signal month.
- Entry controls: 75 months that were defensive at the prior month-end and remained defensive at the next signal month.

The same Candidate A regime changes govern the base allocation in all three QQQ challengers. The challengers also had 13 additional QQQ/SPY Restore Point transitions beyond Candidate A's 30 allocation changes (43 total each). Those additional transitions are caused by QQQ-vs-SPY RSI leadership, not the SPY/XLU regime gate, so they are not treated as target events for this SPY/XLU theory.

## Results — risk-on to defensive exits

All returns below are measured at the prior completed month-end, before the signal month.

| Prior momentum | Exit-event median | Continuing-risk-on median | Negative at prior month-end: exits | Negative: controls | AUC | Recall if negative | False-positive rate | Unadjusted rank-test p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1-month | -1.00% | +1.06% | 71.4% | 37.1% | 0.669 | 71.4% | 37.1% | 0.0196 |
| 2-month | -1.33% | +3.23% | 57.1% | 29.0% | 0.647 | 57.1% | 29.0% | 0.0358 |
| 3-month | +0.32% | +4.06% | 42.9% | 24.2% | 0.671 | 42.9% | 24.2% | 0.0183 |

A negative 1-month ratio return was present before 10 of 14 exits, but also in 46 of 124 continuing-risk-on controls. Precision was only 17.9%, compared with a 10.1% base exit frequency. The 2-month negative flag had 18.2% precision and the 3-month flag 16.7%. These are improvements over the base event frequency, but most negative-momentum observations did not precede an exit.

The median 3-month return before exits was slightly positive, so the evidence does not support a simple claim that 3-month relative momentum was usually negative before exits.

## Results — defensive to risk-on reentries

| Prior momentum | Reentry-event median | Continuing-defensive median | Positive at prior month-end: entries | Positive: controls | AUC | Recall if positive | False-positive rate | Unadjusted rank-test p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1-month | -1.50% | -1.16% | 46.7% | 38.7% | 0.591 | 46.7% | 38.7% | 0.1347 |
| 2-month | -0.70% | -2.71% | 40.0% | 26.7% | 0.549 | 40.0% | 26.7% | 0.2758 |
| 3-month | -2.33% | -2.92% | 26.7% | 34.7% | 0.484 | 26.7% | 34.7% | 0.5815 |

The indicator did not reliably identify reentries. A positive prior-month relative return was only modestly more common before reentry, and 3-month momentum performed no better than chance in this small sample.

## Interpretation and limitations
1. There is a measurable descriptive tendency for 1- and 2-month SPY/XLU deterioration to precede defensive exits. AUCs around 0.65–0.67 indicate modest separation, not a strong predictive signal.
2. The negative 1-month flag catches 71% of exits but has a 37% false-positive rate among continuing-risk-on months. Its precision is under 18%; it would warn frequently without an allocation change following.
3. The exit-side rank-test p-values are unadjusted. Six directional comparisons were examined (three horizons for exits and three for entries); none meets a conservative Bonferroni threshold of 0.0083. Event counts are small and monthly observations are serially dependent, so p-values are descriptive only.
4. The measure is derived from the same SPY/XLU ratio as the frozen 10-month signal. It may be a faster view of the same underlying information rather than genuinely incremental evidence.
5. This is an event study, not a strategy overlay backtest. No new threshold, allocation, or trade was tested. The 5-bps convention remains the requirement for any later portfolio comparison; no trading costs apply to this descriptive event table.
6. The adjusted-open accounting limitation remains attached to the underlying strategy results.

## Initial disposition
**Recommendation: provisionally INCLUDE this theory as a candidate exit-warning feature for later incremental-value testing; EXCLUDE it as a standalone allocation trigger or as a reentry signal.**

Do not add a 1-, 2-, or 3-month rule to Candidate A. Before any overlay is tested, it would need to demonstrate incremental value beyond the existing 10-month ratio signal, reduce false alarms, and improve portfolio outcomes under the frozen execution/cost protocol. No model has changed.

## Reproducibility
- Source artifact: run `48073029405`, artifact `16173965560`.
- ZIP SHA-256: `c116d5b11ad01f18412288dd22c02b37d38bdd62709a0c602371d9ca1a303fb2`.
- Script: `research/short_term_relative_momentum_event_study.py`.
- Event output: `research/short_term_relative_momentum_events_2026-12-08.csv`.
- Metrics output: `research/short_term_relative_momentum_metrics_2026-12-08.csv`.
- The script consumes the artifact's `monthly_signals.csv`; it does not download prices or execute a portfolio backtest.
