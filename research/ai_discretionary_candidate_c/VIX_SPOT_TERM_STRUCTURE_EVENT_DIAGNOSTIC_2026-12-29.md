# Cboe VIX Spot Term-Structure Event Diagnostic — 2026-12-29

## Decision

**Do not advance the VIX/VIX3M spot term-structure measure as an overlay or portfolio challenger for Settled Candidate A or B.** The predeclared direction was not supported. The two tested features were directionally opposite the hypothesis and did not show statistically persuasive separation between early-entry reversals and monthly risk-on overrides.

No A/B rules or allocations were changed. No portfolio backtest was run.

## Hypothesis

When Candidate A makes an early-entry move from its defensive state, a stressed short-versus-medium-term implied-volatility curve may indicate that the rebound is fragile. Specifically, a higher VIX/VIX3M ratio and more recent backwardation days were hypothesized to be more common before early-entry reversals than before monthly risk-on overrides.

Cboe describes VIX as a 30-day expected-volatility measure and offers VIX3M as a three-month point on the S&P 500 implied-volatility term structure. The ratio is a **spot implied-volatility term-structure proxy**, not the VIX futures curve. See [Cboe's term-structure explanation](https://www.cboe.com/tradable_products/vix/term_structure) and [Cboe's VIX FAQ](https://www.cboe.com/tradable_products/vix/faqs).

## Data and timing

- Primary source: Cboe's official daily index CSVs:
  - [VIX history](https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv)
  - [VIX3M history](https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX3M_History.csv)
- Retrieved: 2026-12-29 UTC.
- SHA-256:
  - VIX: `2dfe605e2de0dcf87bd09c8e5dcb418b1a4e4d64b906b58c31de2f4e204661a3`
  - VIX3M: `51942d539a009b290378309b074e7bb654d5b4e57d9728ba46303dd765ff280d`
- VIX file begins 1990-01-02; VIX3M file begins **2009-09-18**. Common coverage: 4,345 sessions, 2009-09-18 through 2026-12-28.
- The VIX3M file's actual first date controls; no pre-inception values are backfilled.
- Predictors use the same completed signal-date close as the Candidate A event. The corresponding allocation action would occur at the next eligible session, so the close is not used before it is observable.
- Data were validated for parseable dates, unique dates, positive closes, and common-date alignment. The raw files, daily joined panel, event rows, and manifest/checksums are retained in workflow artifact `18185493804` through 2027-03-29.

This is a dated download of Cboe's official history, not a vendor-vintage archive. The study does not claim a full revision-history audit of past index closes.

## Event construction

The canonical A/B event ledger from workflow run [52577815202](https://github.com/kschuyler64-web/sp500-data/actions/runs/52577815202) was used without modifying the settled models.

For each Candidate A `early_entry` event with a same-day VIX and VIX3M close, the outcome was the first subsequent A state event:
- `early_exit` = early-entry reversal;
- `monthly_risk_on_override` = monthly regime signal overrides the early-entry state before a reversal.

The usable event sample contains **23 signals** from 2010-09-09 through 2026-04-13:
- 16 reversals;
- 7 monthly overrides.

Events are clustered in a small number of market episodes; they are not 23 independent market experiments. The test is event-only and descriptive, not a causal or portfolio test.

## Predeclared features and results

1. **VIX/VIX3M ratio at the signal close.** Larger values were hypothesized to be associated with reversal.
2. **Number of backwardation closes in the prior five sessions (including signal date).** A day is backwardated when VIX exceeds VIX3M; larger counts were hypothesized to be associated with reversal.

| Feature | Reversal median (n=16) | Override median (n=7) | Directional AUC | Exact two-sided p |
|---|---:|---:|---:|---:|
| VIX/VIX3M ratio | 0.9252 | 0.9328 | 0.411 | 0.535 |
| Backwardation days in prior 5 sessions | 0 | 1 | 0.313 | 0.175 |

AUC is oriented so that values above 0.5 support the stated hypothesis (higher stress before reversal). Both AUCs are below 0.5: the observed direction is opposite the hypothesis. Neither test is statistically persuasive.

### Era stability

| Era | Feature | Reversals | Overrides | AUC |
|---|---|---:|---:|---:|
| 2010–2019 | VIX/VIX3M ratio | 5 | 4 | 0.550 |
| 2010–2019 | Backwardation days, 5 sessions | 5 | 4 | 0.575 |
| 2020–2021 | VIX/VIX3M ratio | 1 | 1 | 0.000 |
| 2020–2021 | Backwardation days, 5 sessions | 1 | 1 | 0.000 |
| 2022–2026 | VIX/VIX3M ratio | 10 | 2 | 0.450 |
| 2022–2026 | Backwardation days, 5 sessions | 10 | 2 | 0.125 |

The 2020–2021 cell is uninformative at one event per outcome. The other eras do not show stable predictive separation. The 2022–2026 results point in the opposite direction.

## Interpretation and stop decision

The spot volatility curve does not distinguish failed early entries from early entries that are eventually superseded by a monthly risk-on signal in this sample. Backwardation was not more prevalent before reversals; it was more prevalent before monthly overrides. That is not evidence that backwardation is a useful signal to delay reentry.

The event sample is small and clustered, but the evidence is sufficiently unpromising to stop this specific hypothesis rather than optimize thresholds, extend feature menus, or run a portfolio challenger. A future reopening would require a materially larger independent sample or a genuinely different source of information—not threshold tuning on these same 23 events.

## Governance

- Settled Candidate A and Candidate B remain frozen and unchanged.
- No VIX/VIX3M overlay is adopted.
- No portfolio challenger was run.
- This finding does not imply that volatility information is generally useless; it rejects this narrowly specified VIX/VIX3M early-entry discrimination hypothesis on the available sample.

## Reproducibility

- Workflow run: [52618271464](https://github.com/kschuyler64-web/sp500-data/actions/runs/52618271464)
- Artifact: `vix-spot-term-structure-event-diagnostic`, ID `18185493804`
- Script: [run_vix_term_structure_diagnostic.py](https://github.com/kschuyler64-web/sp500-data/blob/research/ai-discretionary-candidate-c-charter-2026-12-29/research/ai_discretionary_candidate_c/run_vix_term_structure_diagnostic.py)
- Workflow: [vix-term-structure-diagnostic.yml](https://github.com/kschuyler64-web/sp500-data/blob/research/ai-discretionary-candidate-c-charter-2026-12-29/.github/workflows/vix-term-structure-diagnostic.yml)
