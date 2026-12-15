# Client-ready A/B explicit-cashflow audit — 2026-12-15

## Executive conclusion

The explicit-cashflow 2x2 audit completed successfully in GitHub Actions run [49610733748](https://github.com/kschuyler64-web/sp500-data/actions/runs/49610733748). The 239,256,466-byte artifact ZIP has SHA-256 `fc01ab00c4ed421d674772442e761e0a7f6926ce14b560a1e658a83d164e2d80`.

This is an accounting-validated backtest of the current client-ready monthly A/B strategies plus two experimental overlays. It is **not** approval to change the frozen baseline candidates. No live allocation changes are recommended from this single test.

## Test design

- Period: 2007-06-01 through 2026-12-14; 4,916 XNYS sessions.
- Initial capital: $100,000.
- Cost: 5 bps per traded side, including payable-date distribution reinvestment.
- A: monthly SPY/XLU ratio momentum; risk-on when the ratio's 10-month change is positive.
- B: A plus 14-month monthly Wilder RSI leadership; QQQ replaces SPY when QQQ RSI is strictly higher during risk-on.
- Defensive base: 75% IEF / 25% XLP.
- Fear Assist: after a 4% SPY rebound from running low, exact prior-XNYS-session CNN Fear & Greed <=25 may substitute for the declining-20-day-volatility confirmation; existing 1% buffered reversal and saved-allocation restoration remain unchanged.
- Half-BIL overlay: at completed month-end risk-off, when DGS10 is above its 65-XNYS-session lagged value, replace half of the 75% IEF sleeve with BIL: 37.5% IEF / 37.5% BIL / 25% XLP.
- Variants: control, Fear Assist only, Half-BIL only, and combined.

## Performance results

| Strategy | Ending value | CAGR | Max drawdown | Sharpe (rf=0) |
|---|---:|---:|---:|---:|
| SPY buy-and-hold | $643,721 | 10.0000% | -55.0890% | 0.5836 |
| A control | $923,980 | 12.0538% | -17.3169% | 0.9731 |
| A Fear Assist only | $955,078 | 12.2438% | -17.3169% | 0.9827 |
| A Half-BIL only | $888,683 | 11.8306% | -17.3169% | 0.9632 |
| A combined | $928,219 | 12.0801% | -17.3169% | 0.9772 |
| B control | $1,064,336 | 12.8678% | -19.2416% | 0.9123 |
| B Fear Assist only | $1,100,156 | 13.0592% | -19.3024% | 0.9214 |
| B Half-BIL only | $1,023,550 | 12.6423% | -18.1343% | 0.9026 |
| B combined | $1,069,085 | 12.8935% | -17.0346% | 0.9154 |

All values start from $100,000. CAGR calculations use elapsed calendar days / 365.25. The SPY benchmark uses the matched adjusted-close source and same date range, but is buy-and-hold without strategy turnover.

## Paired incremental results versus each model's control

### Candidate A
- Fear Assist only: +$31,099 ending value (+3.37%), +0.1900 percentage points CAGR, no full-sample max-drawdown change, Sharpe +0.0096.
- Half-BIL only: -$35,297 (-3.82%), -0.2232 pp CAGR, no full-sample max-drawdown change, Sharpe -0.0099.
- Combined: +$4,240 (+0.46%), +0.0263 pp CAGR, no full-sample max-drawdown change, Sharpe +0.0041.
- On the CNN overlap period (starting 2021-02-01), combined improved CAGR by 1.0748 pp and max drawdown by 2.3959 pp. The full-history max drawdown remains dominated by 2011, before CNN data availability.

### Candidate B
- Fear Assist only: +$35,820 (+3.37%), +0.1914 pp CAGR, max drawdown worsened by 0.0609 pp, Sharpe +0.0091.
- Half-BIL only: -$40,786 (-3.83%), -0.2255 pp CAGR, max drawdown improved by 1.1073 pp, Sharpe -0.0098.
- Combined: +$4,749 (+0.45%), +0.0257 pp CAGR, max drawdown improved by 2.2070 pp, Sharpe +0.0031.
- On the CNN overlap period, combined improved CAGR by 1.0586 pp and max drawdown by 2.2070 pp.
- Compared with B Fear Assist only, combined traded approximately 0.1657 pp of CAGR and 0.0060 Sharpe for approximately 2.2680 pp less severe max drawdown.

## Important interpretation

1. **The combined overlay is a modest, promising risk-adjusted challenger for B, not a clear return enhancer.** Full-sample CAGR improvement is only about 0.026 pp and ending-wealth improvement about 0.45%. The maximum drawdown reduction is more material at about 2.21 pp.
2. The B control's full-sample maximum drawdown ran from 2021-11-19 to 2023-03-13 (-19.24%). B combined's maximum drawdown ran from the same peak to 2022-10-20 (-17.03%). On the combined trough date it held approximately 49.9% SPY, 18.9% BIL, 18.7% IEF, and 12.3% XLP; the control was 100% SPY at its later trough. Thus, the measured improvement reflects both defensive substitution and the earlier-entry/half-defensive state; do not attribute it exclusively to BIL or CNN.
3. Selected correction windows are mixed. In the B 2018 Q4 window, combined peak-to-trough return was -11.02% versus -10.05% control (worse by ~0.96 pp); in the 2022 Jan-Oct window it was -15.93% versus -15.80% control (worse by ~0.12 pp), while worst drawdown inside that defined window improved only ~0.06 pp. The whole-history max drawdown improvement therefore partly reflects the post-October-2022 path through March 2023, not a dramatic reduction in the 2022 Jan-Oct loss itself.
4. Fear Assist generated seven distinct CNN-assisted entries (same dates for A/B): 2022-05-18, 2022-10-05, 2022-10-19, 2025-03-25, 2025-04-10, 2025-04-24, and 2025-11-28. Several were followed by rapid buffered reversals: the May 18, Oct 5, Mar 25, and Apr 10 entries were reversed after 1, 5, 2, and 1 calendar days, respectively. This is an important whipsaw warning; no standalone CNN entry rule should be promoted.
5. Half-BIL target weight applied on 772 sessions; combined target weight applied on 811 sessions, with average full-period target BIL weight about 4.33%–4.35%. The underlying conditional allocation was 37.5% BIL in defensive state and 18.75% BIL in an early-active half-defensive state.
6. The $0.022 BIL distribution amount override dated 2022-03-01 did not affect the tested results because there were no BIL shares held on that ex-date. The 0.000 / 0.0215 / 0.022 sensitivity outputs were identical. Likewise, the corrected 2008-03-03 payable date (record 2008-03-05, payable 2008-03-11) had no portfolio effect because there were no BIL shares held on that ex-date.
7. The full cashflow ledger did affect methodology quality: it accrued dividends to prior-close holders on ex-date, tracked receivables, paid them on official payable dates, and reinvested at the payable-date close into current target holdings.

## Accounting and validation

All workflow steps passed, including download, BIL ledger construction, position-level simulation, and artifact upload. The engine validation passed:
- Rebalance-cost test.
- Prior-close dividend-entitlement test.
- Payable-date reinvestment-fee test.
- XLU split-neutrality test.
- All target/accounting weights sum to one; no negative weights or shares.
- NAV bridge maximum absolute residual: $4.66e-10.
- Independent NAV recalc maximum absolute residual: $2.33e-10.
- 234 unique BIL distribution dates; payable dates complete; one separately flagged $0.022 amount override; one separately flagged 2008 date correction.
- No terminal BIL receivables.

## Limitations

- DGS10 uses current FRED history with corrected H.15 publication timing, not a full ALFRED point-in-time vintage reconstruction.
- CNN uses the official graphdata endpoint, but historical revisions are possible and no point-in-time vintage history exists.
- The $0.022 BIL override and 2008 payable-date correction were not performance-relevant in this test because no BIL position was held on either ex-date.
- Fractional shares are allowed. No tax, bid-ask spread, market impact, custody fee, or interest on temporary cash/receivables is modeled.
- Backtest results are sensitive to model rules and path; this is a single historical test, not independent validation.

## Disposition and next work

- Keep the authoritative baseline candidates frozen. Do not promote the combined overlay to live rules.
- Treat B combined as a **risk-reduction challenger** worthy of independent holdout/robustness work, not as a proven improvement in long-run CAGR.
- Separate and attribute the sources of the B max-drawdown improvement: run an additional matched decomposition isolating DGS10-driven BIL substitutions, CNN-assisted entries, and their interaction around 2022-2023. Retain identical dates, signal rules, and 5 bps costs.
- Specifically test whether the drawdown improvement survives if CNN-assisted entries are disabled but Half-BIL is kept, and whether a less aggressive allocation (e.g. smaller IEF-to-BIL fraction) preserves risk benefit with less return drag. Treat these as new challengers, not replacements.
- Before any consideration of promotion, inspect results across all major drawdowns and a separate chronological holdout, and verify current price/DGS10/CNN vintage limitations.

## Reproducibility

- Run: https://github.com/kschuyler64-web/sp500-data/actions/runs/49610733748
- Artifact: `client-ready-ab-bil-explicit-cashflow-v1-49610733748`
- Artifact ID: `16914146538`
- GitHub artifact digest: `sha256:fc01ab00c4ed421d674772442e761e0a7f6926ce14b560a1e658a83d164e2d80`
- Price source SHA-256: `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`
- DGS10 SHA-256: `a7fd97300ceab88575e387043854d621e6bdfad10d8a31e70de268d02a8dd8f5`
- Official CNN CSV SHA-256: `0e4778bc665d62184a151fc558305ab09f736f06188d4418db1b306645346a6a`
- BIL cashflow ledger SHA-256: `5f235c0e38a32a6b499a72caa5eb7be26ea468c08c81cc2f2f220b5c1513dd27`
