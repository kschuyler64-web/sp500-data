# Cboe SKEW Early-Entry Event Diagnostic — 2026-12-29

## Decision

**Do not advance SKEW as an overlay or portfolio challenger for Settled Candidate A or B.** One 60-session change feature shows a modest directional pattern, but it is not statistically persuasive, is based on a small clustered event sample, and does not establish incremental portfolio value. No threshold search or portfolio backtest was run.

Settled Candidates A and B remain unchanged.

## Hypothesis and interpretation

The Cboe SKEW Index measures the skewness of the 30-day implied-volatility curve of out-of-the-money S&P 500 options. It is not a direct forecast of a correction, a crash probability, or a stand-alone measure of market direction. Source: [Cboe SKEW methodology, section 1.1](https://cdn.cboe.com/resources/general/Cboe_SKEW_Index_Methodology_Proposal_2026.pdf) and [Cboe methodology proposal](https://cdn.cboe.com/api/global/us_indices/daily_prices/SKEW_History.csv).

The narrow hypothesis was that unusually high or rising SKEW at a Candidate A early-entry signal might indicate greater downside-tail pricing and help distinguish an early-entry reversal from a monthly risk-on override.

Four backward-looking features were predeclared:
1. SKEW close on the signal date.
2. Change over 20 sessions.
3. Change over 60 sessions.
4. Trailing 252-session percentile rank (minimum 126 observations).

All features use data available through the completed signal-date close only. No future observations enter the predictors.

## Data and methodology caveat

- Source: Cboe official daily SKEW history CSV: [SKEW_History.csv](https://cdn.cboe.com/api/global/us_indices/daily_prices/SKEW_History.csv).
- Retrieved 2026-12-29.
- SHA-256: `5de905a525f1a460780baa0844fa124ced19b2e7f9d1802d2c653dc79ffdb2a4`.
- History: 9,299 observations, 1990-01-02 through 2026-12-28.
- The event ledger contains 35 Candidate A early-entry signals with same-day SKEW observations, from 2007-03-26 through 2026-04-13.

**Important methodology caveat:** Cboe published a consultation on 2026-10-05 proposing changes to SKEW methodology and a recalculation of history from 2013-01-22. The 2026 proposal says earlier historical levels would not be included under the proposed revised methodology because required inputs are available only from that date. This diagnostic uses the Cboe daily history file as served on 2026-12-29; it does not assume the proposal was finalized or effective. Therefore, comparability of the historical series across methodology regimes is a material limitation. See [Cboe's October 5, 2026 consultation](https://cdn.cboe.com/resources/release_notes/2026/Consultation-Regarding-Proposed-Changes-to-the-Cboe-SKEW-Index-Part-2.pdf) and [the proposal](https://cdn.cboe.com/api/global/us_indices/daily_prices/SKEW_History.csv).

## Event outcomes

For each Candidate A `early_entry` event, the outcome is the first subsequent state event:
- `early_exit`: early-entry reversal;
- `monthly_risk_on_override`: monthly risk-on transition occurs before a reversal.

Of 35 signals:
- 26 were followed by reversal;
- 9 were followed by monthly risk-on override.

These are state-machine events, not 35 independent market episodes. Multiple signals cluster within the same market periods.

## Results

The directional AUC is oriented so that values above 0.5 support the stated hypothesis: higher SKEW values or increases are more common before reversals than before monthly overrides.

| Feature | Reversal median (n=26) | Override median (n=9) | Directional AUC | Exact two-sided p |
|---|---:|---:|---:|---:|
| SKEW level | 119.07 | 125.49 | 0.316 | 0.110 |
| Change, 20 sessions | -0.12 | +0.86 | 0.487 | 0.926 |
| Change, 60 sessions | -0.20 | -5.49 | 0.671 | 0.138 |
| Trailing 252-session percentile | 42.5% | 47.6% | 0.466 | 0.781 |

The level and percentile features do not support the hypothesis; the absolute SKEW level is actually higher before monthly overrides. The 20-session change is indistinguishable from random separation. The 60-session change is the only directionally interesting feature: SKEW had declined more over the prior 60 sessions before monthly overrides than before reversals. However, its exact two-sided p-value is 0.138 and the sample is small. It does not meet the evidentiary bar for advancing.

## Era stability

| Era | Feature | Reversals | Overrides | AUC |
|---|---|---:|---:|---:|
| Pre-2013 | SKEW level | 14 | 3 | 0.286 |
| Pre-2013 | 20-session change | 14 | 3 | 0.452 |
| Pre-2013 | 60-session change | 14 | 3 | 0.595 |
| Pre-2013 | 252-session percentile | 14 | 3 | 0.429 |
| 2013 onward | SKEW level | 12 | 6 | 0.458 |
| 2013 onward | 20-session change | 12 | 6 | 0.514 |
| 2013 onward | 60-session change | 12 | 6 | 0.667 |
| 2013 onward | 252-session percentile | 12 | 6 | 0.417 |

The 60-session change has a similar directional pattern on either side of 2013, but the pre-2013 comparison has only three override events. The post-2013 sample has only six. These are descriptive slices, not independent validation samples. The 2026 methodology consultation adds further reason not to infer stable predictive value from this historical series.

## Conclusion

SKEW's absolute level does not help identify failed early entries in the expected direction. Its 20-session change provides no separation. The 60-session change is a possible descriptive clue, but the evidence is too weak and the sample too small to justify a rule, especially given the methodology-comparability caveat.

**Stop this SKEW overlay hypothesis on current evidence.** Do not optimize thresholds, combine it with VIX, or run a portfolio challenger. Reopen only with a larger independent sample, a verified methodology-consistent historical series, or genuinely new evidence.

## Governance and reproducibility

- No change to Settled Candidate A or B.
- No SKEW overlay adopted.
- No portfolio backtest performed.
- Workflow: [52619497258](https://github.com/kschuyler64-web/sp500-data/actions/runs/52619497258).
- Artifact: `cboe-skew-early-entry-event-diagnostic`, ID `18184768777`, retained through 2027-03-29.
- Script: [run_skew_event_diagnostic.py](https://github.com/kschuyler64-web/sp500-data/blob/research/ai-discretionary-candidate-c-charter-2026-12-29/research/ai_discretionary_candidate_c/run_skew_event_diagnostic.py).
- Workflow: [skew-event-diagnostic.yml](https://github.com/kschuyler64-web/sp500-data/blob/research/ai-discretionary-candidate-c-charter-2026-12-29/.github/workflows/skew-event-diagnostic.yml).
