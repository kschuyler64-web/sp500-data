# Market Switch Research Synthesis — 2026-12-18

## Scope

Current active research question: can a rules-based rotation between higher-risk and defensive ETF exposures improve long-term wealth versus SPY buy-and-hold while also improving on frozen Candidate A and Candidate B? Candidate A/B definitions are frozen and must not be changed. All final portfolio comparisons use 5 bps per traded side, the same pinned source snapshot, issuer distribution ledger, 2007-01-03 to 2026-12-14 window (5,019 sessions), next-session-open execution, and explicit distribution cashflow accounting. BIL is excluded.

## Frozen controls

| Candidate | Ending value | CAGR | Max drawdown | Sharpe rf=0 |
|---|---:|---:|---:|---:|
| Candidate A | $809,342 | 11.053% | -17.317% | 0.920 |
| Candidate B | $935,122 | 11.860% | -19.232% | 0.865 |

## Market Switch tests

| Challenger | Ending value | CAGR | Max drawdown | Sharpe rf=0 | Switches | Fees | Decision |
|---|---:|---:|---:|---:|---:|---:|---|
| SPY/XLP daily 12m relative momentum, two-close persistence | $913,558 | 11.730% | -33.440% | 0.795 | 67 | $16,746 | Beats SPY B&H; fails Candidate B risk/return hurdle |
| SPY/XLP month-end 12m relative momentum | $987,451 | 12.166% | -35.572% | 0.811 | 29 | $8,220 | Highest challenger wealth; fails Candidate B risk-adjusted hurdle |
| SPY/XLP MACD(12,26,9) line > signal, two-close persistence | $376,044 | 6.866% | -50.631% | 0.484 | 363 | $68,757 | Reject; unstable and high turnover |
| SPY vs 75% IEF / 25% XLP defensive sleeve, daily 12m momentum, two-close persistence | $425,089 | 7.525% | -27.870% | 0.634 | 62 | $12,514 | Reject; materially weak CAGR |

Same-period buy-and-hold comparators:
- SPY: $698,937, CAGR 10.240%, max DD -55.089%, Sharpe 0.599.
- XLP: $574,987, CAGR 9.166%, max DD -32.399%, Sharpe 0.672.

## Key conclusions

1. The month-end SPY/XLP 12-month relative-momentum switch is the strongest Market Switch tested. It beats SPY buy-and-hold on ending wealth, CAGR, and drawdown, and finishes $52,329 above Candidate B. However, its max drawdown is 16.34 percentage points deeper than Candidate B and its Sharpe is lower (0.811 vs 0.865). It is a higher-return/higher-drawdown alternative, not a superior risk-adjusted system.
2. The daily two-close SPY/XLP version has lower return than the month-end version and almost twice as many switches. It is not superior.
3. MACD(12,26,9) on the relative ratio is decisively poor even with two-close persistence: 363 switches, $68.8k fees, and a 6.87% CAGR. Close this branch; do not optimize MACD periods.
4. Using a 75% IEF / 25% XLP defensive destination with daily momentum sharply reduced return. Close this branch; do not optimize defensive weights.
5. Candidate B remains the strongest overall risk-adjusted model among tested candidates. It preserves substantially better drawdown control while producing nearly the same wealth as the best Market Switch variant.
6. Do not modify Candidate A or B. Do not promote a Market Switch challenger based solely on higher ending wealth.

## Data and accounting controls

- The prior five-ETF audit snapshot hash changed because the upstream release refreshed. The extractor stopped rather than silently accepting the new file.
- The refreshed release was explicitly pinned to SHA-256 `e1e8c9b2223e1253e593884ab57aef9045fba5f56a214c7fe5ac169768c4a799`.
- The refreshed snapshot adds seven sessions through 2026-12-14. Overlapping raw OHLC, volume, and split factors were unchanged; the IEF 2026-12-01 dividend action was newly populated.
- Yahoo adjusted-close history changed, but audited engines use split-adjusted raw close plus issuer distribution ledgers for total-return indices.
- XLP 2009-12-18 distribution is issuer-confirmed at $0.171410, not Yahoo's $0.249000. See `research/XLP_2009_DISTRIBUTION_RECONCILIATION_NOTE_2026-12-18.md`.
- All challenger NAV bridges passed with residuals below $1e-6. Candidate A/B independent second-implementation reconciliation passed. The Market Switch adapter itself has not yet been reproduced in a separate second implementation.

## Research decision and next step

The Market Switch branch has not produced a challenger that improves on Candidate B's risk-adjusted outcome. The month-end version remains the only one worth preserving as an alternate higher-return/higher-drawdown profile. Further parameter searches on daily MACD, daily persistence, or defensive weights are not justified.

Return focus to the frozen Candidate A/B system and its active research question. Any further Market Switch work should require a materially new economic hypothesis and be tested once, pre-registered, against both frozen candidates—not a large parameter grid.

## Primary files

- `research/MARKET_SWITCH_SPY_XLP_AUDITED_COMPARISON_2026-12-18.md`
- `research/MARKET_SWITCH_DEFENSIVE_BLEND_RESULTS_2026-12-18.md`
- `research/MARKET_SWITCH_MACD_TWO_CLOSE_RESULTS_2026-12-18.md`
- `research/MARKET_SWITCH_MONTHLY_MOMENTUM_RESULTS_2026-12-18.md`
- `research/CANONICAL_PRICE_SNAPSHOT_REFRESH_2026-12-18.md`
- `research/audit/market_switch_spy_xlp_explicit_cashflow.py`
- `.github/workflows/candidate_a_qqq_full_audit.yml`

## Final month-end Market Switch workflow

- Run: 50375873610
- Artifact: 17262556489
- Price snapshot hash: `e1e8c9b2223e1253e593884ab57aef9045fba5f56a214c7fe5ac169768c4a799`
