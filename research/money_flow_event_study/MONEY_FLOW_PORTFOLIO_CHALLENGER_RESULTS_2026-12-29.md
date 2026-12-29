# Money-Flow Research Results — Settled Candidates A and B

**Research date:** December 29, 2026  
**Status:** Event-centered indicator testing and the first bounded portfolio-challenger round completed.  
**Controlling models:** Settled Candidate A and Settled Candidate B remain unchanged.

## Executive conclusion

The money-flow indicators contain useful event-level information, but the tested overlays did not produce a robust improvement in the full Candidate A or Candidate B portfolios.

Several indicators distinguished candidate event dates from matched controls and showed positive forward incremental-return spreads. However, when converted into live daily rules and tested across the full common period, those apparent advantages generally disappeared, caused earlier false entries/exits, increased turnover, worsened drawdown or reduced Sharpe.

**No money-flow overlay is accepted for either settled candidate.** The evidence meets the project's stop condition for this indicator family: further threshold combinations using these same indicators are not justified unless a genuinely new independent hypothesis or data source is introduced.

## Event inventory and data

The final event ledger contains 338 model-labelled rows and 121 distinct signal dates. It preserves the common A/B state-machine events separately by model and distinguishes exposure changes from Candidate B's QQQ instrument switches.

| Decision event | Count |
|---|---:|
| Shared early-entry executions | 36 |
| Shared early-entry reversal executions | 27 |
| Monthly defensive transitions | 21 |
| Monthly risk-on transitions | 22 |
| Monthly risk-on overrides (diagnostic records) | 9 |
| Candidate B direct QQQ entries at monthly risk-on | 10 |
| Candidate B QQQ leadership entries during risk-on | 8 |
| Candidate B QQQ leadership exits during risk-on | 7 |

The direct Candidate B QQQ entry is recorded separately when the monthly base regime turns risk-on and QQQ already has the RSI leadership advantage. It is not double-counted as an ordinary within-risk-on QQQ leadership switch.

Final input coverage:
- 6,190,187 OHLCV rows across 1,050 tickers.
- 1,806 point-in-time membership intervals.
- 8,072 constituent-breadth dates; median 479 member rows per date.
- 100% valid-return coverage among the constituent rows present on those dates.
- Price data through December 28, 2026.

The custom TRIN measure is an **S&P 500 constituent-based TRIN proxy**, not the official exchange-wide NYSE TRIN series. No reliable long-history exchange-wide TRIN series was available in this dataset.

## Indicator testing completed

The study tested 148 isolated feature variants across:
- Point-in-time constituent advancing/declining volume, up/down volume, net-volume share, cumulative net-volume flow, 5/10-session smoothing, changes, rolling ranks and 20/60-session divergences.
- SPY CMF, MFI, OBV and accumulation/distribution measures, including changes, persistence and divergence.
- Relative QQQ-versus-SPY CMF, MFI, OBV and related spreads.
- The constituent-based TRIN proxy at 5/10-session horizons, levels, changes and ranks.

The work included 78 state-matched confirmation-pair comparisons, 57 persistence/lead-time pair tests, and 57 additional 60-session pair tests. Predictor windows stopped at D-1; D close was reported separately. No post-signal values were used as predictors.

## Event-centered forward-return findings

The table below shows selected results from the *latest three-session persistent run* in the 60-session pre-event window. Returns are the 20-session incremental allocation spread after the frozen 5 bps per traded side cost assumption. Controls are state-matched non-event observations, with controls equally weighted within each event.

| Candidate event | Flow signal | Median lead | Event spread | Control spread | Event-control lift | Event / control observations |
|---|---|---:|---:|---:|---:|---:|
| A/B early-entry reversal | TRIN proxy 5-session change rising | 5 sessions | +0.5% | -0.9% | +1.4 pp | 27 / 27 |
| A monthly risk-on | TRIN proxy 10-session level below 1 | 12 sessions | +1.5% | -0.1% | +1.6 pp | 19 / 19 |
| A monthly risk-on | Up/down volume plus positive SPY OBV slope | 1 session | +1.4% | -1.2% | +2.6 pp | 20 / 19 |
| A early entry | Up/down volume ratio above 1 | 1 session | +0.4% | -3.1% | +3.5 pp | 36 / 23 |
| B direct QQQ entry | TRIN proxy 5-session level below 1 | 6.5 sessions | +2.4% | -3.2% | +5.6 pp | 10 / 8 |
| B direct QQQ entry | Positive constituent net-volume share | 1 session | +1.9% | -2.7% | +4.6 pp | 10 / 8 |
| B direct QQQ entry | QQQ-relative CMF and MFI both positive | 6 sessions | +2.7% | -2.5% | +5.2 pp | 10 / 8 |
| B direct QQQ entry | TRIN below 1 plus QQQ-relative CMF/MFI | 20.5 sessions | +3.1% | -3.7% | +6.8 pp | 8 / 8 |

These are **event-study spreads, not improvements in portfolio CAGR**. The 20-session measurement window extends beyond the candidate's original allocation-change date. It therefore measures whether a flow signal identifies a favorable subsequent period; it does not equal the incremental benefit of moving the portfolio earlier. That required the separate portfolio simulation below.

The QQQ leadership-exit tests did not establish a dependable early-exit signal: QQQ-relative CMF/MFI alone had no positive 20-session lift, and the TRIN-change plus relative-MFI pair showed only a small, inconsistent advantage.

## Full-period portfolio challenger tests

The portfolio engine reconstructed the settled daily states from the recovered daily state context and used adjusted open/close prices from **January 3, 2007 through December 28, 2026** (5,028 sessions). Overnight returns use the previous allocation; intraday returns use the next-session-open allocation. All candidate and challenger trades use 5 bps per traded side.

The tests included:
- Delaying the existing early-entry sleeve until the up/down-volume confirmation.
- Early reversal exit on persistent TRIN deterioration, both with and without a symmetric TRIN-improvement re-entry.
- Pre-month-end early SPY entry using TRIN or the up/down-volume/OBV pair.
- Pre-month-end early QQQ entry using TRIN, net-volume, QQQ-relative CMF/MFI, and the TRIN-plus-relative-flow confirmation pair.
- Limited combinations of the early-entry delay and TRIN exit.

### Portfolio results

| Variant | Ending value | CAGR | Max DD | Sharpe | Turnover | Costs |
|---|---:|---:|---:|---:|---:|---:|
| Candidate A baseline | $1,066,361 | 12.59% | -17.31% | 1.018 | 116x | 580 bps |
| A early-entry flow delay | $1,068,935 | 12.61% | -17.31% | 1.020 | 114x | 570 bps |
| A TRIN early exit | $857,157 | 11.37% | -17.31% | 0.952 | 134x | 670 bps |
| A TRIN exit and re-entry | $889,025 | 11.57% | -17.31% | 0.958 | 246x | 1,230 bps |
| A early-entry delay + TRIN exit | $872,290 | 11.47% | -17.31% | 0.959 | 132x | 660 bps |
| A monthly early SPY via TRIN10 | $1,101,172 | 12.78% | -19.80% | 0.948 | 174x | 870 bps |
| A monthly early SPY via up/down + OBV | $858,776 | 11.38% | -31.40% | 0.869 | 212x | 1,060 bps |
| A TRIN exit + monthly TRIN10 | $884,253 | 11.54% | -19.55% | 0.884 | 194x | 970 bps |
| Candidate B baseline | $1,228,360 | 13.40% | -19.01% | 0.952 | 148x | 740 bps |
| B early-entry flow delay | $1,231,325 | 13.41% | -20.09% | 0.953 | 146x | 730 bps |
| B TRIN early exit | $990,342 | 12.18% | -18.66% | 0.891 | 160x | 800 bps |
| B TRIN exit and re-entry | $1,025,622 | 12.38% | -20.82% | 0.897 | 275x | 1,375 bps |
| B early-entry delay + TRIN exit | $1,007,828 | 12.28% | -18.52% | 0.897 | 158x | 790 bps |
| B monthly early QQQ via TRIN5 | $1,045,100 | 12.48% | -24.94% | 0.849 | 209x | 1,045 bps |
| B monthly early QQQ via net-volume | $1,249,694 | 13.49% | -19.01% | 0.932 | 221x | 1,105 bps |
| B monthly early QQQ via relative CMF/MFI | $1,210,894 | 13.31% | -19.01% | 0.902 | 219x | 1,095 bps |
| B monthly early QQQ via TRIN + relative CMF/MFI | $1,132,556 | 12.94% | -22.45% | 0.843 | 195x | 975 bps |
| Buy-and-hold SPY | $747,087 | 10.60% | -55.20% | 0.613 | 0x | 0 bps |
| Buy-and-hold QQQ | $1,828,058 | 15.68% | -53.41% | 0.763 | 0x | 0 bps |

### Interpretation

1. **Early-entry volume confirmation was effectively neutral.** A gained only 0.02 percentage points of CAGR, with unchanged drawdown and a negligible Sharpe change. B's drawdown worsened.
2. **TRIN early exit did not work as a portfolio rule.** It reduced CAGR substantially and did not improve A's drawdown. Adding a symmetric TRIN-based re-entry increased turnover sharply and still failed to recover the lost performance.
3. **Early monthly SPY entry was not risk-adjusted improvement.** The TRIN10 version raised A's CAGR by about 0.19 percentage points, but worsened maximum drawdown by about 2.5 points and lowered Sharpe.
4. **Early monthly QQQ entry was not robust.** The net-volume version raised B's CAGR by about 0.09 points, but lowered Sharpe and increased turnover from 148x to 221x. The TRIN, relative-CMF/MFI, and combined-pair versions all weakened the portfolio.
5. **The strongest event-study pairs did not survive full-portfolio testing.** This is the decisive result: predictive separation around selected events did not translate into a repeatable portfolio-level advantage.

## Baseline comparison caveat

The recovered common-data challenger engine produces baseline results of $1,066,361 / 12.59% CAGR / -17.31% max drawdown for A and $1,228,360 / 13.40% / -19.01% for B. These are close to, but do not exactly reproduce, the December 10 reported settled-candidate figures in the control register ($1,005,837 / 12.29% / -17.32% for A and $1,158,628 / 13.09% / -19.24% for B).

This exercise is **not** a replacement audit of the December 10 performance figures. All challenger comparisons use the same recovered daily state context, prices, execution convention and cost assumptions within this run. The controlling settled-candidate register remains authoritative for the reported figures.

## Final disposition

- No money-flow overlay is accepted.
- No settled rule, allocation, or candidate performance figure is changed.
- The event-level findings are retained as research observations, not as adopted trading rules.
- The money-flow indicator family has reached the predefined stop condition: no isolated indicator or limited confirmation pair produced a robust improvement in full-portfolio risk-adjusted performance.

Further testing of these same indicators with additional thresholds or combinations would be overfitting risk rather than a justified next step. Reopen this line only if a genuinely new independent indicator/data source or materially different hypothesis is introduced.

## Reproducibility

- Event feature extraction: research/money_flow_event_study/run_event_centered_money_flow_study.py
- Isolated and confirmation tests: research/money_flow_event_study/test_isolated_and_confirmation_indicators.py
- State-matched controls: research/money_flow_event_study/build_event_state_matched_controls.py
- Persistence/lead-time tests: research/money_flow_event_study/test_money_flow_lead_times.py
- 60-session sensitivity: research/money_flow_event_study/test_60_session_lead_times.py
- Forward-return tests: research/money_flow_event_study/event_forward_return_tests.py
- Portfolio challengers: research/money_flow_event_study/run_portfolio_challengers.py
- Permanent portfolio metrics: research/money_flow_event_study/MONEY_FLOW_PORTFOLIO_CHALLENGER_METRICS_2026-12-29.csv
- Permanent 20-session forward-return summary: research/money_flow_event_study/MONEY_FLOW_FORWARD_RETURN_SUMMARY_20D_2026-12-29.csv
- Workflow run and output artifact: https://github.com/kschuyler64-web/sp500-data/actions/runs/52577815202
- Branch: research/full-pipeline-validation-2026-12-29

The workflow artifact contains the full event ledger, event trajectories and snapshots, all isolated/pair/persistence results, forward-return details, daily challenger allocations and the portfolio metrics CSV.
