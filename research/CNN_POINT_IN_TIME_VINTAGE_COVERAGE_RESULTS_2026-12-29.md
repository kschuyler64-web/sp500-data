# CNN Point-in-Time Vintage Coverage Results — 2026-12-29

## Reproducible workflow

- Workflow: CNN point-in-time vintage reconstruction
- Corrected run: `52558889843`
- Job: `162620531745`
- Result: success
- Run URL: https://github.com/kschuyler64-web/sp500-data/actions/runs/52558889843
- Artifact ID: `18158479888`
- Artifact ZIP SHA-256: `29e266eb78f7372f0b2e1366014c47a26cfd673a2e296cd1e39c3a496283ed9c`
- The reconstruction uses immutable Git commits from `whit3rabbit/fear-greed-data`, their commit timestamps, and NYSE calendar close/next-open boundaries. It selects the latest archive snapshot committed after session D's close and before the next XNYS session's open, then takes session D's score from that exact snapshot.
- The corrected run extends the calendar through 2026-12-29 to ensure the 2026-12-28 session has a next-session open boundary.

## Coverage

- Full CNN overlap period requested: 2021-02-01 through 2026-12-28.
- XNYS sessions in that period: **1,484**.
- Immutable source commits found after the start date: **158**.
- Sessions with an eligible post-close / pre-next-open snapshot: **150**.
- Full-period coverage: **10.11%**.
- The eligible vintage history begins **2026-04-17** and ends **2026-12-28**.
- Within the shorter 2026-04-17 through 2026-12-28 interval, there are 176 XNYS sessions; 150 have eligible vintages (**85.23%** coverage), leaving 26 missing sessions.
- The source's historical score series begins in 2021, but its Git snapshot history does not provide a daily point-in-time record for most of 2021 through early 2026. Current historical values cannot safely fill those gaps because demonstrated revisions can cross the <=25 signal threshold.

## Revision comparison against current official endpoint

Across the 150 sessions with valid vintages:
- Exact vintage/current score matches: 1.
- Mean absolute revision versus current API history: **1.7337 points**.
- Maximum absolute revision: **12.8286 points**.
- Threshold-state flips at <=25: **4**.

Four historical sessions were <=25 in the contemporaneous archive snapshot but are above 25 in the current official endpoint:
- 2026-11-18: vintage 24.6077; current API 29.8857.
- 2026-11-27: vintage 24.8857; current API 29.4571.
- 2026-12-11: vintage 24.4571; current API 27.8.
- 2026-12-16: vintage 22.5714; current API 28.2.

For the 2026-12-11 example, the immutable snapshot was committed 2026-12-12 12:05:59 UTC, after the Friday session close and before the next XNYS open. This is a direct point-in-time record. The current official endpoint has since revised the score enough to change the proposed Extreme Fear signal.

For 2026-12-28:
- Contemporaneous snapshot score: 52.2857, commit 2026-12-29 04:31:59 UTC.
- Current official endpoint score at audit time: 50.7143.
- This is a revision, but not a threshold-state change.

## What this means for Candidate A/B research

1. The current official API and current third-party archive are not valid substitutes for point-in-time vintages.
2. The archive Git history is a credible source for a partial recent point-in-time reconstruction, but it is too sparse for the full 2021-2026 CNN-era retest: only 150 of 1,484 sessions have valid vintages.
3. The 150-session recent subset has 20 sessions at <=25. Four of those 20 would be suppressed if today's revised history were used instead of the contemporaneous vintage.
4. A performance comparison on the 150-session subset would have very low statistical power and could be dominated by a small number of episodes. It should not be used to accept or reject the overlay.
5. Do not fill the 1,334 missing sessions with current revised scores. That would reintroduce look-ahead bias.
6. The clean next step is prospective daily archival: capture the official CNN response after each completed XNYS close, timestamp it, hash it, and preserve it immutably before the next session opens. The daily Git snapshots can contribute to the partial recent history but do not solve the pre-April-2026 gap.

## Disposition

- Point-in-time revision risk: **confirmed and material**.
- Historical vintage coverage: **insufficient for full CNN-era backtest**.
- Recent 150-session vintage subset: suitable for diagnostics and shadow protocol validation only, not performance acceptance.
- CNN Extreme-Fear assist: remains untested against settled Candidate A/B using a sufficiently complete point-in-time sample.
- Candidate A and Candidate B: unchanged; no rule or allocation changes.
