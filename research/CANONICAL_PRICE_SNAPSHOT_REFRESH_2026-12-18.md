# Canonical Price Snapshot Refresh — 2026-12-18

## Why the prior audit workflow stopped

The existing independent audit extractor pinned the upstream five-ETF Parquet to SHA-256:

`2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`

When the audit workflow was rerun on 2026-12-18, the upstream release no longer matched that hash. The extractor correctly stopped before running any portfolio calculations. This was a data-version change, not a model failure.

## New pinned snapshot

The client-ready daily report had frozen an earlier Parquet SHA-256 of `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`. The upstream release was refreshed again before this audit could run. A new extraction probe identified the current upstream SHA-256 as:

`e1e8c9b2223e1253e593884ab57aef9045fba5f56a214c7fe5ac169768c4a799`

The upstream file was last modified 2026-12-18 02:31:57 UTC and is 237,221,302 bytes. The extractor is now pinned to this newly observed hash while still limiting the portfolio window to 2026-12-14. The portfolio period 2007-01-03 through 2026-12-14 contains 5,019 common XNYS sessions.

## Controls

- The extractor checks the full Parquet SHA-256 before exporting any prices.
- The audit run now exports the 2026-12-14 snapshot and re-runs both Candidate A and Candidate B in the same explicit-cashflow engine and independent second implementation.
- The SPY/XLP Market Switch challenger uses that exact same price CSV, issuer distribution ledger, portfolio dates, and 5 bps per-side accounting.
- Candidate A and Candidate B rules remain frozen. BIL remains excluded from the Market Switch universe.
- The earlier 2026-12-03 results remain historical and must not be silently mixed with the refreshed 2026-12-14 results.

## Reproducibility note

The source hash, date range, common-session count, and all output hashes are captured in the new workflow artifact. If the upstream Parquet changes again, the audit must stop and require explicit source review rather than automatically accepting a new file.
