# ALFRED Vintage Acquisition Instructions

This directory is the local input location for point-in-time KCFSI/NFCI exports. Raw data are not committed until provider terms and project retention requirements have been checked.

## Preferred automated acquisition

A keyless ALFRED graph endpoint has been identified and a reproducible acquisition script/workflow added:

- Script: `research/ai_discretionary_candidate_c/acquire_alfred_vintages.py`
- Workflow: `.github/workflows/alfred-pit-acquisition.yml`
- Endpoint: `https://alfred.stlouisfed.org/graph/alfredgraph.csv`

The script reads the official ALFRED download form's listed vintage dates, requests snapshots in small batches, validates every returned column header against the requested dates, and reconstructs observation-level real-time validity intervals. It saves both the wide vintage matrix and reconstructed tab-delimited series, with a SHA-256 manifest.

**Important status:** the script and workflow have been committed, but the workflow has not yet been observed running in GitHub Actions. Therefore no ALFRED vintages have yet been acquired, no reconstructed series have been validated, and no point-in-time event study has been completed. The reconstructed intervals must be checked against ALFRED's official "Observations by Real-Time Period" export before they are used for conclusions.

If the automated workflow does not run or fails, use the manual procedure below.

## Manual fallback exports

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

## Event-feature build

From the repository root, with the event ledger and matched-control file in `output/`:

```bash
python research/ai_discretionary_candidate_c/build_alfred_pit_event_features.py
```

Expected outputs:
- `output/alfred_pit_event_features.csv`
- `output/alfred_pit_coverage_summary.csv`

The feature builder uses a conservative date rule: a vintage's real-time start date must be strictly earlier than the decision date. This avoids assuming a same-day publication time. NFCI is ordinarily released Wednesday/Thursday for the preceding Friday; Friday decisions therefore use the already-published midweek vintage. KCFSI is monthly and only the latest prior release is eligible.

## Coverage and interpretation limits

- The first documented ALFRED release date is 2010-11-08 for KCFSI and 2011-05-25 for NFCI. Earlier observations in the current series history are not verified point-in-time values for this project.
- Do not splice STLFSI, STLFSI2, STLFSI3, and STLFSI4 into a single uninterrupted point-in-time series without explicit version controls.
- NFCI and STLFSI composites overlap conceptually; do not count them as independent confirmations without measuring dependence.
- The point-in-time sample is small. Use event-level paired comparisons, crisis-cluster uncertainty, and leave-one-crisis-out checks. Do not optimize thresholds or run multivariable searches.
- Do not advance to a full-portfolio challenger unless a stable incremental event-level effect appears.
- No output from this diagnostic is an allocation recommendation. It does not alter Candidate A or B.
