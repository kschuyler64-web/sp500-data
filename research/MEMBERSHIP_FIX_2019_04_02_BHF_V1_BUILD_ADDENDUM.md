# BHF Correction Build — Successful Versioned Output and Snapshot Semantics
Date: 2026-12-15

## Build status

The isolated corrected membership build completed successfully in GitHub Actions:
https://github.com/kschuyler64-web/sp500-data/actions/runs/49552047687

Artifact ID: 16885552574
Artifact SHA-256: `c92273e6b3f88903d8688c1dd7da77d6e4444ff531844bfe1a88df02a44b1f54`

## Important implementation detail

The first correction-build attempt failed its validation because it treated `members.parquet` as a daily membership table. It is actually a **sparse event-snapshot table**. The canonical interval builder's semantics are that an interval ends at the next snapshot date, not the next trading session. The corrected script now reproduces `build_intervals()` exactly.

The successful correction:
1. Adds BHF to the April 2, 2019 snapshot, when DOW was already included.
2. Inserts an April 3, 2019 snapshot copied from the April 2 composition without BHF.
3. Rebuilds all intervals using the same sparse-snapshot and next-snapshot end-exclusive convention.
4. Asserts the only interval difference is BHF's end date, moving from April 2 to April 3.
5. Leaves the original source files and release untouched.

## Exact results

- Original BHF interval: `[2017-08-07, 2019-04-02)`
- Corrected BHF interval: `[2017-08-07, 2019-04-03)`
- April 2 corrected snapshot: 506 membership lines.
- April 3 inserted snapshot: 505 membership lines.
- The corrected interval delta contains only BHF's old and new interval rows.
- No other membership interval changed.

## Corrected artifact outputs

- `members_corrected_v1.parquet`
- `membership_intervals_corrected_v1.parquet`
- `correction_patch.csv`
- `membership_interval_delta.csv`
- `corrected_bhf_interval.csv`
- `corrected_snapshot_member_counts.csv`
- `manifest.json`

The manifest records the immutable input hashes and the output hashes. Corrected Parquet files and the manifest were separately uploaded to the personal Library under `/Investment_Research/`. The original Parquet files remain preserved.

## Research implication

This one-session membership error is now corrected in an isolated, reproducible version. The original 2019–2026 membership bridge is not yet fully audited. The next step is to test other same-date paired events where the addition and deletion may have different official effective dates, then rebuild any affected downstream breadth outputs from corrected membership intervals without changing the original versions.
