# NFCI Credit Subindex Early-Entry Gate Screen — 2026-12-15

**Status: CALCULATED preliminary screen; rejected.** Candidate A and Candidate B remain unchanged.

## Hypothesis

The broad NFCI composite can hide a more useful credit-specific warning. Test whether requiring the Chicago Fed NFCI Credit Subindex to be below zero before permitting a new 4% rebound / 1% buffered reversal early-entry sleeve improves the current client-ready models.

The gate affects only new early-entry signals. It cannot force exits, change the monthly allocation, or override monthly risk-on signals. All other rules, execution conventions, and costs are unchanged.

## Data and release timing

- Price snapshot SHA-256: `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`.
- Price period: 2007-01-03 through 2026-12-14; 5,019 common XNYS sessions.
- Macro series: FRED `NFCICREDIT`, SHA-256 `f628fb143749319264866dcb50dfce9e4304b65226ca2eeb9c4334df28f61b86`.
- Latest available reading: **+0.007** for the week ending 2026-12-04, released 2026-12-09 and treated as available 2026-12-10.
- The Chicago Fed states that positive values in an individual subindex indicate that the corresponding aspect of financial conditions is tighter than average. The credit subindex is built from credit-condition measures.
- Availability mapping uses observation date + 6 calendar days as a conservative release lag. Current-history data can be revised; this is not a point-in-time ALFRED vintage reconstruction.

## Results

| Model | Version | Ending value | CAGR | Max drawdown | Annualized volatility | Sharpe (rf=0) |
|---|---|---:|---:|---:|---:|---:|
| A | Existing 4%/1% control | $991,082.56 | 12.1869% | -17.3093% | 12.4095% | 0.9933 |
| A | Credit-subindex gate | $837,282.71 | 11.2424% | -17.3093% | 12.0003% | 0.9524 |
| B | Existing 4%/1% control | $1,141,508.05 | 12.9846% | -19.2467% | 14.2951% | 0.9296 |
| B | Credit-subindex gate | $965,907.00 | 12.0423% | -19.2330% | 13.9409% | 0.8894 |

### Incremental effect

- Candidate A ending wealth fell **$153,799.85 (-15.52%)**; CAGR fell 0.9445 percentage points. Maximum drawdown was unchanged.
- Candidate B ending wealth fell **$175,601.04 (-15.38%)**; CAGR fell 0.9423 percentage points. Maximum drawdown improved by only 0.0137 percentage points.
- Early entries fell from 36 to 13; buffered reversal exits fell from 27 to 8. The rule vetoed 516 qualifying entry-signal days.
- Volatility fell modestly, but Sharpe deteriorated in both models.

## Disposition

**Reject the NFCI credit-subindex-below-zero gate.** It was too restrictive: it blocked too many useful reentries, sacrificed approximately 0.94 percentage points of CAGR, and did not meaningfully improve maximum drawdown. Do not optimize this threshold or adopt the rule.

The result does not prove that credit conditions are irrelevant. It rejects this specific level-based early-entry gate.

## Reproducibility and limitations

- Script: `research/nfci_credit_subindex_early_entry_gate_screen.py`
- Workflow: `.github/workflows/nfci-credit-subindex-early-entry-gate-screen.yml`
- Successful workflow run: `49557923181`
- Workflow URL: https://github.com/kschuyler64-web/sp500-data/actions/runs/49557923181
- Artifact ID: `16886333448`
- Artifact SHA-256 digest: `be2146ab3d3a9e014056b185d02256c7b6de7b0d1c335633b3f75e51be347988`
- Code/workflow commit: `dd9bf7c6630efa7e2031c016a0342cb3d09a6c92`
- This is a matched adjusted-open / adjusted-close screening proxy, not the prior explicit-cashflow audit. Absolute return figures are not replacements for the prior 4%/1% benchmark results.
