# Relative Leadership MACD — Confirming Indicator and Candidate Overlay Protocol
**Prepared:** 2026-12-18  
**Status:** PRE-REGISTERED CHALLENGER PLAN; no strategy adopted  
**User authorization:** User clarified that MACD crossovers were the initial focus but authorized investigation of any confirming indicators, with the overriding objective of improving the known candidates.

## 1. Frozen controls
Use the current client-ready Candidate A and Candidate B definitions and their most recent audited/approved data and accounting conventions. Do not alter their base rules.
- Candidate A: monthly SPY/XLU 10-month total-return regime; risk-on 100% SPY; defensive 75% IEF / 25% XLP; existing 4% rebound early-entry sleeve and 1% failed-entry reversal mechanics as defined in the current model.
- Candidate B: Candidate A framework with the frozen 14-month monthly Wilder RSI(QQQ) versus RSI(SPY) leadership overlay; risk-on leader is 100% QQQ when QQQ RSI is greater, otherwise 100% SPY; defensive sleeve unchanged.
- Starting capital $100,000; 5 bps per traded side; completed signals and next eligible XNYS open execution; no scheduled rebalance within a continuing allocation state.
- Use same price snapshot, distributions, execution prices, calendar, costs, and accounting for controls and challengers.
- Compare with buy-and-hold SPY as context, but the primary hurdle is improvement against both Candidate A and Candidate B.

## 2. Signal instruments
Signal-only ETF ratios:
- Growth/value: VUG adjusted total-return price divided by VTV adjusted total-return price.
- Defensive/cyclical: VDC adjusted total-return price divided by VCR adjusted total-return price.
These are relative-price leadership proxies, not observed fund flows.

## 3. MACD core
Use MACD(12,26,9) on each daily ratio, calculated from completed daily adjusted closes.
- Bullish cross: MACD line crosses above its signal line.
- Bearish cross: MACD line crosses below its signal line.
- Signal observed after the completed close; trade at next eligible session open.
- No parameter optimization on the main test sample.

## 4. Confirming indicators — limited, mechanism-led tests
The following are candidate confirmations, not assumed improvements:
1. Ratio trend: ratio above/below its 20-day EMA and/or 50-day SMA.
2. Ratio momentum regime: RSI(14) above/below 50; MACD line above/below zero.
3. Broad-market confirmation: SPY above/below its 20-day and 50-day averages; use only as confirmation, not as a substitute for ratio signal.
4. Volatility condition: existing vol20_declining_3d condition, only for reentry tests.
5. Cross-ratio agreement: VUG/VTV and VDC/VCR MACD crosses within two common sessions; the actionable signal is the later of the two closes.
6. Breadth: only use point-in-time, calendar-verified S&P 500 breadth if already available in the same canonical daily panel. Do not substitute revised or partial breadth.

Avoid large Cartesian combinations. Test each confirmation independently first, then at most one compact combination if a single confirmation shows incremental value.

## 5. Test sequence
A. Reproduce the MACD ratio event study with independent, non-overlapping signal episodes and explicit event timing.
B. Test bearish MACD ratio signals as supplemental exit overlays on Candidate A and B, separately:
   - VUG/VTV bearish cross alone.
   - VDC/VCR bearish cross alone.
   - Both bearish crosses within two common sessions.
   - A confirming condition may be added only if the single-signal result demonstrates a plausible incremental effect.
C. Test bullish MACD ratio signals as early-entry confirmation challengers, separately:
   - VUG/VTV bullish cross.
   - VDC/VCR bullish cross.
   - Both bullish crosses within two common sessions.
   - Compare with no confirmation and with the existing 4% rebound + vol20_declining_3d entry gate. A confirmation that materially delays recovery or vetoes too many valid entries fails.
D. No rule gets promoted on event-study statistics alone. A candidate must demonstrate portfolio improvement against both frozen controls.

## 6. Overlay mechanics
For the standard supplemental exit-overlay test:
- Base model remains the control.
- A bearish signal can force the existing defensive allocation only when the base model is otherwise risk-on.
- The overlay has no reentry authority.
- Remain defensive while the base model remains risk-on.
- The base model's subsequent defensive state clears the overlay latch; the next base-model risk-on signal reenters under its unchanged rules.
- Execute at the next common XNYS open.
For early-entry tests, preserve all base-model monthly rules and failed-entry protections; only the existing early-entry authorization is challenged.

## 7. Evaluation
Portfolio metrics:
- Ending value, CAGR, maximum drawdown, annualized volatility, Sharpe (rf=0), gross and one-way turnover, transaction costs, allocation changes, time in each state.
- Correction-by-correction exit timing, drawdown saved, reentry delay, missed recovery upside, and whipsaw count.
- Full period and predeclared chronological holdout. The signal ETF inception dates limit the available history; no pre-inception claims.
- Use event-level clustered/bootstrapped uncertainty where appropriate. Overlapping forward-return windows and repeated signals are not independent.
- Preserve all signal dates, execution dates, state transitions, trade ledgers, data hashes, script/workflow commits, and validation results.

## 8. Data integrity gates
The first screen used Yahoo Finance auto-adjusted OHLC for the four signal ETFs. This is exploratory only. Before a portfolio conclusion:
- Validate VUG/VTV/VDC/VCR adjusted histories against an independent source or issuer distribution records.
- Ensure split/dividend treatment is consistent with the core ETF panel.
- Verify exact common XNYS sessions and no missing-bar forward fills.
- Preserve input snapshot hashes and exact data end date.
- If validation cannot be achieved, label results PROXY / PRELIMINARY, not audited.

## 9. Promotion rule
No adoption unless a challenger:
- Improves at least one primary portfolio outcome meaningfully (risk-adjusted return, drawdown, or ending wealth/CAGR) against both A and B;
- Does not create an unacceptable loss of recovery participation or compounding;
- Survives chronological holdout and correction-window review;
- Is not dependent on a single episode or a tiny sample;
- Remains worthwhile after 5 bps per traded side.
A signal that only looks good as an isolated event predictor is not sufficient.

## 10. Prior evidence that must be kept in context
- The prior weekly SPY MACD histogram > 0 early-entry gate was rejected: it reduced early-entry reversals but materially reduced ending wealth and worsened drawdown in Candidate B. This does not directly reject MACD on the VUG/VTV or VDC/VCR ratios; it does warn that momentum confirmation can arrive too late.
- The initial ratio screen found individual bearish ratio crossovers were not reliable forward SPY downside warnings. That weak result argues against broad threshold mining.
- Candidate A and B remain frozen. This protocol authorizes isolated challenger tests only.


## 11. Thesis reframing — Market Switch research (user clarification, 2026-12-18)

The overarching research question is now broader than forecasting market tops or bottoms:

**Can a systematic relative-strength / momentum switch between higher-risk and lower-risk ETFs keep capital invested while improving long-run returns versus the frozen candidates and SPY buy-and-hold?**

This is a market-switch / cross-sectional or pairwise asset-allocation hypothesis, not necessarily a market-timing hypothesis. The mechanism may remain invested in a defensive or lower-volatility asset during unfavorable conditions for risk assets, then rotate toward higher-upside assets when relative conditions improve. It does not require a forecast that the whole market will fall or rise.

### Research implications
- Treat MACD as one candidate tool, not the governing framework. Other established trend, momentum, volatility, and relative-strength measures may be tested where they have a clear economic/behavioral rationale.
- Test relative relationships between higher-risk and lower-risk ETFs, including but not limited to VUG/VTV and VDC/VCR. Ratios are relative-performance proxies, not fund-flow measurements.
- Separate two questions: (1) which asset should be held now, and (2) whether switching improves portfolio outcomes after execution costs. A good signal or ratio forecast is not itself proof of a good allocation system.
- Preserve continuous market exposure in the initial research design: compare a risk-on holding against a defined defensive holding or defensive basket. Do not assume cash is required. Treasury exposure may be one defensive sleeve, but lower-volatility equity ETFs are also legitimate candidates.
- Start with a small, economically coherent universe and classify instruments by their intended role before testing. Avoid selecting assets based on hindsight performance.
- Evaluate symmetric switching (risk-on to defensive and defensive back to risk-on), not just early exits. Measure time in each asset, missed upside, drawdown, whipsaws, turnover, and total-return outcomes.
- Use the same execution, distribution, calendar, cost, and accounting conventions as Candidates A and B. Apply 5 bps per traded side.
- Candidate A and Candidate B remain frozen controls. The new Market Switch work is a separate challenger research branch and must beat both controls to merit consideration.
- Preserve chronological holdouts and correction/recovery episode reviews. Do not optimize indicator parameters or asset universes on the final holdout.
- No candidate is adopted based on relative-ratio event studies alone; only full portfolio simulation can establish whether the switch adds value.

### Initial staged research plan
1. Define a small candidate universe with transparent risk-on / defensive roles and adequate common history.
2. Measure each pair's relative total-return trend and momentum using a short list of established methods: MACD(12,26,9), 1/3/6/12-month relative momentum, and simple trend filters. Include a simple buy-and-hold or fixed-allocation baseline for each pair.
3. Test simple switching rules first, one method at a time, with next-session execution and no lookahead. Use hysteresis or persistence only as a separately declared anti-whipsaw test, not a silently tuned parameter.
4. Compare pair-level results, then test only the strongest robust pair(s) as portfolio challengers against frozen A and B.
5. Require the strategy to demonstrate value in both risk-off protection and timely re-risking; a strategy that merely reduces drawdown by staying defensive too long is not a successful switch.
