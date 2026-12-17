# CBOE SKEW Index Data Readiness — 2026-12-17

## Decision

**PASS WITH REVIEW.** CBOE's official SKEW history file is publicly downloadable and covers 1990-01-02 through 2026-12-16. The post-2007 portion contains 5,016 observations and only five isolated one-session omissions relative to the XNYS calendar. The raw source remains unchanged; the model as-of panel carries forward the last actually published value for exactly those missing sessions and flags the stale observation. A 13-calendar-day gap occurs in 2000, before the model sample.

## Source and integrity

- Official CBOE history: https://cdn.cboe.com/api/global/us_indices/daily_prices/SKEW_History.csv
- Source file SHA-256: 1ec2fb82681a3281fc7bc18ab97e47ffadfa43f1b25940d7e482ffde65e10746.
- Normalized daily CSV SHA-256: a918b97b1786f7416c23351a71b98fa424d2ae30f4d127265e9b8a32d5cd059e.
- 9,292 rows, 1990-01-02 through 2026-12-16; SKEW range 101.23–183.12.
- Post-2007: 5,016 rows, 2007-01-03 through 2026-12-16.
- Audit run 50154198949; artifact 17161958111; ZIP SHA-256 43ac28247284e813f4caa264f4d4f6ed0c85f613b1ca6e2c2b4c6ad67c150154.

## Missing-date review

Five post-2007 XNYS sessions are absent from the source:
- 2011-02-09
- 2017-09-14
- 2018-12-03
- 2019-07-05
- 2024-11-29

These are five isolated one-session omissions; no consecutive missing sessions or other post-2007 XNYS gaps were found. The source file is not altered and no SKEW value is fabricated. In the daily as-of panel only, the last published close is carried forward for the next session, with a stale flag. The one 13-calendar-day gap (2000-09-19 to 2000-10-02) is before the 2007 model sample.

## What SKEW measures

CBOE's white paper defines SKEW from the risk-neutral skewness of 30-day S&P 500 log returns, calculated from SPX option prices. A higher SKEW means more negative implied skewness and greater weight in the left tail; SKEW is not itself a direct crash probability. Sources:
- CBOE SKEW white paper: https://cdn.cboe.com/resources/indices/documents/SKEWwhitepaperjan2011.pdf
- CBOE explanation: https://www.cboe.com/insights/posts/dawn-of-a-new-era-brings-on-the-existence-of-skew/

## Methodology-change risk

CBOE's July 17, 2025 consultation results said the Index Committee considered a SKEW methodology modification appropriate and would continue analysis. CBOE then issued a second consultation on October 5, 2026, proposing a new methodology and a historical restatement beginning January 22, 2013. That consultation stated results were expected in November 2026 and that any effective date would be announced at least two weeks in advance. In the official sources checked for this assessment, no final implementation/effective-date notice was located as of 2026-12-17. This creates a material future-revision risk: if adopted, the post-2013 history could be recalculated while earlier history remains on the current methodology.
- 2025 consultation results: https://cdn.cboe.com/resources/release_notes/2025/Consultation-Results-Regarding-Proposed-Changes-to-the-Cboe-SKEW-Index-SKEW-.pdf
- 2026 consultation: https://cdn.cboe.com/resources/release_notes/2026/Consultation-Regarding-Proposed-Changes-to-the-Cboe-SKEW-Index-Part-2.pdf

## Availability

Treat each daily SKEW close as available only at the next XNYS session open after its trade date. This avoids using an end-of-day value before it could be known.

## Reproducibility

- Retrieval/audit: research/cboe_skew_retrieve_audit.py; .github/workflows/cboe-skew-audit.yml.
- Screen specification: research/CBOE_SKEW_SCREEN_SPEC_2026-12-17.md.
- Screen script/workflow: research/cboe_skew_incremental_screen.py; .github/workflows/cboe-skew-incremental-screen.yml.
- Final screen run 50154712844; artifact 17162529230; ZIP SHA-256 eac5760212f63491a4b14d497fe447036495ef882997cf86e9429fd6a2bccfa6.
