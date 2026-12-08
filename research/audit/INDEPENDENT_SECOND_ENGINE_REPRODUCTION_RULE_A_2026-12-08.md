# Independent Second-Engine Reproduction — Rule A Candidate A + 100% QQQ

**Date:** 2026-12-08  
**Status:** Passed  
**Purpose:** Independently reproduce the full daily portfolio path from the same pinned raw price/action snapshot and official-only issuer distribution ledger using a separate implementation.

## Inputs

- Official-only five-ETF daily OHLC/action snapshot, SHA-256: `96b28d03acfbf0f5044a2de74bc938965b7825c0c15f8dce345c8a8984585bd9`.
- Official-only issuer distribution input: 611 records; SHA-256: `b3adbfb69679abb862982906085373df388102234886a1226739a409c1642757`.
- Primary GitHub Actions audit run: `48138440255`; artifact `16203620629`.
- Primary artifact ZIP SHA-256: `5caf45b9083d2dfd40cf87e06dd54b7fed7192bd3e61e8fe4af49713548ac1ef`.
- Independent engine source: `audited_portfolio_engine.py`; SHA-256 `cd4a58b3ebcb97c4e4912e023d74b572688f44066356a3595adbaad019142c5e`.
- Independent validation bundle: ZIP SHA-256 `dab9df4031c74ebbe1b2938a623383b783f27634a7b4bc5f2655d3f6b45470e8`.

## Results

Both implementations cover the same 5,012 XNYS sessions, 2007-01-03 through 2026-12-03, and independently implement the frozen Candidate A + 100% QQQ overlay under user-approved Rule A and 5 bps per traded side.

| Comparison | Candidate A control | Candidate A + 100% QQQ |
|---|---:|---:|
| Maximum daily equity difference | $0.00000000140 | $0.00000000524 |
| Mean daily equity difference | $0.00000000038 | $0.00000000038 |
| Maximum daily return difference | 0.000000000050 | 0.000000000050 |
| Maximum daily fee difference | $0.000000000058 | $0.000000000058 |
| Maximum cash difference | $0.000000000044 | $0.000000000100 |
| Maximum receivable difference | $0.000000000050 | $0.000000000050 |
| Allocation-state mismatches | 0 | 0 |
| Ending-value difference | $0.000000000815 | $0.000000000349 |

Maximum share-ledger difference for SPY, QQQ, IEF, and XLP is approximately (5.0 \times 10^{-11}) shares.

## Independent signal reproduction

- Monthly signal overlap: 239 completed months.
- Valid base-signal months: 229; the first 10 in-sample months have unavailable 10-month lookback in both implementations.
- Base-signal mismatches: 0.
- QQQ-versus-SPY RSI leadership mismatches: 0.
- Maximum difference in 10-month SPY/XLU total-return ratio change: (4.11 \times 10^{-15}).
- Maximum difference in 14-month RSI: SPY (3.27 \times 10^{-13}); QQQ (4.83 \times 10^{-13}).

The raw SPY/XLU total-return ratio index levels are scaled differently by the two implementations, but the 10-month percentage-change signal is the same to floating-point precision. The RSI values also match to floating-point precision.

## Conclusion

A second, separate portfolio implementation reproduces the full daily equity curves, returns, fees, holdings, cash, receivables, state transitions, and monthly decisions within numerical precision. This materially strengthens confidence in the audited engine and its reported preliminary results.

The independent second-engine code and all comparison outputs are archived in the Library at:
`/Investment_Research/Independent_Audit_2026-12-08/Phase_2B_Final_OfficialOnly/`

This confirms implementation reproducibility; it does not independently certify the external source records or constitute a live-investment assurance.
