# Money-Flow Research Plan for Settled Candidates A and B
Date: 2026-12-29
Status: Completed 2026-12-29; no strategy changes authorized

## Objective

Test whether money-flow / volume-confirmation information improves the existing Settled Candidate A and Settled Candidate B. The only acceptable use is as a measured overlay or confirmation feature that improves out-of-sample or robust historical results without replacing either settled candidate. Candidate definitions, allocation states, early-entry mechanics, and 5 bps per traded side remain frozen.

## Why this research

Price and breadth describe direction and participation, but volume-weighted measures may help distinguish sustained accumulation from narrow or weakly supported advances. The primary question is whether money-flow information adds predictive or timing value after conditioning on the breadth, price, volatility, and monthly allocation signals already used by A/B.

Do not assume commonly quoted thresholds (CMF > +0.05, MFI > 50, TRIN < 1, or 8:1 up-volume) are universal or optimal. Treat them as candidate hypotheses only.

## Data feasibility and hierarchy

The repository's point-in-time membership intervals and daily OHLCV history should support broad-market volume breadth, subject to validation of historical volume coverage and source quality. Use only constituents actually in the S&P 500 on each date. Never use today's constituent list retrospectively.

Priority:
1. Point-in-time S&P 500 constituent up-volume / down-volume breadth, calculated from constituent daily price changes and share volume.
2. Point-in-time cumulative net volume flow (advancing volume minus declining volume), normalized to avoid scale drift.
3. SPY CMF(20) or CMF(21), MFI(14), and OBV trend/divergence as index-level proxies.
4. Optional TRIN only if consistent historical advancing/declining issue counts and volume can be obtained from a stable, documented source. Do not silently substitute NYSE-wide TRIN for S&P 500 breadth.

Volume is not literally dollar capital flow. Share-volume measures are proxies; ETF creations/redemptions and off-exchange activity are not fully represented. CMF, MFI, OBV, and A/D are price-volume transforms, not direct institutional-flow observations.

## Initial feature definitions

All signals use completed daily bars and become actionable no earlier than the next session. No intraday information.

### A. Broad constituent volume breadth
For each session, using point-in-time constituents with valid prior close and positive, nonmissing volume:
- Advancing volume = sum(volume for constituents whose close-to-close return > 0).
- Declining volume = sum(volume for constituents whose close-to-close return < 0).
- Unchanged volume reported separately.
- Up/down volume ratio = advancing volume / declining volume; undefined if declining volume is zero.
- Net-volume share = (advancing volume - declining volume) / (advancing volume + declining volume), with unchanged volume excluded from denominator.
- Coverage = eligible constituent count / point-in-time constituent count. Suppress or mark signal unavailable below a predeclared coverage threshold; report coverage rather than silently imputing.

Test daily readings and smoothed 5-session and 10-session averages. Do not use extreme single-day thrust thresholds as the only candidate.

### B. Cumulative volume flow
Construct daily net-volume share from A and evaluate:
- 20-session cumulative sum / mean;
- 20-session slope;
- divergence between SPX/SPY price highs and the flow series.
Use normalized flow, not raw cumulative share volume, to limit distortions from changes in constituent count and trading volume over time.

### C. SPY-level indicators
Calculate with raw daily OHLCV on a consistent split-adjusted basis:
- CMF(20) and CMF(21): sum(((2*close - high - low)/(high-low))*volume) / sum(volume), with zero-range bars handled as zero contribution.
- MFI(14): standard typical-price money flow, classifying positive/negative flow by change in typical price; use consistent treatment of equal typical prices.
- OBV: cumulative volume signed by close-to-close direction; evaluate 20-session slope and price/OBV divergence rather than absolute OBV level.
- A/D line: cumulative close-location-value times volume; evaluate normalized 20-session slope.
These measures are correlated. Screen individually first; avoid stacking redundant indicators.

## Hypotheses to test

1. **Accumulation confirmation:** Stronger broad net-volume share or positive CMF during an early-entry rebound may improve the quality of re-entry.
2. **Distribution warning:** Persistent negative broad volume flow while price remains resilient may provide earlier warning before existing breadth/price exit rules trigger.
3. **Divergence:** Price making a new 20- or 60-session high while broad flow or OBV fails to confirm may identify fragile advances.
4. **Persistence over extremes:** A 5- or 10-session persistence measure may be more robust than one-day 8:1/9:1 thrusts or a single CMF threshold.
5. **Incremental information:** Any benefit must remain after conditioning on existing breadth and the settled candidate's signals; otherwise it is redundant.

## Experimental sequence

1. Audit historical OHLCV completeness, constituent membership joins, volume units, split adjustment, zero-volume/placeholder bars, and per-date coverage. Quantify missingness and source transitions.
2. Build a feature-only dataset and verify calculations against hand-calculated sample dates and an independent implementation.
3. Establish baseline Candidate A and B performance on the exact same data, dates, execution convention, cashflow accounting, and 5 bps per traded side.
4. Screen one feature at a time as an early-entry confirmation and separately as a risk-off warning. Do not grant any feature both entry and exit authority in the first pass.
5. Test a small, predeclared set of thresholds and persistence windows. Include continuous percentile/rank versions to avoid dependence on arbitrary universal cutoffs.
6. Evaluate full-period and regime/event attribution, including 2008, 2011, 2015-16, 2018, COVID, 2022, and the most recent sample where data permit. Report missed rebounds and whipsaws, not only aggregate returns.
7. Use chronological development/validation splits and a final untouched holdout where feasible. Adjust for multiple comparisons and reject improvements concentrated in one episode.
8. Only then test a limited combined overlay. A/B remain unchanged unless the user explicitly approves a candidate revision.

## Acceptance criteria

A money-flow overlay is not accepted merely because it reduces volatility or improves one isolated drawdown. It must:
- Improve risk-adjusted performance and/or meaningfully reduce drawdown without materially sacrificing long-run ending wealth versus its own baseline;
- demonstrate repeatability across multiple market regimes;
- add value beyond the existing breadth and price features;
- remain stable across nearby parameter choices;
- have reliable point-in-time data with auditable coverage;
- include exact next-session execution and 5 bps per traded side.

Report ending wealth, CAGR, max drawdown, volatility, Sharpe (rf=0), turnover/transition count, fees, time in each allocation state, and event-level attribution for every candidate overlay.

## CNN overlay disposition

The CNN extreme-fear early-entry assist remains an unresolved exploratory hypothesis, not a priority over money-flow research. Historical CNN scores were revised and point-in-time archive coverage is insufficient for a full 2021-2026 retest. Do not backtest using current revised history as if it were contemporaneously known. A prospective archive may be maintained if it can be done cheaply and independently, but it must not delay the money-flow work or alter A/B.

## Governance

- Settled Candidate A and B are the only strategy baselines.
- Do not substitute older models.
- Do not alter live allocation rules.
- Do not publish or merge production data changes without explicit authorization.
- Preserve raw inputs, hashes, scripts, feature definitions, coverage diagnostics, and result ledgers for reproducibility.


## Final disposition — 2026-12-29

The event-centered study, isolated indicator tests, state-matched confirmation pairs, persistence/lead-time tests, 60-session sensitivity tests, forward-return diagnostics, and bounded portfolio challengers are complete.

No money-flow overlay produced a robust improvement in full-portfolio risk-adjusted performance. The predefined stop condition has been reached. Do not continue adding thresholds or combinations from this same indicator family. No Settled Candidate A/B rule or allocation was changed.

Final results: research/money_flow_event_study/MONEY_FLOW_PORTFOLIO_CHALLENGER_RESULTS_2026-12-29.md  
Successful workflow: https://github.com/kschuyler64-web/sp500-data/actions/runs/52577815202
