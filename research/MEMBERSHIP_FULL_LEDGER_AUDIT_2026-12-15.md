# Full Post-2019 Membership Ledger Review — Confirmed April 2019 Timing Error
Date: 2026-12-15

## Executive result

The archived post-2019 Wikipedia change table was extracted in full. It contains **155 event rows** dated 2019-01-18 through 2026-06-30, from Wikipedia revision **1361794875** (2026-06-30T03:37:58Z).

A row-by-row comparison of every one of the 155 rows against official S&P DJI releases is not yet complete. However, the full ledger exposed a confirmed effective-date error:

**Brighthouse Financial (BHF) was removed from the repository membership one trading session too early, on April 2, 2019. S&P DJI's official release says BHF was removed before the April 3 open. Dow (DOW) was correctly added before the April 2 open.**

The archived Wikipedia row combines the DOW addition and BHF deletion on April 2:
- 2019-04-02: add DOW; remove BHF.

The bridge replays all additions and removals grouped by event date and applies both actions on that date. There is no offset or separate effective date for the deletion. The resulting membership snapshot therefore has DOW but not BHF on April 2.

## Primary-source evidence

S&P DJI's March 26, 2019 release explicitly says:
- Dow Inc. would be added to the S&P 500 prior to the open on Tuesday, April 2.
- Brighthouse Financial would be removed prior to the open on Wednesday, April 3.

Official source:
https://press.spglobal.com/2019-03-26-Dow-Set-to-Join-S-P-500-and-S-P-100-Brighthouse-Financial-and-Trex-Company-to-Join-S-P-MidCap-400-Pitney-Bowes-and-Xenia-Hotels-Resorts-to-Join-S-P-SmallCap-600

This is not an interpretation based on trading volume or inferred close dates. The announcement explicitly gives two distinct effective dates.

## Exact frozen-release evidence

Snapshot used:
- `members.parquet` SHA-256: `bcae0361a39346ad3515603d6c57b7e12a1f307459f706d08ab6a0da44327c11`
- `membership_intervals.parquet` SHA-256: `bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa`
- `prices.parquet` SHA-256: `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`

Observed membership:
- BHF interval: 2017-08-07 to 2019-04-02 (end-exclusive).
- DOW interval: starts 2019-04-02.
- April 2 daily membership contains DOW but not BHF.
- BHF has regular-way price observations on April 2, April 3 and April 4. The membership exclusion is not explained by a lack of price data.

Correct membership under the official announcement:
- BHF remains included through April 2.
- DOW is included beginning April 2.
- BHF is removed beginning April 3.
- Both BHF and DOW are members on April 2.

## Isolated correction created

A separate correction process was added; the original published files are not overwritten.

Correction ID: `MEMBERSHIP_FIX_2019_04_02_BHF_V1`

Exactly one row is added:
- `(2019-04-02, BHF)`

No original membership row is removed or altered. The correction script:
- verifies the exact original input hashes;
- asserts BHF is absent on April 2 in the original;
- adds only BHF on April 2;
- asserts the symmetric difference between original and corrected membership snapshots is exactly that one row;
- rebuilds membership intervals using the dataset's trading calendar;
- asserts BHF's corrected end-exclusive interval becomes 2019-04-03.

The correction is a new versioned artifact, not a mutation of the original release. Workflow:
https://github.com/kschuyler64-web/sp500-data/actions/runs/49551787549

Source code:
- `research/membership_provenance/audit_dow_bhf_2019.py`
- `research/membership_provenance/build_bhf_2019_04_02_correction.py`
- `.github/workflows/audit-dow-bhf-membership.yml`
- `.github/workflows/build-bhf-membership-correction.yml`

## Full change-table extraction

- Extractor: `research/membership_provenance/extract_wiki_change_log.py`
- Workflow: https://github.com/kschuyler64-web/sp500-data/actions/runs/49551333571
- Artifact ID: 16884097968
- Source Wikipedia revision: 1361794875, 2026-06-30T03:37:58Z
- Post-2019 event rows: 155
- Date range: 2019-01-18 to 2026-06-30
- Annual row counts: 2019 23; 2020 20; 2021 20; 2022 21; 2023 18; 2024 19; 2025 21; 2026 13.
- Post-2019 CSV SHA-256: `d98e1762226bd3aacad148e713ea5be1a802ae5d5c9831573b9230f2b32d8e75`
- Full historical CSV SHA-256: `25ffc2f2a6594a187c699bf3a911ea4935a0d783c3204437cb4cf0cdcf3ec305`

Library copies:
- `/Investment_Research/wiki_change_log_post_2019_2026-06-30.csv`
- `/Investment_Research/wiki_change_log_full_snapshot_2026-06-30.csv`

## Additional audit observation

The archived change table is not a sufficient source of effective-date truth by itself. Its April 2 row compresses two changes with different effective dates into one date. The bridge applies both simultaneously. Therefore, the audit must validate each addition and deletion separately against S&P DJI's announcement, rather than treating a paired row as one event with one date.

This also means that the 155-row ledger is an event inventory, not a fully reconciled official record. Manual changes after June 30, 2026 are separately listed in `MANUAL_CHANGES` and must be audited as a second ledger.

## Disposition and downstream implications

- Confirmed: BHF's April 2, 2019 membership omission.
- Correction: isolated one-row addition; original files retained.
- No other membership changes are made in this update.
- The post-2019 membership series remains provisional pending full event-by-event review.
- Any breadth or constituent-level research that used the uncorrected April 2, 2019 membership snapshot has a one-member discrepancy on that single date. The known true-high/low series starts in 2010, so the one-day issue is within its date range and should be incorporated in a future corrected rebuild before that data is treated as fully audited.
- No strategy rules, Candidate A/B settings, allocation rules, or investment conclusions have been changed.

## Next audit priority

Continue checking every row in the 155-row event inventory, separately checking additions and deletions, then audit every manually entered post-June-2026 event. Record official source URLs and exact effective dates. Do not mark an event verified merely because the company names or current constituents match.
