# Independent Audit — Explicit Cashflow and Execution Accounting Policy

**Subject:** Leading Candidate A with 100% QQQ-when-leading overlay  
**Status:** Approved and frozen by user on 2026-12-08  
**Initial capital:** $100,000  
**Portfolio period:** 2007-01-03 through 2026-12-03  
**Trading cost:** 5 bps per traded side on every purchase and sale  
**Scope:** This policy changes accounting/data treatment only; it does not change signals, allocations, or the frozen testing protocol.

## 1. Historical signal rules remain unchanged

- Candidate A monthly SPY/XLU ratio: compare completed month-end ratio with its value 10 completed months earlier.
- The ratio lookback starts at the in-sample portfolio start, preserving the original convention. First valid signal month-end is 2007-11-30; execution is 2007-12-03.
- Risk-on when ratio is strictly higher; otherwise defensive.
- Defensive allocation: 75% IEF / 25% XLP.
- In risk-on months, compare 14-month monthly Wilder RSI of QQQ and SPY. QQQ strictly greater means 100% QQQ; otherwise 100% SPY.
- RSI warm-up remains the original two years before the portfolio start. A full-history RSI calculation may be used as a diagnostic to verify initialization convergence, but must not replace the frozen two-year convention.
- All ordinary signals are completed month-end observations and execute at the next common XNYS session open.
- Before the first valid Candidate A signal, preserve the original initial 100% SPY state.

## 2. Price basis and split treatment

The pinned canonical Parquet OHLC is split-adjusted and dividend-excluded, not original as-traded historical denomination.

For portfolio execution:
- Reconstruct historical as-traded OHLC from the canonical split-adjusted OHLC using the cumulative split factor.
- XLU's 2-for-1 split on 2025-12-05 is within the portfolio window. Multiply pre-split XLU OHLC by 2 to restore pre-split as-traded price denomination; do not alter post-split prices.
- Track actual share count in as-traded units and double XLU shares on the 2025-12-05 split date.
- QQQ's 2-for-1 split on 2000-03-20 predates the portfolio period; no QQQ split event occurs within the portfolio ledger.
- Do not apply split adjustments twice. Preserve both normalized source OHLC and reconstructed as-traded execution OHLC as separate fields.

For signal total-return indices:
- Build a sequential point-in-time total-return index from split-adjusted close and issuer distribution amounts converted to the same split-adjusted share basis.
- On XLU, multiply pre-2025-12-05 issuer distributions by 0.5 for this split-adjusted signal series.
- Do not use a modern retrospectively adjusted close series as the only signal source. Preserve the issuer-ledger-derived total-return index and compare it with provider adjusted close as a reconciliation diagnostic.

## 3. Initial investment

- At the first portfolio session, 2007-01-03, invest the $100,000 initial capital in 100% SPY at the actual reconstructed as-traded opening price.
- Record this as an explicit INITIAL_PURCHASE trade in the transaction ledger.
- Charge 5 bps on the initial SPY purchase.
- The initial fee is paid from the $100,000 capital, so the initial post-trade NAV is lower by the fee; the initial investment is not assumed to be free.
- Use fractional shares to avoid artificial whole-share cash drag.
- Mark the portfolio at the first session close and include the first day's open-to-close movement. Do not hard-code the first day's return to zero.
- Do not use a December 2006 signal to change the initial allocation; preserve the original in-sample convention that begins with 100% SPY and only starts acting on the first valid in-sample Candidate A signal in December 2007.

## 4. Distribution entitlement, receivable, payment, and reinvestment

- Distribution entitlement is determined by shares held at the prior session close immediately before the ex-dividend date.
- On the ex-date, accrue a dividend receivable equal to entitled shares multiplied by the issuer-reported per-share distribution amount, converted to the same as-traded share basis.
- The receivable remains in NAV even if the ETF position is sold on or after the ex-date and before the payable date.
- On the issuer-reported payable date, convert the receivable into cash.
- At that session's close, reinvest available distribution cash into the portfolio's then-current target allocation, pro rata across its current target ETF weights. Charge 5 bps on the reinvestment purchase notional.
- If the payable date is not a trading session, reinvest at the next XNYS close.
- Unpaid receivables are not available to fund purchases at the monthly rebalance open. They remain separately recorded until paid.
- Temporary distribution cash and receivables earn zero interest. This is an explicit, conservative convention; there is no BIL/SGOV/cash-proxy allocation.
- If a payable date falls after the end of the backtest, retain the receivable in terminal NAV.
- Preserve fractional shares and all receivable/cash movements. Do not double count the distribution in both adjusted price and cashflow accounting.

## 5. Rebalance execution and trading costs

### Rule A — user-approved state-transition-only rebalancing

- Rebalance only when the discrete model allocation state changes. The possible states are 100% SPY, 100% QQQ, and defensive 75% IEF / 25% XLP.
- If a completed month-end signal selects the same state already held, make no trade. Do not reset the existing holdings to exact target percentages.
- Within a continuing state, holdings and portfolio weights drift naturally with relative asset performance. There is no monthly, quarterly, or calendar-based rebalance.
- On entry into the defensive state, transition the investable portfolio to 75% IEF / 25% XLP. Thereafter allow the IEF/XLP weights to drift until the next state change.
- On exit from the defensive state, transition to 100% SPY or 100% QQQ as determined by the unchanged model rules.
- On a QQQ-to-SPY or SPY-to-QQQ leadership change, rotate at the next common XNYS open. Do not wait for or impose a separate rebalance schedule.
- Unpaid dividend receivables are excluded from investable NAV at an opening rebalance.
- Distribution cash is settled at the close of the first XNYS session on or after its payable date, then reinvested at that close into the current state's target ETF weights with a 5-bps purchase fee. This invests new cash; it does not reset or rebalance the existing positions.
- Calculate buys and sells by ETF, record gross buy notional and gross sell notional separately, and charge 5 bps on each side of every trade.
- Transaction costs are charged on gross traded notional: 0.0005 × (gross buys + gross sells).
- For a fully invested 100% SPY-to-100% QQQ rotation, gross turnover is approximately 200% of NAV and the cost is approximately 10 bps of NAV, not 5 bps.
- Solve target holdings after costs so that post-cost invested NAV reconciles to the target weights at the transition. Any numerical residual is recorded as cash, not silently discarded.
- Report gross turnover (buys + sells) and one-way turnover (half of gross for fully funded transitions) as separate fields.
- No terminal liquidation fee is charged because terminal positions are marked to market, not sold.

## 6. Daily NAV reconciliation

For every session:

NAV = market value of ETF shares + cash + dividend receivables.

Record:
- Beginning shares and cash.
- Split share adjustments.
- Distribution ex-date entitlement and receivable.
- Opening market value by ETF.
- Buys, sells, and transaction costs.
- Closing share counts and market values.
- Distribution payments and reinvestment purchases.
- Ending cash and receivables.
- Ending NAV and portfolio weights.

The daily accounting bridge must reconcile:
Beginning NAV + market P&L + distribution accruals/payments - transaction costs = Ending NAV,
with split events having zero economic P&L.

## 7. Issuer distribution hierarchy and unresolved QQQ events

- SPY/XLU/XLP: State Street records.
- IEF: iShares/BlackRock records.
- QQQ: Invesco records, supplemented only by separately flagged secondary-source events where the official API ledger is incomplete.
- QQQ 2010-06-25 $0.089 and 2011-12-27 $0.049 appear in some secondary dividend histories but are absent from Invesco's issuer ledger, have no verified record/payable dates, and do not reconcile as additional distributions with the issuer/SEC quarterly totals and ETFIQ's issuer-aligned history. Exclude them from signal and portfolio cashflow inputs unless direct issuer/SEC evidence later establishes them. Preserve them in the separate secondary-source exception ledger.
- QQQ 2009-12-18 amount conflict and 2020-09-21 issuer-only event remain explicit reconciliation exceptions.
- SPY 2021-12-17 and XLP 2009-12-18 amount conflicts remain explicit.
- IEF 2026-12-01 issuer event missing from Yahoo is included from the issuer ledger.
- XLU pre-split distribution amounts are converted to the correct share basis.

## 8. Synthetic test coverage and current status

The accounting primitives and Rule A state-transition behavior have automated coverage. The historical run is preliminary; passing a workflow does not itself establish full audit sign-off.

### Passed
- Eight accounting-core primitive tests passed in GitHub Actions run `48133494584`: initial purchase cost; two-sided rotation cost; ex-date entitlement; ex-date buyer exclusion; distribution reinvestment fee; XLU split value neutrality; total-return index distribution treatment; NAV inclusion of receivables.
- Two Rule A integration tests passed in workflow `48136823980`: repeated signals selecting the current state cause no rebalance; a subsequent state change triggers the rebalance; and a payable date coinciding with a state-transition open is settled only at the close, with the prior-close ex-date holder retaining the receivable and the cash reinvested at close.
- The preliminary full-period daily NAV bridge has maximum absolute residual approximately $0.0000000002 and zero rows above $0.000001.
- The final workflow validates every initial purchase, rebalance, and distribution-reinvestment fee at exactly 5 bps of that trade's notional; maximum row-level residual is approximately $0.0000000000114.
- An independent reconstruction from the saved ledgers reproduces ending value, CAGR, drawdown, volatility, Sharpe, gross buys/sells, fees, state changes, NAV bridge, distribution settlement, and signal decisions; all 14 checks passed.
- No terminal unpaid receivables remain in the final official-only run.

### Still required before final audit sign-off
1. Independent reconstruction of all performance metrics from the archived daily and event ledgers.
2. Formal disposition or explicit audit qualification of the two provisional QQQ special distributions and remaining issuer-versus-provider exceptions.
3. Final reconciliation of distribution accrual, payment, reinvestment, and terminal receivable records.

The final official-only full-period run and independent ledger reconstruction are complete. The remaining source-exception disposition and final audit review prevent an audit-passed conclusion.

## 9. Audit limitations and approval status

The accounting policy, including Rule A, was approved by the user on 2026-12-08. The full historical run has been executed as a preliminary audit run after 11 synthetic tests passed. It is not yet an audit-passed performance result: issuer-versus-provider distribution exceptions remain documented, and the full run still requires independent reconstruction and final sign-off. Any deviation from this policy must be recorded as a versioned change and must not silently overwrite the original exploratory results.
