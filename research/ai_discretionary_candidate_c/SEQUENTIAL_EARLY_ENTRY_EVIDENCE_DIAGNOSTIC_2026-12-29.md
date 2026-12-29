# Sequential Evidence After Candidate A Early Entry — 2026-12-29

## Executive decision

**No sequential filter is approved.** The event data confirm that early-entry reversals tend to occur sooner than monthly risk-on overrides, but the tested daily features do not reliably distinguish the two outcomes during the first five sessions. A 10-session SPY return shows a promising nominal separation among the small number of events still unresolved at that point, but it is one of 28 exploratory comparisons and is not robust enough to advance.

No Candidate A or B rule, allocation, or execution instruction is changed. No portfolio backtest was run.

## Research question

Can information arriving after the existing Candidate A early-entry signal distinguish a temporary rebound from a durable recovery without delaying successful recoveries?

This is relevant to both settled candidates because Candidate B inherits Candidate A's early-entry state logic. The analysis uses Candidate A's canonical early-entry events only, avoiding duplicate A/B copies.

## Data and timing

- Canonical event ledger and daily state-context panel from the retained settled A/B money-flow artifact, workflow run [52577815202](https://github.com/kschuyler64-web/sp500-data/actions/runs/52577815202), artifact ID `18169277808`.
- Sample: 36 Candidate A early-entry signals with subsequent state outcomes.
- Outcomes: 27 early-entry reversals and 9 monthly risk-on overrides.
- The next eligible session's adjusted open is used as the entry-price anchor. Landmark features are observed at the close of trading sessions 1, 3, 5, and 10 after execution.
- At each landmark, events already resolved by that close are excluded. Thus the analysis asks: among entries that have survived unresolved to this landmark, do observed features distinguish eventual reversals from monthly overrides?
- Predictors include SPY return from execution open, constituent net-advancer breadth, net-volume share, up/down volume ratio, change in 20-session realized volatility from the signal date, and QQQ-minus-SPY five-session relative return.
- Seven features were tested at four landmarks: 28 comparisons. No multiple-testing correction was applied; results are exploratory.
- The panel uses daily observations and features built in the original event-study pipeline. This is not a fresh independent data source or a fully independent validation sample.

## State-transition timing

| First subsequent outcome | Events | Median trading sessions | Mean trading sessions | Range |
|---|---:|---:|---:|---:|
| Early-entry reversal | 27 | 4 | 9.2 | 1–58 |
| Monthly risk-on override | 9 | 42 | 80.3 | 13–231 |

Of the 27 reversals:
- 5 occurred by the first execution-session close;
- 13 had occurred by the third session;
- 19 had occurred by the fifth session;
- 21 had occurred by the tenth session;
- 24 had occurred by the 30th session;
- all 27 had occurred by the 60th session.

This confirms that the early-entry state is front-loaded with reversal risk. However, 8 reversals remain unresolved beyond five sessions, so a simple five-session waiting rule would not eliminate failed entries and would delay participation in all successful cases.

## Landmark sample sizes

| Landmark | Reversals still unresolved | Monthly overrides still unresolved | Total |
|---|---:|---:|---:|
| Session 1 | 22 | 9 | 31 |
| Session 3 | 14 | 9 | 23 |
| Session 5 | 8 | 9 | 17 |
| Session 10 | 6 | 9 | 15 |

The sample shrinks because many reversals have already occurred. This conditioning is intentional for the question being asked, but it creates small, selected survivor groups at later landmarks. Results at session 10 cannot be compared directly with session 1 as if the sample were unchanged.

## Main findings

### Session 1

No feature provides meaningful separation. SPY return from execution open has an AUC of 0.485; breadth, volume, volatility change, and relative QQQ performance are also weak.

### Session 3

SPY return from execution open is directionally stronger before monthly overrides:
- Median override return: +1.38%.
- Median reversal return: +0.32%.
- AUC: 0.675.
- Exact two-sided p-value: 0.179.

Net-volume share also shows a modest directional difference (AUC 0.627, p=0.336). Neither is statistically persuasive.

### Session 5

The sample is 9 overrides versus 8 reversals. SPY return has:
- Median override return: +3.03%.
- Median reversal return: +1.61%.
- AUC: 0.611.
- Exact two-sided p-value: 0.481.

Five-session breadth and net-volume share show only weak separation. No feature is convincing.

### Session 10

Only 15 events remain unresolved: 9 overrides and 6 reversals. SPY return from execution open shows:
- Median override return: +4.50%.
- Median reversal return: +1.99%.
- AUC: 0.815.
- Exact two-sided p-value: 0.0496.

Five-session net-advancer breadth and net-volume share each have AUC 0.778 and p=0.088. QQQ-minus-SPY relative return has AUC 0.704 and p=0.224.

The session-10 SPY return result is the most interesting observation in this test, but it is not a reliable discovery:
1. It is based on only 9 versus 6 events.
2. It is one nominally significant result among 28 feature/horizon comparisons.
3. The event sample is clustered by market episode.
4. The landmark group excludes early reversals, so it describes a selected group of surviving early entries.
5. No out-of-sample or portfolio-level confirmation has been performed.

The correct interpretation is that **by session 10, the surviving early-entry cases may already have separated through realized price performance**. That is not evidence that an extra filter adds value beyond the existing model; it may simply restate the price path that has already occurred.

## Research conclusion

The data support a timing observation, not a new rule:
- Failed early entries are usually resolved quickly.
- The first session itself provides little additional discrimination.
- By sessions 3–5, some separation appears, but it is weak and uncertain.
- By session 10, the small survivor group shows stronger price-performance separation, but the result is vulnerable to multiple testing and selection effects.

A filter requiring ten sessions of confirmation would also delay successful early reentries, potentially missing part of the rebound. The current study does not quantify the portfolio cost/benefit of such a delay.

**Stop the current sequential-feature screen here.** Do not turn the session-10 result into a threshold or rule. A legitimate next step, if this question is revisited, would be a pre-registered single hypothesis and a fully paired portfolio replay that measures both avoided reversals and delayed successful entries on identical dates. That would require a fresh, explicitly authorized challenger definition before any portfolio testing.

## Governance

- Settled Candidate A remains frozen.
- Settled Candidate B remains frozen.
- No new sequential confirmation rule is adopted.
- No change to live allocation or execution.
- No portfolio challenger was run.

## Reproducibility

- Workflow: [52620208680](https://github.com/kschuyler64-web/sp500-data/actions/runs/52620208680)
- Artifact: `candidate-a-sequential-early-entry-diagnostic`, ID `18186366870`, retained through 2027-03-29.
- Script: [run_sequential_early_entry_diagnostic.py](https://github.com/kschuyler64-web/sp500-data/blob/research/ai-discretionary-candidate-c-charter-2026-12-29/research/ai_discretionary_candidate_c/run_sequential_early_entry_diagnostic.py)
- Workflow: [sequential-early-entry-diagnostic.yml](https://github.com/kschuyler64-web/sp500-data/blob/research/ai-discretionary-candidate-c-charter-2026-12-29/.github/workflows/sequential-early-entry-diagnostic.yml)
