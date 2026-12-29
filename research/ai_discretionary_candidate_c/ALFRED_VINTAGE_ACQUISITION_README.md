# ALFRED Vintage Acquisition Instructions

This directory is the local input location for point-in-time KCFSI/NFCI exports. The files themselves are not committed until their provider terms and project retention requirements have been checked.

## Required exports

1. Open the ALFRED series download form:
   - KCFSI: https://alfred.stlouisfed.org/series/downloaddata?seid=KCFSI
   - NFCI: https://alfred.stlouisfed.org/series/downloaddata?seid=NFCI
2. Set observation range to the full available range.
3. Select all vintage dates when data were revised.
4. Choose output format **Observations by Real-Time Period**.
5. Choose zipped tab-delimited text.
6. Download and unzip. The archive contains a README and the data file.
7. Preserve the original archive and README. Copy the data file to:
   - `input/alfred_realtime/KCFSI.txt`
   - `input/alfred_realtime/NFCI.txt`
8. Record retrieval timestamp and SHA-256 checksums in the source manifest.

ALFRED's help explains that the real-time-period format provides the observation date, value, real-time period start date, and real-time period end date. The start date is the first vintage for which that value was the latest revision; the end date is the last vintage for which it remained current. This is the preferred format for joining values to historical decision cutoffs.

## Run

From the repository root, with the existing event ledger and matched-control file in `output/`:

```bash
python research/ai_discretionary_candidate_c/build_alfred_pit_event_features.py
```

Outputs:
- `output/alfred_pit_event_features.csv`
- `output/alfred_pit_coverage_summary.csv`

The script uses a conservative date rule: the vintage's real-time start date must be strictly earlier than the decision date. This avoids assuming a same-day publication time. NFCI is ordinarily released Wednesday/Thursday for the preceding Friday; Friday decisions therefore use the already-published midweek vintage. KCFSI is monthly and only the latest prior release is eligible.

## Important

- Do not substitute current revised FRED downloads for the ALFRED vintage exports.
- The first documented ALFRED release date is 2010-11-08 for KCFSI and 2011-05-25 for NFCI. Earlier observations in the current series history are not verified point-in-time values for this project.
- Do not splice STLFSI, STLFSI2, STLFSI3, and STLFSI4 into a single uninterrupted point-in-time series without explicit version controls.
- No output from this diagnostic script is an allocation recommendation. It does not alter Candidate A or B.
