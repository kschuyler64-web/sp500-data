# HYG/LQD Credit-Relative Strength Challenger — Preregistered Diagnostic

**Status:** Data-source lead identified; no indicator results or portfolio improvement claimed.  
**Prepared:** 2026-12-29  
**Scope:** Challenger-only research against Settled Candidates A and B. No changes to either model.

## 1. Research question

Does deterioration in high-yield corporate bond ETF total return relative to investment-grade corporate bond ETF total return provide incremental, timely information about equity-market fragility, especially during Candidate A early-entry/reversal states or monthly transitions?

HYG/LQD is a market-priced credit-risk appetite proxy, not a direct credit spread. It can be affected by duration, sector composition, Treasury-rate moves, liquidity, ETF flows, and tracking differences.

## 2. Candidate features (fixed before inspection)

Compute from dividend-adjusted daily closes:

- `rel_20d = (HYG_adj[t] / HYG_adj[t-20]) / (LQD_adj[t] / LQD_adj[t-20]) - 1`
- `rel_60d = (HYG_adj[t] / HYG_adj[t-60]) / (LQD_adj[t] / LQD_adj[t-60]) - 1`
- `rel_drawdown_20d`: drawdown of the HYG/LQD adjusted-close ratio from its trailing 20-session high.
- `rel_accel_20d`: change in `rel_20d` over the prior 20 sessions.

Primary directional interpretation: negative relative returns, deeper ratio drawdown, and worsening acceleration indicate credit-risk deterioration. No optimized numeric thresholds will be searched in the first pass.

## 3. Two-stage test protocol

### Stage 1 — Event diagnostic only

Use the already frozen Candidate A/B event ledger and state-matched control dates. Evaluate feature levels and directions strictly as known at the decision close (D-1 relative to any next-session execution). Keep event types separate:

- Candidate A early-entry signals and reversals;
- monthly defensive transitions;
- monthly risk-on transitions;
- Candidate B QQQ leadership entries/exits, reported separately and recognized as a small overlapping sample.

Report event counts, coverage/missingness, event-minus-control differences, robust confidence intervals, and leave-one-crisis-out sensitivity. Do not treat multiple events from one crisis as independent. Do not run a broad multivariable search or optimize cutoffs.

A useful signal must show economically meaningful separation in the expected direction, be reasonably consistent across distinct episodes, and add information beyond the existing Candidate A/B state. A high average driven by one crisis is not sufficient.

### Stage 2 — Portfolio challenger only if Stage 1 earns it

Predefine one simple overlay from the Stage 1 evidence; do not tune it on the full portfolio period. Run separately against A and B on identical common dates and source data. Preserve all underlying model rules. Signals use completed close data and execute next eligible XNYS session open. Apply 5 bps per traded side. Include all resulting turnover and slippage.

Report CAGR, ending wealth from $100,000, maximum drawdown, Sharpe (rf=0), annualized volatility, turnover, time in each allocation, and event-level false positives/late signals. Compare with unmodified A/B and buy-and-hold references. No acceptance based on CAGR alone; drawdown and recovery participation matter.

## 4. Data lead and limitations

A public educational dataset page describes `data/etfs-daily.csv` as daily adjusted closes for 15 ETFs, including HYG (from 2007-04-11) and LQD, with 5,492 rows through 2026-10-30. It states that adjusted closes add back dividends and splits and identifies Yahoo Finance chart data as its source, retrieved 2026-11-10.

Source page: https://sigmafield.app/learn/portfolio/1.1.5  
CSV link exposed by the page: https://sigmafield.app/datasets/etfs-daily.csv

This is a promising independent data lead, not yet an approved research input:
- The CSV could not be retrieved through the current acquisition path during this pass.
- The dataset is educational and explicitly warns that its ETF universe is selected with hindsight.
- It provides adjusted closes only, not raw OHLC or dated distribution records.
- It ends 2026-10-30, so it does not cover the full existing portfolio sample through 2026-12-28.
- The Yahoo-derived adjusted history must be cross-checked against a second source and against issuer distribution history before it is used for final conclusions.
- It cannot by itself provide next-session open execution prices. Existing SPY/IEF execution panels would still be required for portfolio simulation.

Official fund pages identify HYG as a high-yield corporate bond ETF and LQD as an investment-grade corporate bond ETF and expose distribution information:
- HYG: https://www.ishares.com/us/products/239565/HYG
- LQD: https://www.ishares.com/us/products/239566/LQD

## 5. Data acceptance checks before calculations

1. Acquire and preserve the original CSV, retrieval timestamp, URL, and SHA-256 checksum.
2. Validate unique ascending dates, positive prices, no unexplained gaps, and expected HYG inception date.
3. Cross-check overlapping HYG/LQD adjusted-close observations against an independent source.
4. Reconcile selected ex-dividend dates against issuer distribution records; verify adjusted-close return continuity.
5. Confirm the ratio is formed from total-return adjusted prices, not raw price closes.
6. Align only common trading dates; do not forward-fill market prices over holidays or missing sessions.
7. Restrict the initial event diagnostic to the common coverage period and disclose the reduced sample.

## 6. Decision rule

- **Advance:** stable, directionally coherent event/control separation across multiple independent episodes, with incremental value not explained by existing model state.
- **Stop:** weak/inconsistent separation, crisis concentration, inadequate coverage, or source-adjustment discrepancies.
- **No rule change:** even a positive diagnostic is only permission to design one preregistered portfolio challenger. Settled Candidates A and B remain controlling until the user explicitly authorizes any change.

## 7. Current conclusion

The data-source search found a plausible long-history adjusted-close panel, but it was not successfully acquired or independently validated in this pass. Therefore no HYG/LQD feature values, event statistics, or performance improvement are reported. The next concrete task is to obtain and validate the raw panel, then run Stage 1 only.
