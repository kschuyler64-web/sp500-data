# CBOE Equity Put/Call Ratio Data Readiness — 2026-12-18

## Decision

**DATA GATE PASSED.** The official CBOE legacy Equity Volume and Put/Call Ratio CSV and the previously audited official daily-options JSON archive provide a continuous daily CBOE Equity put/call ratio series for the audited XNYS sample.

## Sources and coverage

- Legacy CBOE CSV: https://cdn.cboe.com/resources/options/volume_and_call_put_ratios/equitypc.csv
- Current daily options JSON: https://cdn.cboe.com/data/us/options/market_statistics/daily/YYYY-MM-DD_daily_options
- Legacy CSV: 3,253 rows, 2006-11-01 through 2019-10-04; SHA-256 2e73b05586b558d6763c8ab110edf9ee8bc1989384bd2b568da93dc80aa29349.
- Current API: 1,808 rows, 2019-10-07 through 2026-12-15; raw JSONL SHA-256 c3ea9f51efcabd0da0ac04d00569d47f1130f054883dfc56755e781b8f880219.
- Combined: 5,061 rows, 2006-11-01 through 2026-12-15; SHA-256 95dd869cf3fcddcecc3746a35cf63d5f298a5ac82a84e719d8b37c051ace3b70.
- Combined series has no duplicate dates, no missing/extra XNYS sessions, and no invalid/nonpositive ratio values. Ratio range 0.32 to 2.40.
- Model sample begins 2012-06-11, the date CBOE's legacy file says Equity Volume began including only equity option products and excluding exchange-traded products. Pre-break data are excluded.
- Legacy source ends 2019-10-04 and daily JSON begins 2019-10-07; no overlapping business date exists for direct cross-source reconciliation.

## Audit

- Audit script: research/cboe_equity_put_call_retrieve_audit.py.
- Workflow: .github/workflows/cboe-equity-put-call-audit.yml.
- Audit run: 50318501328; artifact 17234334805; ZIP SHA-256 bb232c391e6d4b0b3083280697622ca52b761242460c07afd1784eabdc6af5eb.

## Caveats

- CBOE says its convenience volume/put-call data are not guaranteed accurate.
- The daily API raw payload is reused from the already-audited index put/call history. Only the EQUITY PUT/CALL RATIO field is extracted for this test.
- The legacy-to-current API source transition has no overlap day; the combined series is contiguous on the XNYS calendar but not cross-validated on the same date.
- This is an exchange-reported options-volume ratio, not a complete measure of all U.S. equity-option activity.
