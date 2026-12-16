# RF2 Recovery-Failure Overlay — Matched Explicit-Cashflow Results

**Date:** 2026-12-16  
**Status:** CALCULATED / reviewed; all three RF2 variants rejected in tested form. Candidates A and B remain unchanged.  
**Workflow:** [Run 49885346558](https://github.com/kschuyler64-web/sp500-data/actions/runs/49885346558)  
**Artifact:** 17041181629, rf2-recovery-failure-screen-49885346558, 6,380,405 bytes, ZIP digest sha256:639c06442e008ee0968648591913ac056515dcc6f6905d468120956b888f088b.  
**Code commit:** e0a23b91468ae35a64cb99784803c377b0f4a542.

## Data and execution validation

- Exact matched price input SHA-256: 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba.
- Point-in-time membership file was pinned and verified by the workflow; breadth rebuilt against the same price panel. Rebuilt breadth SHA-256: 89a26e08c49b3b916f218492a9488f5171716708ea018d583939faf98116736a.
- 4,916 XNYS sessions, 2007-06-01 through 2026-12-14. Coverage checks passed; minimum 50-day breadth coverage was 98.8048%.
- Explicit position/share/cash/receivable accounting; 5 bps per traded side. Distribution entitlement and payable ledgers included.
- Workflow succeeded. Bridge residuals were below $5e-10 and independent NAV residuals below $3e-10.
- Mean BIL weight and BIL-weight sessions were zero in every row.
- A first successful run was invalid because the early-entry pending state was not advanced to EARLY_ENTRY_PENDING. That run is withdrawn. This report uses the corrected run after the missing state transition was restored.

## Rules tested

RF2 could act only while the existing 4% rebound mechanism was EARLY_ACTIVE (50% SPY plus 50% of the exact saved pre-entry allocation). An RF2 signal restored the exact saved allocation at the next XNYS open. The existing 1% buffered reversal retained priority. A fresh lower close below the RF2 signal close was required before rearming.

- RF2-A: SPY below its 5-day SMA for two consecutive closes AND 50-day breadth declines on at least 3 of the prior 5 sessions.
- RF2-B: SPY below its 20-day SMA AND breadth declines on at least 3 of the prior 5 sessions.
- RF2-C: SPY below its 20-day SMA for three consecutive closes AND breadth declines on at least 3 of the prior 5 sessions.

The 3-of-5 breadth persistence definition was preregistered because the earlier RF2 discussion had not fixed a numeric persistence threshold. No threshold tuning was done after results.

## Portfolio results

Starting capital $100,000; same period and accounting for each matched control and overlay.

| Model / variant | Ending value | CAGR | Max drawdown | Sharpe (rf=0) | RF2 exits |
|---|---:|---:|---:|---:|---:|
| A CONTROL | $923,980 | 12.0538% | -17.3169% | 0.9731 | 0 |
| A RF2-A | $759,473 | 10.9349% | -17.3169% | 0.9068 | 21 |
| A RF2-B | $759,299 | 10.9336% | -17.3169% | 0.9057 | 14 |
| A RF2-C | $791,139 | 11.1671% | -17.3169% | 0.9219 | 10 |
| B CONTROL | $1,064,336 | 12.8678% | -19.2416% | 0.9123 | 0 |
| B RF2-A | $876,694 | 11.7529% | -16.9903% | 0.8529 | 21 |
| B RF2-B | $876,479 | 11.7515% | -19.1024% | 0.8522 | 14 |
| B RF2-C | $912,287 | 11.9808% | -16.6643% | 0.8659 | 10 |

### Paired change versus each unchanged control

| Variant | Model A ending-value change | A CAGR change | A MaxDD change | Model B ending-value change | B CAGR change | B MaxDD change |
|---|---:|---:|---:|---:|---:|---:|
| RF2-A | -$164,506 (-17.80%) | -1.1189 pp | 0.00 pp | -$187,642 (-17.63%) | -1.1149 pp | +2.2512 pp |
| RF2-B | -$164,680 (-17.82%) | -1.1202 pp | 0.00 pp | -$187,857 (-17.65%) | -1.1163 pp | +0.1392 pp |
| RF2-C | -$132,841 (-14.38%) | -0.8867 pp | 0.00 pp | -$152,049 (-14.29%) | -0.8870 pp | +2.5773 pp |

Positive MaxDD change means the drawdown became shallower. All six variants reduced Sharpe versus their respective controls. RF2-A/B/C caused 10–21 RF2 exits and increased turnover materially for A RF2-A/B; the variants also produced more early-entry cycles than controls (44–48 versus 35), consistent with repeated exit/rearm behavior.

## Interpretation and decision

1. No RF2 variant improved Candidate A's maximum drawdown. All three had exactly the same -17.3169% maximum drawdown as A CONTROL, while sacrificing 14.4%–17.8% of ending wealth.
2. Candidate B shows a drawdown/return trade-off, not a net improvement. RF2-A and RF2-C made maximum drawdown shallower by 2.25 and 2.58 percentage points, respectively, but each reduced ending wealth by roughly 17.6%/14.3%, CAGR by about 1.11/0.89 percentage points, and Sharpe by about 0.059/0.046.
3. RF2-B barely improved B's maximum drawdown (+0.14 pp) and had the same substantial return penalty.
4. The pattern is consistent with RF2 cancelling recovery participation: the extra protection did not help A's portfolio drawdown, and even where B's drawdown improved, the cost in compounding was large.

**Decision: reject RF2-A, RF2-B and RF2-C in their tested forms.** Do not add any of them to A or B, do not tune these thresholds on this same sample, and do not alter either candidate. Preserve the code, artifact and event ledgers for audit. A future, materially different recovery-failure concept would need a new preregistered rationale and independent validation rather than threshold adjustment to this holdout.

## Artifact contents

The ZIP includes summary and paired comparison tables, daily portfolio ledger, trade/event ledger, RF2 daily signal flags, event history, correction windows, distribution entitlement and payable ledgers, matched 50-day breadth, source selection, and run manifest.
