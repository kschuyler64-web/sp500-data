# Daily Allocation Report — Client-Ready Candidates A and B

**Prepared:** 2026-12-15  
**Latest completed market session:** 2026-12-14  
**Next eligible execution session:** 2026-12-15  
**Status:** Model status report only; not a brokerage instruction or evidence of actual holdings.

## Executive status

- Latest completed monthly signal: **2026-11-30**.
- Candidate A SPY/XLU 10-month ratio change: **3.8276%**.
- Candidate A regime: **Risk-on**.
- Candidate B 14-month monthly Wilder RSI: SPY **66.45**, QQQ **57.75**; QQQ leadership: **No**.
- Latest SPY annualized 20-session realized volatility: **27.86%**; value three sessions earlier: **26.51%**; volatility gate: **FALSE**.

## Account holdings versus model targets

**Last confirmed account holdings: UNKNOWN.** No brokerage position export or user-confirmed holdings snapshot was available. The model weights below are not actual holdings and do not confirm that any trade was placed or filled.

## Latest completed monthly signals

- SPY/XLU adjusted-close ratio on 2026-11-30: **16.82552708**.
- Ratio ten completed months earlier (2026-01-31): **16.20525546**.
- Ten-month ratio change: **3.8276%**. Strictly positive means risk-on; zero or negative means defensive.
- Candidate B overlay: QQQ RSI **57.7500** versus SPY RSI **66.4540**. QQQ must be strictly higher to replace SPY during risk-on; it is **not leading**.

## Candidate allocations

### Client-Ready Candidate A
- Model state at latest close: **MONTHLY_RISK_ON**
- Candidate A monthly regime: **Risk-on**
- Model target at the December 14 close: **SPY 100.0%**
- Pending next-session action: **NONE**
- Target after the next-session open action: **SPY 100.0%**
- SPY running low during current defensive phase: **n/a**
- SPY rebound from that low: **n/a**
- Recent early-entry events: {"early_entry": 36, "early_exit": 27, "entry_signal": 36, "exit_signal": 27, "monthly_risk_on_override": 9, "rearmed_new_lower_close": 23}

### Client-Ready Candidate B
- Model state at latest close: **MONTHLY_RISK_ON**
- Candidate A monthly regime: **Risk-on**
- Model target at the December 14 close: **SPY 100.0%**
- Pending next-session action: **NONE**
- Target after the next-session open action: **SPY 100.0%**
- SPY running low during current defensive phase: **n/a**
- SPY rebound from that low: **n/a**
- Recent early-entry events: {"early_entry": 36, "early_exit": 27, "entry_signal": 36, "exit_signal": 27, "monthly_risk_on_override": 9, "rearmed_new_lower_close": 23}

## Rules applied

- Candidate A base regime: month-end SPY adjusted-close / XLU adjusted-close ratio compared with its value ten completed months earlier. Risk-on = 100% SPY; defensive = 75% IEF / 25% XLP.
- Candidate B: same Candidate A regime. During risk-on only, 14-month monthly Wilder RSI(QQQ) strictly greater than RSI(SPY) switches the equity holding to 100% QQQ; otherwise 100% SPY. Defensive allocation remains 75% IEF / 25% XLP.
- Both client-ready versions include the 4% SPY rebound-from-running-low early-entry trigger, the vol20_declining_3d completed-close gate, and 1% buffered reversal. Early entry is 50% SPY plus 50% of the exact saved pre-entry holdings. A failed entry restores those saved holdings at the next eligible open. Rearming requires a fresh lower close. Monday suspension is OFF.
- Signals are evaluated on completed closes and implemented at the next eligible common XNYS session open. Assumed transaction cost remains 5 basis points per traded side.

## Data provenance and limitations

- Upstream dataset: Yahoo source rows in frozen upstream prices.parquet; one source per ETF, all five verified through same latest date.
- Latest daily SPY close: **697.4300**.
- SPY, XLU, QQQ, IEF, and XLP all use Yahoo source rows in this snapshot and all end on 2026-12-14.
- Frozen input prices.parquet SHA-256: 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba.
- This run recalculates current signals and daily state-machine targets. It does not calculate portfolio NAV, fees, shares, tax lots, or trade quantities.
- The 5 bps per-side cost is a modeling assumption, not a brokerage fee quote. No spread, slippage, taxes, or market impact are estimated.
- No brokerage connection or order submission is involved. Actual holdings and execution status remain unknown.
- The candidates have not been approved as live client strategies. Historical performance remains in-sample and is not a guarantee of future results.

## Calculation files

- daily_allocation_summary.json — current signal and target summary.
- candidate_A_daily_state.csv / candidate_B_daily_state.csv — daily state and weights through the latest session.
- candidate_A_events.csv / candidate_B_events.csv — entry, exit, rearm, and monthly override events.
- source_coverage.csv — selected ETF source dates and row counts.
- source_manifest.json — rule settings, source provenance, and limitations.