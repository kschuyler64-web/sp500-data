# CBOE Index Put/Call Ratio Data Readiness — 2026-12-17

## Decision

**DATA GATE PASSED.** A continuous daily CBOE index-options put/call ratio series was retrieved from the official CBOE legacy CSV and dated daily JSON endpoint. The series has complete XNYS-session coverage across the joined source period. The model sample excludes the documented June 2012 volume-methodology break.

## Sources

- Legacy CSV: https://cdn.cboe.com/resources/options/volume_and_call_put_ratios/indexpc.csv
- Current dated daily JSON: https://cdn.cboe.com/data/us/options/market_statistics/daily/YYYY-MM-DD_daily_options
- CBOE data description / historical archive page: https://www.cboe.com/us/options/market_statistics/historical_data/
- Legacy CSV SHA-256: d619345a5ad883c5180ade2e04fd152b463991325bb2001851038b1ce5baa805.
- Combined normalized CSV SHA-256: 239179f6660c92c4a8674c6e70efb9334594dbb8020302538bf9d387e3953819.
- Raw daily JSONL SHA-256: c3ea9f51efcabd0da0ac04d00569d47f1130f054883dfc56755e781b8f880219.

## Coverage and integrity

- Legacy CSV: 3,253 rows, 2006-11-01 through 2019-10-04.
- Current API: 1,808 of 1,808 expected XNYS sessions succeeded, 2019-10-07 through 2026-12-15.
- Combined: 5,061 daily observations, 2006-11-01 through 2026-12-15.
- No duplicate dates, missing XNYS sessions, extra dates, zero ratios, or invalid ratio values.
- Ratio range: 0.35 to 3.50.
- The raw daily JSON archive contains 1,808 valid JSONL records.
- Final audit run 50151749354; artifact 17160698146; ZIP SHA-256 bd0a28d87c56cbe6b01234bc83ffae79425d68a69fc3fc8a6ae88140f91e261d.

## Methodology break and limitations

- CBOE's legacy file notes that index volume through 2012-05-31 was based on cleared OCC volume, while volume after 2012-05-31 is preliminary reported volume. The model therefore begins with trade dates on/after 2012-06-01 and calculates feature warm-up only from post-break observations.
- The legacy CSV ends 2019-10-04 and the current daily JSON endpoint begins 2019-10-07. There is no overlapping business day for a cross-source reconciliation. The series is contiguous on the XNYS calendar, but the source transition remains a methodological caveat.
- The series represents CBOE index-options activity, not all U.S. index-option trading.
- CBOE states that its convenience volume/put-call data are not guaranteed accurate.
- Daily trade-date ratios are treated as available only at the next XNYS session open after the trade date. This avoids look-ahead from end-of-day publication.

## Frozen feature specification

Only CBOE **INDEX PUT/CALL RATIO** was used; equity, total, and individual-index subseries were not tested.

1. Five-session trailing mean of the daily index put/call ratio.
2. Five-session absolute change: current ratio minus the ratio five trading sessions earlier.

No thresholds, z-scores, percentiles, alternate lookbacks, or subseries sweeps.

## Reproducibility

- Retrieval/audit script: research/cboe_index_put_call_retrieve_audit.py.
- Workflow: .github/workflows/cboe-index-put-call-audit.yml.
- Screen specification: research/CBOE_INDEX_PUT_CALL_SCREEN_SPEC_2026-12-17.md.
- Screen script: research/cboe_index_put_call_incremental_screen.py.
- Screen workflow: .github/workflows/cboe-index-put-call-incremental-screen.yml.
- Screen final run: 50152848164; artifact 17162556737; ZIP SHA-256 3c4c64f97523e3838cb9f92c61fe9f853dba51039c31e3be0789bdbe2cdabadd.
