# CNN Fear & Greed Official Endpoint Validation — 2026-12-15

**Disposition: Use CNN's official graphdata endpoint for future tests and operational snapshots.** The third-party archive remains useful as a historical cross-check but is not the preferred input.

## Endpoint and coverage

- Official endpoint: https://production.dataviz.cnn.io/index/fearandgreed/graphdata/2021-02-01
- Raw API points in the audit snapshot: 1,477.
- Daily unique dates after retaining the latest timestamp per date: 1,476.
- Date range: 2021-02-01 through 2026-12-15.
- Duplicate date groups: 1.
- The third-party archive contains 1,474 daily rows and stops at 2026-12-11.

## Archive versus official endpoint

- 1,474 dates were common to both sources.
- 1,473 daily scores matched exactly.
- One mismatch crossed the Extreme Fear threshold:
  - Date: 2026-12-11
  - Third-party archive: **24.457** (Extreme Fear, <=25)
  - Official CNN endpoint: **27.8** (Fear, >25)
- The official endpoint also supplies 2026-12-14 and 2026-12-15, which were absent from the archive snapshot.
- On 2026-12-14, the client-ready model state was MONTHLY_RISK_ON, so the 12/11 score mismatch did not create or veto an early-entry signal in the tested period.

## Timing and use

The research loader maps each daily CNN observation to the next XNYS session and uses only an exact prior-XNYS-session observation. Missing or stale readings disable the assist for that session rather than forward-filling.

The endpoint can update intraday: the audit observed multiple points for 2026-12-15, and the latest value changed during the morning. Therefore:
- Save the raw JSON response and its SHA-256 for every run.
- Retain the latest timestamp per date.
- Do not treat an intraday value as a finalized daily observation until the daily observation has completed.
- For a close-based signal, use the prior XNYS session's reading, not the current session's intraday value.

## Reproducibility

- Audit script: `research/audit_cnn_fear_greed_archive_vs_official_api.py`
- Workflow: `.github/workflows/audit-cnn-fear-greed-official-api.yml`
- Successful run: `49566405649`
- Artifact ID: `16892539025`
- Artifact SHA-256 digest: `9cf6da77145f7afccfb91a5e50d7a2a61c50e834a96d74a081bdedb557036dc7`
- Official endpoint response was saved in the audit artifact; future research workflows now use `research/audit/build_cnn_official_api_csv.py` to preserve the raw response and produce a daily CSV.
- The explicit-cashflow 2x2 workflow uses the official API, not the third-party archive.

## Limitations

CNN's public graphdata endpoint is not a point-in-time vintage service. Historical values may be revised, and the endpoint is not a documented licensed data feed. Preserve every raw response snapshot and do not claim point-in-time historical availability beyond the conservative next-session mapping.
