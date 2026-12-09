# Market Pattern Walk-Forward Conditional Validation v1

Date: 2026-12-09

## Design

Primary stage: +5 SPY sessions after the first observable close at least 5% below the running all-time high. Primary outcome: a subsequent close more than 1% below the lowest close observed through snapshot, within the next 20 SPY sessions. Fixed descriptive cohorts carried forward unchanged from Conditional Persistence v1: both breadth windows positive, both negative, price follow-through positive, and combined breadth/price variants. No thresholds were fitted.

Expanding chronological evaluation: for each event, only earlier +5 snapshots whose 20-session label had matured by the current snapshot date are eligible. Require at least 8 prior matured events for an unconditional baseline and at least 3 prior members in a cohort before issuing that cohort rate. Each current event is scored against both its cohort historical rate and the unconditional prior-event rate. No same-event leakage. This is a descriptive probability calibration exercise, not a tradable backtest.

Eligible current-event predictions: 28 unique events; 131 event-condition predictions.

## Results

| condition                      |   walkforward_predictions |   mean_prior_events |   mean_prior_cohort_n |   mean_predicted_risk |   observed_failure_rate |   mae_cohort_probability |   mae_unconditional_probability |   mae_improvement_vs_baseline |
|:-------------------------------|--------------------------:|--------------------:|----------------------:|----------------------:|------------------------:|-------------------------:|--------------------------------:|------------------------------:|
| not_breadth_positive_OR_price  |                         6 |              23.167 |                 5.500 |                 1.000 |                   1.000 |                    0.000 |                           0.574 |                         0.574 |
| breadth_positive_AND_price     |                         7 |              26.429 |                 6.000 |                 0.000 |                   0.000 |                    0.000 |                           0.444 |                         0.444 |
| breadth_both_negative          |                         1 |              27.000 |                 3.000 |                 0.667 |                   1.000 |                    0.333 |                           0.593 |                         0.259 |
| not_price_followthrough        |                        12 |              21.000 |                 8.500 |                 0.802 |                   0.750 |                    0.390 |                           0.543 |                         0.153 |
| price_followthrough            |                        15 |              22.733 |                13.000 |                 0.197 |                   0.200 |                    0.332 |                           0.471 |                         0.139 |
| breadth_both_positive          |                        13 |              23.462 |                 9.000 |                 0.209 |                   0.231 |                    0.381 |                           0.479 |                         0.098 |
| not_breadth_both_positive      |                        13 |              21.385 |                13.000 |                 0.580 |                   0.769 |                    0.476 |                           0.553 |                         0.077 |
| breadth_positive_OR_price      |                        21 |              21.619 |                16.000 |                 0.246 |                   0.286 |                    0.407 |                           0.483 |                         0.076 |
| not_breadth_positive_AND_price |                        19 |              20.579 |                16.000 |                 0.548 |                   0.684 |                    0.496 |                           0.541 |                         0.044 |
| not_breadth_both_negative      |                        24 |              22.292 |                19.500 |                 0.387 |                   0.417 |                    0.494 |                           0.499 |                         0.005 |

## Interpretation limits

Small event counts and correlated conditions make this exploratory. The current condition is evaluated against its prior cohort rate; the unconditional rate is the comparator. Absolute error on a single binary outcome is noisy and not a proper standalone validation metric. Multiple condition rows can refer to the same event, so do not treat them as independent. Events are defined retrospectively for outcome grouping, though the threshold and snapshot date are observable. The event set is not a random sample of all market pullbacks. No statistical significance, causal effect, or portfolio value is established.

No BPBCI trigger adopted. No Leading Candidate A, QQQ overlay, or frozen testing protocol changed.