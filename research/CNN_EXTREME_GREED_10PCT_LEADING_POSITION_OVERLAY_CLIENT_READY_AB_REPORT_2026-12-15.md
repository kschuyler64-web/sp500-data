# CNN Extreme Greed 10% Leading-Position Trim — Current Client-Ready A/B — 2026-12-15

**Status: CALCULATED preliminary screen; rejected.** Candidate A and Candidate B remain unchanged.

## Question

Does the user's proposed sentiment overlay improve the current client-ready Candidate A/B models when implemented literally as a 10% reduction of the currently held risk-on leader, held in BIL until Fear & Greed returns to Neutral?

This is distinct from the earlier four-candidate test that trimmed 10% of total portfolio NAV pro-rata.

## Exact overlay tested

- When the prior-close CNN Fear & Greed score is **75 or higher** (Extreme Greed), trim **10% of the currently held single risk-on leader** at the next XNYS open:
  - Candidate A: SPY.
  - Candidate B: SPY or QQQ, whichever the base model currently holds at 100%.
- The trigger is not activated while the base model is defensive or in its mixed 50% SPY early-entry sleeve; there is no single 100% risk-on leader in those states.
- Hold the one 10% sleeve in BIL until the prior-close Fear & Greed score returns to **45–55 inclusive** (Neutral), then reinvest it at the next open into the base model's then-current allocation.
- While the sleeve is active, the remaining 90% continues to follow all monthly and 4%/1% base-model rules. No repeated trims occur while the sleeve is active.
- Signals use the prior session's score and execute next session open. Trading cost: 5 bps per traded side.

## Results

### Full sample: 2011-01-03 through 2026-12-14

| Model | Version | Ending value | CAGR | Max drawdown | Annualized volatility | Sharpe (rf=0) |
|---|---|---:|---:|---:|---:|---:|
| A | Existing control | $671,145.08 | 12.6817% | -17.3093% | 12.3084% | 1.0340 |
| A | 10% leader trim | $650,621.00 | 12.4625% | -17.3093% | 12.1476% | 1.0300 |
| B | Existing control | $743,501.69 | 13.4076% | -19.2470% | 14.5579% | 0.9392 |
| B | 10% leader trim | $718,583.18 | 13.1654% | -19.2470% | 14.3283% | 0.9370 |

- Candidate A ending wealth fell **$20,524 (-3.06%)**; CAGR fell 0.2193 percentage points.
- Candidate B ending wealth fell **$24,918 (-3.35%)**; CAGR fell 0.2422 percentage points.
- Maximum drawdown was unchanged for both. Sharpe was slightly lower for both.
- The overlay activated 21 times and returned to Neutral 21 times; BIL was held for 616 sessions (15.36% of the sample).
- Turnover increased from 79.57 to 87.32 for A and from 111.77 to 119.32 for B (gross absolute-weight turnover).

### CNN-era overlap: 2021-02-01 through 2026-12-14

| Model | Version | CAGR | Max drawdown | Sharpe (rf=0) |
|---|---|---:|---:|---:|
| A | Existing control | 11.1517% | -15.6412% | 0.8979 |
| A | 10% leader trim | 10.9587% | -15.6412% | 0.8914 |
| B | Existing control | 9.6314% | -19.2470% | 0.6694 |
| B | 10% leader trim | 9.5355% | -19.2470% | 0.6704 |

The overlay did not improve maximum drawdown in the CNN-era sample either. It slightly reduced volatility, but reduced CAGR for both candidates.

## Interpretation and disposition

**Do not adopt this overlay in its tested form.** It reduced return, did not reduce maximum drawdown, and added turnover. The effect is not large enough to justify the extra state and trading. This is a direct test of the user's literal 10%-of-current-risk-on-leader interpretation on current A/B, not merely a repeat of the prior pro-rata test.

The older four-candidate pro-rata version also failed to add value. Together, the two tests do not support using Extreme Greed trims as a return-enhancing overlay on the current models.

## Data provenance and accounting limitations

- Core ETF prices: pinned prices.parquet SHA-256 `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`.
- CNN Fear & Greed archive: source commit `2e6bcba4cb7f7fd7d57c1f47738c68c1b80b67f2`, CSV SHA-256 `d21365e1ac273153c94661961ab1e8e458b9c345baf2e8f2182732e455b082b1`. The archive contains third-party historical rows before 2021-02-01 and CNN-era data thereafter.
- BIL Yahoo split-adjusted OHLC SHA-256: `b7dcf23d3a8faf54faf387dab1a0d536564c68b045a21e2b256082f032a7afd5`.
- BIL SSGA reconciled distribution ledger SHA-256: `a630442ac2452eed9a822298f4926b2487d89752714d8a77e7d353109c420d6a`.
- Core ETFs use adjusted-open / adjusted-close total-return proxy. BIL uses Yahoo split-adjusted dividend-excluded OHLC plus the reconciled SSGA distributions credited to prior-close holders in the overnight gap.
- This is a matched preliminary mixed-source proxy, not a full explicit-cashflow audit of every asset. Absolute performance is not a replacement for the prior explicit-cashflow benchmarks. If a future overlay appears promising, perform the deeper audit before considering adoption.

## Reproducibility

- Script: `research/cnn_extreme_greed_bil_overlay_client_ready_ab.py`
- Workflow: `.github/workflows/cnn-extreme-greed-bil-overlay-client-ready-ab.yml`
- Successful run: `49560508573`
- Workflow URL: https://github.com/kschuyler64-web/sp500-data/actions/runs/49560508573
- Artifact ID: `16890755903`
- Artifact SHA-256 digest: `d325058c2b989ef2c4a7fd5435a23f72aa37b6a4eac3ccb07f17fafd8eed6274`
- Code/workflow commit: `ad078a3be2dac90d3cc502db26503a539a4cb76c`
