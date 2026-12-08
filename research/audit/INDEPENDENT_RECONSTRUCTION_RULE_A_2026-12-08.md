# Independent Reconstruction — Rule A Candidate A + 100% QQQ Overlay

**Date:** 2026-12-08  
**Status:** All independent ledger-reconstruction checks passed; full audit remains subject to source-exception disposition.

## Purpose and method

This is an independent recalculation of reported portfolio statistics from the final saved daily portfolio ledger, trade/event ledger, distribution-entitlement ledger, and signal-reproduction check. It does **not** call or reuse the backtest engine. It independently recomputes ending value, CAGR, maximum drawdown, annualized volatility, Sharpe ratio, gross buys, gross sells, fees, allocation-state changes, NAV bridge, and distribution settlement status.

This is an independent verification of the saved ledgers and reported summary. It is not a second full portfolio simulation from raw market data.

## Audited run inputs

- GitHub Actions run: `48138440255`
- Artifact: `16203620629`
- Artifact ZIP SHA-256: `5caf45b9083d2dfd40cf87e06dd54b7fed7192bd3e61e8fe4af49713548ac1ef`
- Period: 2007-01-03 through 2026-12-03
- Observations: 5,012
- Initial capital: $100,000
- Trading cost: 5 bps per traded side
- Rebalancing: user-approved Rule A, state transitions only

## Reconstructed results

| Measure | Candidate A control | Candidate A + 100% QQQ |
|---|---:|---:|
| Ending value | $857,791.36 | $991,100.52 |
| CAGR | 11.3956% | 12.2065% |
| Maximum drawdown | -17.3169% | -19.2323% |
| Annualized volatility | 12.2568% | 14.1699% |
| Sharpe, rf=0 | 0.9462 | 0.8876 |
| Gross buys | $10,934,190 | $19,523,780 |
| Gross sells | $10,710,240 | $19,320,915 |
| Transaction fees | $10,822.22 | $19,422.35 |
| State changes | 30 | 43 |

The overlay finishes $133,309.16 (15.54%) above the unchanged Candidate A control, but with a deeper maximum drawdown, higher volatility, and lower Sharpe.

## Verification results

All 14 checks passed:

1. Ending values independently reproduced.
2. CAGR independently reproduced.
3. Maximum drawdown independently reproduced.
4. Annualized volatility independently reproduced.
5. Sharpe ratio independently reproduced.
6. Gross buys independently reconstructed.
7. Gross sells independently reconstructed.
8. Total fees equal 5 bps of gross buys plus gross sells.
9. Allocation-state changes independently reconstructed.
10. Daily NAV bridge remains within $0.000001.
11. No positive distribution entitlement remains unpaid.
12. No terminal dividend receivable remains.
13. All 239 overlapping completed monthly signal decisions reproduce the archived base and QQQ-lead decisions.
14. No partial December 2026 signal is emitted.

Maximum row-level difference between each trade's recorded fee and 5 bps of its notional is approximately $0.0000000000114. Maximum daily NAV bridge residual is approximately $0.000000000233.

## Important source qualification

The audited normalized QQQ input includes official Invesco distributions only. The two secondary-only Yahoo/third-party claims dated 2010-06-25 ($0.089) and 2011-12-27 ($0.049) are excluded pending direct issuer/SEC evidence. The 2020-09-21 Invesco issuer event absent from Yahoo is included. Both exclusions remain in the separate exception register.

## Reproducibility hashes

- Daily portfolio ledger: `018c5472f34c4504b314e33184350c8e037b2640d52aafa7d28ee065382080fd`
- Trade/event ledger: `068f3c7c20771816dd2cd3a59b292e8d23b96b65cc3ad491b528837eecd11e0e`
- Distribution-entitlement ledger: `66db5331ccb20aad5894600c7e24474e9e9b85f6d0a01f581c3c948689fb25ea`
- Independent reconstruction CSV: `ef3a2260abf91ba8cfcc331f3ca192cb7a65fa5ba30af45de74c96db15e446ee`
- Independent reconstruction script: `e034accb211302e2b7edfcf9c64f5716de4396179392d5358139fead1d0a0db1`

Permanent artifact archive:
`/Investment_Research/Independent_Audit_2026-12-08/Phase_2B_Final_OfficialOnly/`

**Conclusion:** The saved portfolio summary and ledger accounting reconcile independently. This does not remove the remaining QQQ source-evidence qualification or substitute for final audit sign-off.
