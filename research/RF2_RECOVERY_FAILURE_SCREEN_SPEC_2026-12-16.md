# RF2 Recovery-Failure Screen — Preregistered Specification

**Date:** 2026-12-16  
**Status:** Separate challenger to frozen client-ready A/B; no baseline change.

## Research question

After the existing 4% SPY rebound has produced a partial early-entry allocation (50% SPY plus 50% of the exact saved allocation), can persistent SPY trend failure confirmed by deteriorating point-in-time 50-day S&P 500 breadth identify failed recoveries early enough to reduce losses without unnecessarily cutting recoveries?

The historical RF2 concept was discussed as a recovery-failure rule, not an adopted strategy. Prior variants were:
- RF2-A: short-term recovery trend loss plus weakening breadth.
- RF2-B: 20-day trend loss plus persistent breadth weakening.
- RF2-C: loss and failure to recover the 20-day trend plus continued breadth deterioration.

The old discussion did not fix persistence thresholds. This preregistration makes them explicit before testing; they are not optimized.

## Frozen baseline and execution

- Use the exact client-ready A/B baseline, CONTROL variant only: existing monthly SPY/XLU 10-month ratio allocation; B adds 14-month monthly Wilder RSI QQQ/SPY leadership while risk-on.
- Preserve the existing 4% rebound early entry, 50% SPY plus 50% exact saved allocation, existing 1% buffered reversal, exact saved-allocation restoration, and fresh-lower-close rearm.
- RF2 can act only while the model is in EARLY_ACTIVE; it cannot create entries, change monthly allocations, or alter ordinary risk-on/risk-off rules.
- If RF2 fires, restore the exact saved allocation at the next XNYS open. Treat it as an abort/reversal and require a fresh lower close below the RF2 signal close before rearming the existing early-entry mechanism.
- Existing 1% buffered reversal retains priority if it triggers on the same close.
- 5 bps per traded side, position/share/cash/receivable explicit-cashflow accounting, official distribution ledgers and original input snapshots.

## Point-in-time breadth

Use the same exact SPY prices Parquet snapshot as the explicit-cashflow A/B audit (SHA-256 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba) and the same point-in-time membership intervals (expected SHA-256 bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa). Rebuild 50-day breadth from these matched inputs. Require:
- XNYS calendar match;
- point-in-time membership;
- at least 95% price and 50-day-history coverage every test session;
- no forward filling;
- all breadth values available on the signal close.

## Three fixed RF2 variants

The breadth confirmation is the same for all variants: percentage of current S&P 500 constituents above their 50-day average has declined on at least 3 of the last 5 completed sessions (count of negative one-session breadth changes >=3).

- **RF2-A (short-term trend):** SPY closes below its 5-session SMA on 2 consecutive sessions, with the breadth condition above.
- **RF2-B (20-day loss):** SPY closes below its 20-session SMA, with the breadth condition above.
- **RF2-C (20-day failure to recover):** SPY closes below its 20-session SMA on 3 consecutive sessions, with the breadth condition above.

These are distinct predeclared variants, not a parameter sweep. Do not optimize the consecutive-session or breadth persistence values after seeing results.

## Comparison

For each model A and B, compare:
1. CONTROL (no RF2).
2. RF2-A.
3. RF2-B.
4. RF2-C.

Primary outcomes:
- Ending wealth and CAGR.
- Maximum drawdown, volatility, Sharpe.
- 5-bps trading costs and total turnover/fees.
- Number of early entries, RF2 exits, ordinary 1% buffered reversals, and rearm events.
- Outcome of each RF2 exit: SPY return from signal close over next 5, 10, 20 and 60 sessions; whether original 1% reversal would have triggered before a later recovery; and subsequent max drawdown.
- All predeclared major correction windows, plus CNN-era overlap and full-sample results.

No new overlay is adopted from this screen alone. A positive result must reduce avoidable early-entry losses without materially sacrificing recovery participation and must survive event-by-event review. No baseline candidate changes without explicit user approval.

## Data source and limitations

- Prices, distributions, CNN and DGS10 inputs are reused from the prior explicit-cashflow audit artifact to preserve exact baseline lineage.
- Point-in-time 50-day breadth is rebuilt using the same price Parquet and point-in-time membership file. The workflow fails closed if either pinned hash differs.
- This is an overlay test only within EARLY_ACTIVE; RF2 is not a standalone market-timing model.
- RF2 breadth is point-in-time by membership, but source price bars and historical corrections remain subject to the canonical data archive's source-selection and snapshot limitations.
