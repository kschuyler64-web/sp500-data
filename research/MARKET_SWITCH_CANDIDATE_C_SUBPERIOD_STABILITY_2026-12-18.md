# Market Switch Candidate C Subperiod Stability Check — 2026-12-18

## Purpose

Check whether the independently verified month-end SPY/XLP signal with a 75% IEF / 25% XLP defensive sleeve is consistently competitive across distinct market eras. This is a descriptive subperiod analysis, not a true out-of-sample test: Candidate C was discovered after reviewing the full historical sample, so the later period cannot be treated as untouched validation data.

## Subperiod results

Returns are calculated from the first and last recorded daily NAV within each period. CAGR uses elapsed calendar days. Maximum drawdown is measured within the stated period.

| Period | Candidate C CAGR | Candidate C max DD | Candidate A CAGR | Candidate A max DD | Candidate B CAGR | Candidate B max DD |
|---|---:|---:|---:|---:|---:|---:|
| 2007–2016 | 7.56% | -17.05% | 8.94% | -17.32% | 9.96% | -16.09% |
| 2017–2026 | 15.53% | -19.48% | 13.22% | -15.53% | 13.81% | -19.23% |
| 2007–2012 | 5.80% | -17.05% | 8.93% | -17.32% | 9.72% | -16.09% |
| 2013–2019 | 12.37% | -19.30% | 9.98% | -11.91% | 10.54% | -13.94% |
| 2020–2026 | 15.18% | -19.48% | 13.59% | -15.53% | 14.55% | -19.23% |

The 2007–2016 period is a weak era for Candidate C: its CAGR trails Candidate B by 2.40 percentage points and Candidate A by 1.38 points. In 2017–2026, Candidate C leads both controls by 1.72 and 2.31 percentage points, respectively, but its drawdown remains worse than Candidate A and marginally worse than Candidate B.

The performance leadership is therefore regime-dependent rather than uniform. Candidate C's overall Sharpe advantage is not evidence that it consistently dominates. The 2013–2019 subperiod has a relatively deep Candidate C drawdown (-19.30%) compared with A (-11.91%) and B (-13.94%), reinforcing that the relative-strength allocation can lag when leadership shifts quickly.

## Decision

Keep Candidate C as a research challenger only. Do not promote it or alter frozen Candidate A/B. The SMA50 guard test failed and should remain closed. The next meaningful validation is a prospective/paper-tracked period or a rigorously pre-specified chronological holdout using a frozen rule and no further parameter selection. Preserve the unguarded Candidate C rule exactly as tested.

## Source and reproducibility

- Source artifact: workflow run 50377452971, artifact 17263635244.
- Candidate C daily ledger: `market_switch_explicit_cashflow_run/monthly_defensive_blend_75_25/daily_portfolio_ledger.csv`.
- Candidate A/B daily ledger: `independent_audit_engine_run1/daily_portfolio_ledger.csv`.
- All paths use the same 5,019-session window and explicit distribution accounting.
