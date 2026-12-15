# Weekly SPY MACD Early-Entry Gate Screen — 2026-12-15

**Status: CALCULATED preliminary screen; rejected.** Candidate A and Candidate B remain unchanged.

## Hypothesis

A 4% rebound from the running SPY low plus declining 20-session realized volatility may still produce premature reentries. Test whether a completed-week SPY MACD histogram above zero provides a useful momentum confirmation.

The gate applies only to new early-entry signals. It cannot force exits, change monthly allocations, or override monthly risk-on signals.

## Rule definition

- Weekly SPY close series; 12-week EMA minus 26-week EMA; subtract the 9-week EMA signal line.
- Require the latest completed weekly MACD histogram to be strictly above zero at the daily signal close.
- For a daily signal before the current week's last trading session, use the prior completed week. For a Friday close (or a holiday-shortened week's last session), use that completed weekly observation.
- All existing Candidate A/B monthly rules, 4%/1% early-entry rules, volatility gate, next-session execution, and 5-bps-per-side costs remain unchanged.

## Results

| Model | Version | Ending value | CAGR | Max drawdown | Annualized volatility | Sharpe (rf=0) |
|---|---|---:|---:|---:|---:|---:|
| A | Existing 4%/1% control | $991,082.56 | 12.1869% | -17.3093% | 12.4095% | 0.9933 |
| A | Weekly MACD gate | $809,314.97 | 11.0531% | -17.4227% | 12.1266% | 0.9297 |
| B | Existing 4%/1% control | $1,141,508.05 | 12.9846% | -19.2467% | 14.2951% | 0.9296 |
| B | Weekly MACD gate | $932,223.72 | 11.8431% | -21.0205% | 14.0498% | 0.8709 |

- Candidate A ending wealth fell **$181,767.59 (-18.34%)**; CAGR fell 1.1339 percentage points; maximum drawdown worsened by 0.1134 percentage points.
- Candidate B ending wealth fell **$209,284.33 (-18.33%)**; CAGR fell 1.1415 percentage points; maximum drawdown worsened by 1.7738 percentage points.
- Early entries fell from 36 to 27; buffered reversals fell from 27 to 19. The MACD gate vetoed 263 qualifying entry-signal days.
- Volatility declined slightly, but Sharpe deteriorated in both models.

## Disposition

**Reject weekly MACD histogram > 0 as an early-entry gate.** It confirms momentum too late for this model's early-entry objective and materially sacrifices recovery participation. Do not tune the MACD parameters or histogram threshold.

## Reproducibility and limitations

- Script: `research/weekly_macd_early_entry_gate_screen.py`
- Workflow: `.github/workflows/weekly-macd-early-entry-gate-screen.yml`
- Successful workflow run: `49558630178`
- Workflow URL: https://github.com/kschuyler64-web/sp500-data/actions/runs/49558630178
- Artifact ID: `16887168353`
- Artifact SHA-256 digest: `45d2b880d2d810dae5d8b66bbc1024d02999aa977d099914e09ca1d53c861df6`
- Code/workflow commit: `fb75de2acf10cb4c1ff8f28fe32b7a99c85a70c9`
- Price snapshot SHA-256: `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`.
- The test uses adjusted-open / adjusted-close proxy accounting, not the previous explicit-cashflow audit engine. Absolute results do not replace the established 4%/1% benchmarks.
