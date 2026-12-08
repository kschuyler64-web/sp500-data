# Theory 6 — Weekly SPY MACD Histogram Zero-Cross Event Study

**Date:** 2026-12-08  
**Status: EXCLUDED as an automatic exit/reentry signal.** Leading Candidate A remains frozen.

## Question and definition

Test whether weekly SPY MACD histogram deterioration or zero-crossings precede Candidate A defensive exits, and whether bullish zero-crossings precede risk-on reentries.

- Weekly SPY adjusted close, using the actual last SPY trading session of each W-FRI week.
- MACD line = EMA(12) minus EMA(26).
- Signal line = EMA(9) of MACD line.
- Histogram = MACD line minus signal line.
- Bearish zero-cross: prior completed weekly histogram >=0 and current histogram <0.
- Bullish zero-cross: prior completed weekly histogram <=0 and current histogram >0.
- 12,26,9 was the earlier backtester default/reference, not an explicitly adopted user rule; it is labeled as the standard diagnostic setting.
- For Candidate A signal month M, MACD features were measured at the latest completed weekly observation on or before prior completed month-end M-1.

## Data

- Current canonical prices Parquet SHA-256: `2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`.
- 5,012 common XNYS sessions 2007-01-03–2026-12-03; SPY, XLU, QQQ, IEF, XLP passed exact calendar checks.
- Candidate A event sample: 14 exits, 15 entries, 124 continuing-risk-on controls, 75 continuing-defensive controls.

## Event-study results

| Feature | Transition | Event median | Control median | AUC | Unadjusted p |
|---|---|---:|---:|---:|---:|
| Weekly MACD histogram level | Exit | -0.217 | +0.160 | 0.584 | 0.154 |
| Weekly MACD histogram level | Entry | -0.035 | -0.176 | 0.479 | 0.603 |
| Histogram 2-week change | Exit | -0.026 | -0.025 | 0.468 | 0.655 |
| Histogram 2-week change | Entry | +0.123 | -0.021 | 0.504 | 0.483 |

Zero-crossings and zero-line states:

| Signal | Event observations | Control observations | Precision | Recall | False-positive rate | Unadjusted Fisher p |
|---|---:|---:|---:|---:|---:|---:|
| Bearish zero-cross (exit) | 0/14 | 5/124 | 0.0% | 0.0% | 4.03% | 1.000 |
| Bullish zero-cross (entry) | 1/15 | 2/75 | 33.3% | 6.7% | 2.67% | 0.425 |
| Histogram below zero (exit diagnostic) | 8/14 | 51/124 | 13.6% | 57.1% | 41.1% | 0.194 |
| Histogram above zero (entry diagnostic) | 7/15 | 36/75 | 16.3% | 46.7% | 48.0% | 0.646 |

The histogram level had a modest exit-side AUC of 0.584, but its p-value was 0.154. The two-week change and zero-crossing events were weak. A bearish zero-cross at the prior month-end did not occur before any of the 14 exits.

None of the eight comparisons approaches the conservative Bonferroni threshold of 0.00625. Event counts are small and p-values are unadjusted.

## Decision

**Exclude the weekly MACD histogram zero-cross as an automatic exit/reentry signal in this tested form.** The bearish zero-cross failed to precede any Candidate A exit, and the continuous histogram measures did not reliably distinguish transitions from controls. The below-zero state had a high false-positive rate.

No portfolio overlay was run, no MACD parameter variants were tested, and no new threshold or persistence rule was invented. Candidate A remains unchanged.

## Reproducibility

- Script: `research/weekly_macd_histogram_event_study.py`; commit `bac767cf4a99a8ad728dc181aded4c04bb202af9`.
- Workflow: `.github/workflows/weekly-macd-histogram-event-study.yml`; commit `a72c9eca9096ccf1dc6bb55b8977f2b734fb0b70`.
- Successful run: `48110827617`.
- Artifact: `16191420223`; ZIP SHA-256 `512cbeee3a457890bcb053bf1d65e7949a94eeef2e7949be6b0a91afc2131ea9`; 79,187 bytes; expires 2027-03-08.
- Artifact includes weekly MACD line, signal line and histogram, event study metrics/events, monthly features, methodology, input hash, and output hashes.
- Full artifact and key outputs are preserved in ChatGPT Library under `/Investment_Research/`.
