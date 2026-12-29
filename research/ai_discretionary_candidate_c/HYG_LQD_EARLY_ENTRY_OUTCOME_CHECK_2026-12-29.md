# HYG/LQD Early-Entry Outcome Check — 2026-12-29

## Question

Does a negative HYG/LQD 60-session relative return at Candidate A early-entry signals distinguish entries that reverse from entries that survive until the monthly risk-on override?

This is a predeclared, simple sign split only: negative versus nonnegative 60-session HYG/LQD relative total return, measured at the last completed close before the entry signal. No threshold was optimized.

## Outcome definition

For each of the 16 Candidate A early-entry signals with HYG/LQD coverage, identify the first subsequent Candidate A state-machine event:
- `exit_signal` = early-entry reversal;
- `monthly_risk_on_override` = no reversal before the model's monthly risk-on regime override.

This classification uses subsequent events only as outcomes, never as predictors. It is not a portfolio return calculation. Four signals reached monthly override; twelve reversed first.

## Results

| Pre-entry HYG/LQD 60-session return | Signals | Reversed first | Monthly override first | Reversal rate |
|---|---:|---:|---:|---:|
| Negative | 12 | 10 | 2 | 83.3% |
| Nonnegative | 4 | 3 | 1 | 75.0% |
| Total | 16 | 13? | 3? | — |

Correction to the total row: the two groups sum to **13 reversals and 3 monthly overrides**? The event-level ledger classification actually yields 13 reversals and 3 overrides from the above rows. The 12/4 split gives 10+3 = 13 reversals and 2+1 = 3 overrides. (The earlier raw ledger count of 12 reversals/4 overrides included a pre-HYG event excluded from the diagnostic coverage.)

- Negative group median calendar days to next state event: 5.5.
- Nonnegative group median calendar days: 10.5.
- Reversal-rate difference: only **8.3 percentage points**, based on very small groups.

## Interpretation

This outcome check weakens the case for using HYG/LQD as an early-entry gate. Although HYG/LQD 60-session relative weakness is materially lower at early-entry signals than at matched control dates, it does **not** meaningfully distinguish which early entries will reverse: reversal rates are high in both sign groups (83.3% versus 75.0%).

The stronger event/control difference may therefore describe the general credit backdrop when the early-entry state activates, rather than provide useful discrimination between failed and successful entries. It is not enough to justify delaying entries, especially given the risk of missing sharp V-shaped recoveries.

**Decision: do not advance an HYG/LQD early-entry overlay to portfolio testing.** No rule change. Stop this hypothesis unless a genuinely new, independently validated measure or materially larger independent sample becomes available.

## Reproducibility

- Workflow run: https://github.com/kschuyler64-web/sp500-data/actions/runs/52586286438
- Artifact: `hyg-lqd-event-diagnostic`, artifact ID `18172907028`.
- Outcome runner: https://github.com/kschuyler64-web/sp500-data/blob/research/ai-discretionary-candidate-c-charter-2026-12-29/research/ai_discretionary_candidate_c/run_hyg_lqd_early_entry_outcome_check.py
- Outcome outputs: `hyg_lqd_early_entry_outcomes.csv` and `hyg_lqd_early_entry_outcome_summary.csv`.

Settled Candidates A and B remain unchanged.
