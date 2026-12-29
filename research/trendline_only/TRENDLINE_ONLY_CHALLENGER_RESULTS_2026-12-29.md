# Trendline-Only SPY/IEF Challenger — Initial Results

**Research date:** December 29, 2026  
**Status:** Exploratory challenger only; no settled candidate changed.  
**Branch:** `research/trendline-only-challenger-2026-12-29`

## Rules tested

- Trendlines: 20-, 50-, and 200-session simple moving averages of SPY adjusted close.
- Each moving average is an independent one-third allocation tranche.
- If the completed SPY close is below a given average, that tranche is allocated to IEF.
- If the completed close is above a given average, that tranche is allocated to SPY.
- Total SPY allocation is therefore 0%, 33⅓%, 66⅔%, or 100%; IEF is the balance.
- Signals are evaluated at the close and implemented at the next eligible session open.
- No persistence filter, slope test, volatility filter, or other indicator.
- Starting capital $100,000; 5 bps per traded side.
- Common comparison window: January 3, 2007–December 28, 2026 (5,028 sessions).
- Moving averages are calculated using all available pre-test history before the test window begins.

## Initial common-engine comparison

| Measure | Trendline-only | Settled A baseline | Settled B baseline |
|---|---:|---:|---:|
| Ending value | $281,431 | $1,066,361 | $1,228,360 |
| CAGR | 5.32% | 12.59% | 13.40% |
| Maximum drawdown | -25.61% | -17.31% | -19.01% |
| Sharpe (risk-free = 0) | 0.544 | 1.018 | 0.952 |

Settled A/B figures are the common-data challenger-engine baselines from the December 29 money-flow portfolio study, not replacements for the historical reported figures in the controlling register.

## Turnover and exposure

- Average SPY allocation: 71.49%.
- Average IEF allocation: 28.51%.
- Allocation changes: 903.
- Gross turnover: approximately 700 portfolio multiples.
- Cumulative transaction-cost charge: approximately 3,500 bps of initial capital under the engine's 5 bps per traded-side convention.

## Interpretation

This first-pass rule reduced drawdown relative to buy-and-hold SPY, but materially underperformed both settled candidates in ending wealth, CAGR, and Sharpe. It also traded frequently. The simple close-above/below rule is therefore not competitive as tested.

This is a deliberately unfiltered baseline. It should not be promoted or substituted for either settled candidate. Any further refinement should be separately specified and tested against both settled candidates using the same dates, data, execution timing, and costs.

## Reproduction

Run `research/trendline_only/run_trendline_only_challenger.py` with the December 29 common-data artifact's `output/event_state_context_panel.csv` at `output/`. The script writes `trendline_only_metrics.csv` and `trendline_only_daily.csv`.
