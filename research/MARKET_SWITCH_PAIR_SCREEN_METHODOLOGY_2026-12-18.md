# Market Switch — Pair Screen Methodology and Execution Gate

**Prepared:** 2026-12-18  
**Status:** PRELIMINARY CODED SCREEN; NO RESULTS CLAIMED; NO STRATEGY ADOPTED

## Research question
Can a rules-based rotation between a higher-risk ETF and a lower-risk alternative improve compounded wealth and/or risk-adjusted performance while remaining invested, compared with buy-and-hold and the frozen Candidate A and Candidate B portfolios?

This is an asset-switching hypothesis, not necessarily a market-top/bottom prediction model.

## Initial pair universe
- SPY / USMV — broad equity versus minimum-volatility equity
- SPY / XLP — broad equity versus consumer staples
- QQQ / SPY — growth/technology versus broad equity
- SPY / IEF — equity versus intermediate Treasuries
- VUG / VTV — growth versus value
- VCR / VDC — consumer discretionary versus staples

Pair labels specify risk-oriented leg / defensive or comparator leg. This is a research classification, not a guarantee of risk ordering in every regime. All ETF pairs require common-history checks and survivorship/inception awareness.

## Initial signal rules
The coded exploratory screen uses:
- MACD(12,26,9) histogram positive/negative state on the relative-price ratio.
- Relative ratio above/below EMA(50).
- 3-, 6-, and 12-month relative momentum positive/negative.
- MACD-positive plus EMA50 agreement.

Signals use completed adjusted close; target applies at next session adjusted open. Portfolio returns are measured open-to-next-open. No forward filling. Full switch turnover is charged 5 bps on the sale and 5 bps on the purchase (10 bps of NAV for a 100% switch); initial purchase is also charged 5 bps.

## Critical interpretation safeguards
1. A positive MACD histogram is a momentum state, not the same thing as a fresh bullish MACD crossover. Results must label these distinctly.
2. A ratio is relative price performance, not observed ETF fund flows.
3. Pair-level screens are discovery tools only. They do not establish incremental value against Candidates A/B.
4. A defensive ETF can lose money; “defensive” is a relative role, not principal protection.
5. Different ETF inception dates create different evaluation windows. Pair comparisons must state exact sample start/end and common sessions.
6. Yahoo adjusted prices are secondary-source data and require independent validation before decision-grade portfolio claims.
7. A final portfolio test must use consistent distributions, splits, calendar, execution, and 5 bps-per-side costs.
8. Do not optimize parameters on the final chronological holdout. Preserve negative findings.
9. Evaluate complete two-way rotations, not only exit performance: ending wealth, CAGR, maximum drawdown, volatility, Sharpe (rf=0), turnover, fees, switch count, time in each leg, missed upside, and recovery participation.
10. Candidate A and Candidate B remain frozen controls. A Market Switch challenger must improve meaningfully against both, not merely beat SPY or its pairwise buy-and-hold comparator.

## Execution status
The exploratory script and GitHub Actions workflow have been committed:
- research/market_switch_pair_screen.py
- .github/workflows/market-switch-pair-screen.yml

Commits:
- Script/workflow creation: adcd410a741445aab24e7798e2e318f0d107336c
- Workflow: 7801173ef01f288e462df18c8bfad56e041dc5e3
- Initial-cost correction: 9d857e9883f9a5041a44ea75f93d190dded2d618

No successful workflow run or output artifact has yet been retrieved. Therefore no performance results are reported here. The first execution must be inspected for data coverage, ticker/field orientation, signal warm-up, and cost accounting before interpreting any metrics.
