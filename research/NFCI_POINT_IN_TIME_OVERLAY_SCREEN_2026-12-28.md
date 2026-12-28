# Point-in-Time NFCI Overlay Screen — Settled Candidates A and B

**Date:** 2026-12-28  
**Status:** CALCULATED exploratory challenger; no model change or adoption.  
**Sample:** 5,012 common sessions, 2007-01-03–2026-12-03; $100,000; 5 bps per traded side.

## Controls preserved

Settled Candidate A retains its monthly SPY/XLU adjusted-close ratio (10 completed months), 100% SPY risk-on / 75% IEF + 25% XLP defensive allocation, and existing 4% running-low rebound / 1% buffered reversal / vol20-declining-3d early-entry state machine. Candidate B inherits A and uses 100% QQQ during monthly risk-on when monthly Wilder RSI(14) of QQQ is greater than SPY. No baseline rules were changed.

## Point-in-time NFCI

ALFRED vintage data came from GitHub Actions run [52344640242](https://github.com/kschuyler64-web/sp500-data/actions/runs/52344640242), artifact 18070448813 (ZIP SHA-256: `bcf613b65e24a757a76675f5f3cd7b1354c628f01484551eb33f0f6afa8571eb`). The extracted long file contains 813 weekly vintages. Each session uses the latest Thursday vintage available on or before that date; the 50-week mean uses only the 50 observations visible in that vintage. First complete 50-week mean: 2012-05-10. Latest vintage used: 2026-12-03.

Signal: NFCI > its point-in-time 50-week average means relative tightening. NFCI <= the average means easing. This is a relative signal, not an absolute positive-NFCI threshold.

## Overlay definitions

- **Exit-only:** when the base candidate is fully monthly risk-on and NFCI > 50-week average at close, move to 75% IEF / 25% XLP next open. No NFCI re-entry; latch clears only when the base candidate itself enters its defensive monthly regime.
- **Bidirectional:** same exit trigger; re-enter the base candidate's current risk-on target at next open when NFCI <= 50-week average, but only while the base candidate remains risk-on. If the base model itself becomes defensive, its own state machine takes authority.
- Existing early-entry states are not overridden by either NFCI overlay.

## Results

| Model / variant | Ending NAV | CAGR | Max DD | Volatility | Sharpe rf=0 | Fees | Weight transitions |
|---|---:|---:|---:|---:|---:|---:|---:|
| Candidate A baseline | $1,005,837 | 12.29% | -17.32% | 12.73% | 0.979 | $20,669 | 88 |
| A + NFCI exit-only | $452,073 | 7.87% | -18.82% | 10.26% | 0.794 | $14,065 | 89 |
| **A + NFCI bidirectional** | **$1,009,067** | **12.31%** | **-17.32%** | **11.62%** | **1.062** | **$31,520** | **113** |
| Candidate B baseline | $1,158,628 | 13.09% | -19.24% | 14.58% | 0.921 | $32,797 | 101 |
| B + NFCI exit-only | $496,903 | 8.38% | -18.82% | 10.64% | 0.814 | $16,422 | 92 |
| **B + NFCI bidirectional** | **$1,137,675** | **12.99%** | **-16.29%** | **13.19%** | **0.996** | **$40,745** | **122** |

Bidirectional variant versus baseline:
- A: ending NAV +$3,230 (+0.32%); CAGR +0.018 pp; max DD unchanged; volatility -1.11 pp; Sharpe +0.083. Fees +$10,851; transitions +25.
- B: ending NAV -$20,952 (-1.81%); CAGR -0.104 pp; max DD improves 2.95 pp; volatility -1.39 pp; Sharpe +0.076. Fees +$7,948; transitions +21.
- Bidirectional overlay: 18 exits, 12 re-entries, 5 base-defensive latch clears; 527 sessions latched.
- Exit-only overlay remained latched 1,653 sessions (33% of the full sample), including long post-2020 and 2023–24 periods, and materially damaged compounding. It is rejected.

## Accounting

Baseline NAVs reproduce the established $1,005,837 / $1,158,628 results to less than one dollar. Explicit raw OHLC, restored XLU pre-split share basis, issuer-official distributions, prior-close ex-date entitlement, payable-date reinvestment, and 5-bps costs were used. 557 issuer-official distribution records were in the portfolio window. Maximum NAV bridge residual across all six arms: 4.66e-10; zero rows exceeded $0.000001.

## Input hashes

- Five-ETF OHLC/actions CSV: `96b28d03acfbf0f5044a2de74bc938965b7825c0c15f8dce345c8a8984585bd9`
- Issuer distributions CSV: `5dd44cf016568388f7e28a2475975a7f01f6c39ebc800ca46484795be6e3cb50`
- ALFRED NFCI long CSV: `e2721fcf6103205203b85214274a7d3376882d5c37ff8ad54b8177f668c5cd71`
- Test script SHA-256: `607adc1d33ef5ad129915f63b3fd8b81da01e37d5dda5bda6035ed300e6afa6b`

## Disposition

Exit-only NFCI is rejected. The bidirectional 50-week overlay remains an exploratory challenger: it improves Sharpe for both candidates and Candidate B drawdown, but increases costs/turnover and slightly reduces Candidate B ending wealth. No out-of-sample validation or adoption is claimed. Next useful validation is a predeclared prospective shadow period with no parameter tuning.
