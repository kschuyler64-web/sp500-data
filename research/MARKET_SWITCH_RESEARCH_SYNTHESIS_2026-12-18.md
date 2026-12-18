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
| SPY/XLP month-end 12m relative momentum, 100% SPY / 100% XLP | $987,451 | 12.166% | -35.572% | 0.811 | 29 | $8,220 | Highest wealth; drawdown too deep |
| **Market Switch Candidate C: month-end SPY/XLP signal, risk-off 75% IEF / 25% XLP** | **$870,548** | **11.460%** | **-19.482%** | **1.000** | **29** | **$7,601** | **Independently reproduced; best risk-adjusted challenger, but not promoted** |
| Candidate C + 50-day SMA two-close override | $441,195 | 7.726% | -19.167% | 0.856 | 134 | $30,973 | Reject; excessive churn and lost CAGR |
| SPY/XLP MACD(12,26,9) line > signal, two-close persistence | $376,044 | 6.866% | -50.631% | 0.484 | 363 | $68,757 | Reject; unstable and high turnover |
| SPY vs 75% IEF / 25% XLP defensive sleeve, daily 12m momentum, two-close persistence | $425,089 | 7.525% | -27.870% | 0.634 | 62 | $12,514 | Reject; materially weak CAGR |

Same-period buy-and-hold comparators:
- SPY: $698,937, CAGR 10.240%, max DD -55.089%, Sharpe 0.599.
- XLP: $574,987, CAGR 9.166%, max DD -32.399%, Sharpe 0.672.

## Key conclusions

1. Market Switch Candidate C is the strongest risk-adjusted challenger so far. Its independently reproduced daily NAV matched the primary implementation exactly ($0.00 maximum difference, zero state mismatches). It has higher full-sample Sharpe (1.000) and Sortino (0.929) than Candidate A or B, lower volatility, and a maximum drawdown close to Candidate B. It beats Candidate A in ending wealth and CAGR, but ends about $64.6k below Candidate B.
2. Candidate C's advantage is concentrated in the later period. Its 2017–2026 CAGR/Sharpe was 15.65%/1.255 versus Candidate B's 13.92%/0.942, but in 2007–2016 it lagged both A and B. In overlapping five-year windows, Candidate C's Sharpe exceeded Candidate B's in 74.3% of windows, but its CAGR exceeded B's in only 34.7%.
3. Candidate C's event profile is mixed. It was substantially worse than A/B in 2018 Q4 (-19.30% vs about -7% to -8%) and the 2025 correction (-10.64% vs +0.52%). This prevents promotion as a replacement.
4. A fixed 50-day SMA risk override improved 2018 and 2025 losses, but caused 134 switches, $31.0k fees, and reduced CAGR to 7.73%. Reject it; do not optimize moving-average lengths or confirmation counts.
5. The month-end 100% SPY / 100% XLP variant has the highest Market Switch ending wealth, but its -35.57% drawdown is too deep. MACD(12,26,9) and daily 75/25 defensive-blend signal variants failed decisively.
6. Candidate A and B remain frozen. Candidate C remains an independently verified research alternative, not a replacement. The next decision is whether its higher average risk-adjusted efficiency is worth retaining despite lower full-period wealth than B and weak 2018/2025 correction behavior.

## Data and accounting controls

- The prior five-ETF audit snapshot hash changed because the upstream release refreshed. The extractor stopped rather than silently accepting the new file.
- The refreshed release was explicitly pinned to SHA-256 `e1e8c9b2223e1253e593884ab57aef9045fba5f56a214c7fe5ac169768c4a799`.
- The refreshed snapshot adds seven sessions through 2026-12-14. Overlapping raw OHLC, volume, and split factors were unchanged; the IEF 2026-12-01 dividend action was newly populated.
- Yahoo adjusted-close history changed, but audited engines use split-adjusted raw close plus issuer distribution ledgers for total-return indices.
- XLP 2009-12-18 distribution is issuer-confirmed at $0.171410, not Yahoo's $0.249000. See `research/XLP_2009_DISTRIBUTION_RECONCILIATION_NOTE_2026-12-18.md`.
- All challenger NAV bridges passed with residuals below $1e-6. Candidate A/B independent second-implementation reconciliation passed. Candidate C's independent implementation matched every daily NAV exactly with zero allocation-state mismatches.

## Candidate C and guard follow-up

A further fixed test combined the month-end SPY/XLP signal with a 75% IEF / 25% XLP defensive destination. This is now **Market Switch Candidate C (research challenger only)**. It was independently reproduced with zero allocation-state mismatches and $0.00 maximum daily NAV difference versus a separately written implementation. Full-period metrics: $870,548 ending value, 11.460% CAGR, -19.482% max drawdown, 11.569% volatility, Sharpe 1.000, Sortino 0.929, 29 switches, $7,601 fees. It has a higher Sharpe than A/B and more ending wealth than A, but less ending wealth than B and a slightly worse max drawdown than B.

A fixed two-close SPY 50-day SMA override was tested and rejected: ending value fell to $441,195, CAGR to 7.726%, Sharpe to 0.856, switches rose to 134 and fees to $30,973, while max drawdown improved only marginally to -19.167%. It reduced 2018 Q4 and 2025 losses but surrendered too much compounded wealth. Do not optimize this guard.

Candidate C is regime-dependent. Its 2007–2016 CAGR was 7.56%, below Candidate A (8.94%) and B (9.96%); in 2017–2026 it rose to 15.53%, above A (13.22%) and B (13.81%), with a deeper drawdown than either. This is descriptive, not a true out-of-sample result, because C was discovered after reviewing the full period.

## Research decision and next step

Market Switch Candidate C is a credible alternative profile with stronger Sharpe/Sortino than A/B, but it has not clearly dominated Candidate B: its ending wealth is lower and its event losses in 2018 and 2025 were much worse. The 50-day guard repaired those events only by destroying long-term return. Do not continue optimizing this guard. Preserve Candidate C for consideration, but keep Candidate A/B frozen and unchanged.

Further Market Switch work should require a materially new economic hypothesis and be tested once, pre-registered, against both frozen candidates—not a large parameter grid.

## Primary files

- `research/MARKET_SWITCH_SPY_XLP_AUDITED_COMPARISON_2026-12-18.md`
- `research/MARKET_SWITCH_DEFENSIVE_BLEND_RESULTS_2026-12-18.md`
- `research/MARKET_SWITCH_MACD_TWO_CLOSE_RESULTS_2026-12-18.md`
- `research/MARKET_SWITCH_MONTHLY_MOMENTUM_RESULTS_2026-12-18.md`
- `research/MARKET_SWITCH_CANDIDATE_C_INDEPENDENT_AUDIT_2026-12-18.md`
- `research/MARKET_SWITCH_SMA50_GUARD_RESULTS_2026-12-18.md`
- `research/CANONICAL_PRICE_SNAPSHOT_REFRESH_2026-12-18.md`
- `research/audit/market_switch_spy_xlp_explicit_cashflow.py`
- `.github/workflows/candidate_a_qqq_full_audit.yml`

## Final month-end Market Switch workflow

- Run: 50375873610
- Artifact: 17262556489
- Price snapshot hash: `e1e8c9b2223e1253e593884ab57aef9045fba5f56a214c7fe5ac169768c4a799`


## Candidate C independent audit and 50-day guard

- Candidate C independently reproduced in workflow run 50376851722 (attempt 2), artifact 17261804656.
- 50-day guard test run 50377452971, artifact 17263635244.
- Candidate C independent daily NAV difference: $0.00; allocation mismatches: 0.
