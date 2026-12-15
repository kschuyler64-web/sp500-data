# Preliminary NFCI Early-Entry Gate Screen — 2026-12-15

**Status: CALCULATED preliminary screen; not adopted.** Candidate A and Candidate B remain unchanged.

## Question

Does the Chicago Fed National Financial Conditions Index (NFCI) improve the existing 4% rebound / 1% buffered reversal early-entry mechanism when added as a gate, without changing monthly allocation rules or the existing volatility gate?

## Frozen models and challenger

- **Candidate A:** completed-month SPY/XLU adjusted-close ratio compared with 10 completed months earlier; positive = 100% SPY, otherwise 75% IEF / 25% XLP.
- **Candidate B:** Candidate A plus 100% QQQ during risk-on months when 14-month monthly Wilder RSI(QQQ) is strictly above RSI(SPY).
- Both include the existing early-entry mechanism: after a 4% rebound from the running SPY low, allocate 50% SPY plus 50% of the saved pre-entry allocation, provided 20-session annualized realized volatility is lower than it was three sessions earlier. Exit the temporary sleeve if raw SPY close falls below 99% of the actual raw entry-session open; restore the saved allocation at the next eligible open. Rearming requires a fresh lower close.
- **NFCI challenger:** identical to the control except a new early-entry signal is permitted only when the latest publicly released NFCI is below zero. NFCI has no exit authority and does not override monthly risk-on signals.
- Signal at completed close; execute next common XNYS open. $100,000 initial capital; 5 bps per traded side.

## Data and release timing

- Price input: pinned upstream `prices.parquet`, SHA-256 `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`.
- ETF rows are Yahoo-source rows for SPY, XLU, QQQ, IEF, and XLP.
- Price period: 2007-01-03 through 2026-12-14; 5,019 common XNYS sessions.
- NFCI input: FRED series `NFCI`, SHA-256 `e359d520835439a1749f3bd0f96bb7ccddd873160011cf5dd541a5ad295ce936`.
- Chicago Fed publishes the weekly index Wednesday at 8:30 a.m. ET for the prior Friday. To avoid look-ahead, the screen treats an observation as available on the following Thursday (observation date + 6 calendar days).
- Latest NFCI observation available in this run: **-0.422**, week ending 2026-12-04, available 2026-12-10.
- This is a latest-history FRED download, not a full ALFRED real-time vintage reconstruction.

## Results

Adjusted-open / adjusted-close preliminary return proxy. All four portfolios use the same dates, price snapshot, execution convention, and 5-bps-per-side cost.

| Model | Version | Ending value | CAGR | Max drawdown | Annualized volatility | Sharpe (rf=0) | Fees |
|---|---|---:|---:|---:|---:|---:|---:|
| A | Existing 4%/1% control | $991,082.56 | 12.1869% | -17.3093% | 12.4095% | 0.9933 | $21,933.94 |
| A | NFCI-gated challenger | $989,290.63 | 12.1767% | -17.3093% | 12.1998% | 1.0075 | $21,255.61 |
| B | Existing 4%/1% control | $1,141,508.05 | 12.9846% | -19.2467% | 14.2951% | 0.9296 | $34,618.02 |
| B | NFCI-gated challenger | $1,140,635.38 | 12.9802% | -19.2467% | 14.1131% | 0.9395 | $33,808.03 |

### Incremental effect of the NFCI gate

- Candidate A: ending wealth lower by **$1,791.93 (-0.18%)**; CAGR lower by 0.0102 percentage points; maximum drawdown unchanged; volatility lower by 0.2096 percentage points; Sharpe higher by 0.0142.
- Candidate B: ending wealth lower by **$872.67 (-0.08%)**; CAGR lower by 0.0043 percentage points; maximum drawdown unchanged; volatility lower by 0.1820 percentage points; Sharpe higher by 0.0099.
- Both candidates had 36 early entries and 27 buffered reversals without the gate, versus 24 early entries and 17 reversals with the gate. The gate recorded 207 qualifying entry-signal days vetoed while NFCI was nonnegative.
- Allocation-state changes fell by 22 in each model; modeled fees fell by $678 for A and $810 for B.
- The worst full-sample drawdown did not improve in either model. Most selected correction-window results were essentially unchanged; the principal difference was the Great Recession recovery-window entry timing.

## Interpretation and disposition

**Do not adopt the NFCI < 0 early-entry gate in this form.** It slightly reduced volatility and marginally improved Sharpe, but it also reduced ending wealth, did not improve maximum drawdown, and produced only a very small risk-adjusted change. The result is not strong enough to justify adding another condition to the client-ready models.

This is a screening decision, not a conclusion that macroeconomic information has no value. A credit-specific financial-conditions measure may contain information that the broad composite obscures; it can be tested as a separate, predeclared challenger.

## Important baseline-comparability caveat

This screening engine uses adjusted-open / adjusted-close proxy accounting. It does **not** reproduce the previously recorded explicit-cashflow 4%/1% results (approximately $1,047,564 / 12.52% CAGR for A and $1,206,693 / 13.32% for B). The within-run control/challenger comparisons are matched and useful for preliminary screening, but these absolute results must not replace the prior explicit-cashflow benchmarks or be treated as audited performance. Since the NFCI gate did not show a compelling incremental improvement, a full reconciliation is not warranted at this stage.

## Reproducibility

- Script: `research/nfci_early_entry_gate_screen.py`
- Workflow: `.github/workflows/nfci-early-entry-gate-screen.yml`
- Successful GitHub Actions run: `49557339803`
- Workflow URL: https://github.com/kschuyler64-web/sp500-data/actions/runs/49557339803
- Artifact ID: `16886287958`
- Artifact SHA-256 digest: `865088566a8061e53095068d293dbf01735cc7543889bbad5e3a78cb3d932126`
- Code commit: `66f8712f1e7e85414c23b9fb5c52d9daae65316c`
- Outputs: `summary.csv`, `daily_equity_and_states.csv`, `state_changes.csv`, `correction_windows.csv`, `monthly_signal_inputs.csv`, `nfci_release_calendar.csv`, `methodology.json`.
