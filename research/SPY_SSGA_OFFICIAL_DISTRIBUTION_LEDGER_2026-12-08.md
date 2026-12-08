# SPY State Street Official Distribution Ledger — 2026-12-08

## Retrieval

The manual State Street schema-probe workflow succeeded (run 48077013864, artifact 16174812522). The endpoint returned HTTP 200 and a JSON array of 136 distribution records.

## Source and schema

- Source: State Street public ETF historical-distributions JSON endpoint.
- Ticker: SPY.
- Fields: exDate, recordDate, dividend, payableDate, shortTeamCapital, longTeamCapital.
- Coverage: 136 unique ex-dates, 1993-03-19 through 2026-09-18.
- The raw response is newest-first; normalized CSV is oldest-first.
- No missing ex-dates, amounts, duplicate ex-dates, or nonpositive amounts.
- Issuer dividend amounts are preserved to six decimal places as USD per share. Capital-gain fields are retained separately as metadata and are not added to the dividend amount.

## Integrity hashes

| File | SHA-256 |
|---|---|
| Probe artifact ZIP | 0e9f6d8e4688ceb9cab7f22e97f7a159348e8b6467390eaebcf2e2dc5d18ef63 |
| Raw issuer JSON | 885ef8f37a93f79e21f1c752126981787ceb62c9c161bfff2bbdb45d34323051 |
| Normalized CSV | 4f273344ea5f183ce460f934e1a3afa6c072a02dfb7f61e2d4e219e8509e4c94 |
| Probe manifest | 26647540375f979472fa93ebb8023098b5d035f5b400aeb7d99033b96278a9f9 |

## Preservation and caveat

The normalized CSV, raw issuer response, manifest, and probe ZIP are preserved in the ChatGPT Library under /Investment_Research/. A reproducible retrieval/normalization script and manual workflow have been committed to the GitHub fork, but that dedicated full-ledger workflow has not yet been dispatched. This normalized ledger was derived from the successful raw probe artifact.

## Next validation

Compare issuer dates and amounts with the canonical Parquet corporate-action rows, confirm split-adjustment basis and coverage, and reconcile the QQQ and SPY ledgers before running the explicit cashflow engine. This report does not represent a completed backtest or a change to Leading Candidate A.
