# CNN Fear & Greed Historical Revision and Point-in-Time Vintage Audit — 2026-12-29

## Why this audit matters

The current third-party archive and the current CNN graph-data endpoint agree on almost every overlapping daily value. That agreement does **not** establish that today's historical series is the same series an investor could have observed at the time. The archive repository retains daily file snapshots in Git history, allowing a direct test for revisions.

## Current archive versus current official endpoint

GitHub Actions run:
- Workflow: CNN current archive versus official endpoint audit
- Run ID: `52558223865`
- Job ID: `162618268944`
- Result: success
- Run URL: https://github.com/kschuyler64-web/sp500-data/actions/runs/52558223865
- Artifact ID: `18160506365`
- Artifact SHA-256: `057ee571f6ec93abed795273b087cb00af9bdd5b97490a6822b9297f111b4f93`

Raw-source hashes:
- Current archive CSV SHA-256: `89ce01dc61c0c69ed729161d09568ed688848f88d3d05219490964a2613514e7`
- Official CNN API response SHA-256: `1169fbce913295cb6ea22ce241cf89991516e5b7a9192fe89e45d939416443d2`

Coverage and agreement:
- Official endpoint raw points: 1,486; after selecting the latest point per date: 1,485 dates.
- Archive raw rows: 1,485; one exact duplicate row removed, leaving 1,484 dates.
- Matched dates: 1,484; API-only date: 2026-12-29; no archive-only dates.
- 1,483 of 1,484 matched scores agree within 1e-8.
- One discrepancy remains on 2026-12-28: archive 52.285714 versus official endpoint 50.714286 (absolute difference 1.571429).
- No score differences cross the <=25 Extreme Fear threshold in this current-vintage comparison.
- No rating-category mismatches.
- The official endpoint had two same-date points on 2026-12-29 (both 51.228571, neutral); the audit preserved both in a duplicate-point file and used the latest per-date point for daily comparison.
- The previously identified 2026-12-11 discrepancy is no longer present in the current archive/API comparison: both now show 27.8 (fear).

## Direct proof of historical revision

The archive's Git history contains a snapshot committed at:
- Commit: `2e6bcba4cb7f7fd7d57c1f47738c68c1b80b67f2`
- Commit timestamp: 2026-12-12 12:05:59 UTC
- Commit message: `data: refresh CNN fear & greed (2026-12-12)`
- File path at that revision: `fear-greed.csv`

That contemporaneous file records:
- 2026-12-11 score **24.4571428571429**, rating **extreme fear**.

The archive's later snapshot committed at:
- Commit: `055f3e841f1c75aa79fabcc6149471b12461ab3e`
- Commit timestamp: 2026-12-29 04:31:59 UTC
- Commit message: `data: refresh CNN fear & greed (2026-12-29)`

That later file records:
- 2026-12-11 score **27.8**, rating **fear**.

The current official endpoint also reports 27.8 for 2026-12-11.

Therefore, the historical score changed from 24.4571 to 27.8 after the original observation date. Critically, this revision crosses the proposed <=25 entry-assist threshold. A backtest using today's current historical series would classify 2026-12-11 differently from the contemporaneous archive snapshot available after the Friday close.

This is not a theoretical concern. It is a demonstrated threshold-state revision.

## Implication for the CNN Candidate A/B test

Do **not** run the CNN assist backtest using only today's current archive or today's current official API history. Doing so would introduce retrospective data revisions into a rule whose entire purpose is to make a point-in-time decision.

The archive's daily Git snapshots provide a promising point-in-time reconstruction source. For each XNYS session D, the proposed reconstruction should:
1. Retrieve all archive-file commits and their immutable commit timestamps.
2. Retrieve the file content at each commit SHA (never use the moving `main` URL for historical reconstruction).
3. Verify the commit snapshot timestamp is after the close of session D and before the next XNYS session opens.
4. For the next-session decision, use the value for session D from the latest eligible snapshot available before the next session's opening.
5. If no eligible snapshot contains D, mark the signal missing; do not substitute a later revised value.
6. Preserve every commit SHA, commit timestamp, file SHA-256, raw file, selected daily score, and as-of mapping in the research manifest.
7. Compare the point-in-time reconstructed series with current CNN endpoint history and quantify every revision, especially threshold-crossing revisions.

The commit series may not contain a snapshot after every trading session or before every next open. Coverage must be measured rather than assumed. The rule should be tested only on dates with valid point-in-time observations; do not fill gaps with current revised data.

## Current disposition

- Current archive versus current API: high agreement, but one Dec 28 discrepancy remains.
- Historical revision: **confirmed**; the Dec 11 value changed from 24.4571 (Extreme Fear) to 27.8 (Fear).
- Threshold impact: **confirmed**; the revision changes the <=25 signal from true to false.
- Point-in-time archive Git history: promising candidate for reconstructing available values, subject to full commit-coverage and timing audit.
- CNN Extreme-Fear assist: **not backtested yet** using valid point-in-time vintages.
- Candidate A and Candidate B: unchanged and remain the only controlling models.
- No live allocation or strategy rule changed.
