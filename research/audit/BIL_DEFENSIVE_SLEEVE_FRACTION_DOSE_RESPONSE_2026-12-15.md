# BIL defensive-sleeve dose-response — 2026-12-15

## Purpose and setup

This sensitivity takes the explicit-cashflow audit from run 49610733748 and varies only the fraction of the 75% IEF defensive sleeve substituted with BIL. It preserves the exact underlying monthly state paths, CNN-assisted/volatility-assisted early-entry state machine, 4% rebound condition, 1% buffered reversal, DGS10 H.15 timing, CNN prior-session availability, price inputs, dividend entitlement/payable/reinvestment accounting, and 5 bps per traded side.

Fractions tested: 0%, 25%, 50%, 75%, and 100% of the 75% IEF sleeve. Thus a 25% sleeve substitution means 18.75% of total portfolio BIL in the pure defensive state; 50% means 37.5%; 75% means 56.25%; and 100% means 75%.

## Replication check

The 0% and 50% substitution cases reproduced the explicit-cashflow audit CONTROL, HALF_BIL_ONLY, FEAR_ASSIST_ONLY, and COMBINED cases, respectively. Terminal wealth discrepancies were below five cents on portfolios of roughly $0.9–$1.1 million; CAGR, maximum drawdown, and Sharpe discrepancies were at or below numerical rounding precision. NAV bridge residuals were below $7e-10. This confirms the sensitivity replay retained the audited cashflow engine and portfolio path.

## Candidate B dose response

### CNN Fear Assist disabled

| IEF sleeve replaced by BIL | Ending value | CAGR | Max drawdown | Sharpe (rf=0) |
|---:|---:|---:|---:|---:|
| 0% | $1,064,336 | 12.8678% | -19.2416% | 0.9123 |
| 25% | $1,044,568 | 12.7596% | -18.6826% | 0.9081 |
| 50% | $1,023,550 | 12.6423% | -18.1343% | 0.9026 |
| 75% | $1,002,607 | 12.5232% | -17.5950% | 0.8961 |
| 100% | $981,749 | 12.4022% | -17.0650% | 0.8888 |

Without CNN assist, larger BIL substitutions reduce drawdown in a reasonably monotonic fashion, but progressively reduce ending wealth, CAGR, and Sharpe. This is a straightforward return/risk tradeoff rather than a free improvement.

### CNN Fear Assist enabled

| IEF sleeve replaced by BIL | Ending value | CAGR | Max drawdown | Sharpe (rf=0) |
|---:|---:|---:|---:|---:|
| 0% | $1,100,156 | 13.0592% | -19.3024% | 0.9214 |
| 25% | $1,085,380 | 12.9810% | -18.1705% | 0.9190 |
| 50% | $1,069,085 | 12.8935% | -17.0346% | 0.9154 |
| 75% | $1,052,683 | 12.8042% | -16.6643% | 0.9109 |
| 100% | $1,036,186 | 12.7131% | -16.6643% | 0.9056 |

Compared with Candidate B control (no CNN assist, no BIL substitution):
- 25% sleeve substitution + CNN: +$21,044 ending value (+1.98%), +0.1132 percentage points CAGR, maximum drawdown improved 1.0711 pp, Sharpe +0.0067.
- 50% sleeve substitution + CNN: +$4,749 (+0.45%), +0.0257 pp CAGR, maximum drawdown improved 2.2070 pp, Sharpe +0.0031.
- 75% sleeve substitution + CNN: -$11,653 (-1.10%), -0.0636 pp CAGR, maximum drawdown improved 2.5773 pp, Sharpe slightly lower.
- 100% sleeve substitution + CNN: -$28,150 (-2.65%), -0.1547 pp CAGR; maximum drawdown is the same as the 75% substitution, while ending wealth and Sharpe are worse. On this sample, 100% is dominated by 75%.

The 25% sleeve substitution is therefore a potentially interesting balanced challenger: in this history it improved both CAGR and max drawdown versus B control when paired with CNN Fear Assist. It is not an established optimum, and the full-period comparison is an in-sample result. The 50% variant is a stronger drawdown-reduction alternative with a smaller CAGR improvement. Carry both forward rather than selecting one from the same sample.

## Candidate A interpretation

Candidate A's full-sample maximum drawdown remains the 2011 drawdown at every tested BIL fraction, since this maximum occurred before the CNN overlap period and during a risk-on state. Therefore no BIL substitution reduced Candidate A's full-history maximum drawdown. Larger BIL substitutions reduce full-period CAGR and Sharpe, although they improved performance metrics within the post-2021 CNN-overlap period. This is not a reason to add BIL to Candidate A.

## Important limitations

- Daily observations repeat quarterly/monthly signals; this sensitivity inherits path-dependent, serially correlated behavior.
- A more severe max-drawdown statistic can change because the date of the trough changes, not only because a specific correction's peak-to-trough loss improves.
- The earlier 2018 Q4 and 2022 Jan-Oct event windows were mixed; the full-history B max-drawdown improvement from the original combined 50% setting was partly due to the subsequent path through March 2023.
- DGS10 current history is not a complete ALFRED vintage reconstruction; the H.15 release timing is corrected. CNN historical revisions remain possible.
- No tax, spread, market impact, custody cost, or interest on temporary cash/receivables is modeled. Fractional shares are permitted.
- This remains a challenger sensitivity, not a live allocation recommendation.

## Disposition

Keep Candidate A and B frozen. Retain Candidate B + CNN with 25% and 50% IEF-sleeve substitution as two distinct challenger sizes for a predeclared chronological holdout and major-drawdown review. Do not tune fractions further on this same holdout. Before any promotion, test these two sizes on a later untouched period or a rolling-origin design, and separately attribute contributions from CNN entries, DGS10/BIL substitutions, and their interaction.

## Files and reproducibility

- Source audit: [explicit-cashflow run 49610733748](https://github.com/kschuyler64-web/sp500-data/actions/runs/49610733748)
- Exact audit artifact ID 16914146538; digest sha256:fc01ab00c4ed421d674772442e761e0a7f6926ce14b560a1e658a83d164e2d80.
- Local sensitivity outputs: `fractional_bil_dose_response_results.csv` and `fractional_bil_reconciliation.csv`. The replay script is local-only and uses a fixed extracted-artifact directory; it must be parameterized before becoming a permanent repo script.
