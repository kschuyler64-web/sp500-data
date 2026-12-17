# CBOE VVIX Data Readiness — 2026-12-17

## Decision

**PASS WITH REVIEW.** CBOE's official VVIX history file is publicly downloadable and contains 5,169 daily observations from 2006-03-06 through 2026-12-16. The post-2007 model sample contains 5,019 observations and only two isolated one-session omissions relative to the XNYS calendar. The raw source remains unchanged; the daily as-of panel carries forward the last actually published close for exactly those missing sessions and flags the stale observation.

## Source and integrity

- Official CBOE history: https://cdn.cboe.com/api/global/us_indices/daily_prices/VVIX_History.csv
- Original source file SHA-256: 7ad47959e57548c4f1241c16b8c954df3da35dbf2b5aada061626e86f359d011.
- Normalized daily CSV SHA-256: 5c39fca761cf4f525247b91f388e82d66714b100c5a1d16c1fb69195348bb67a.
- 5,169 rows, 2006-03-06 through 2026-12-16; VVIX range 15.71–207.59.
- Post-2007: 5,019 rows, 2007-01-03 through 2026-12-16.
- Audit run 50155429680; artifact 17161559328; ZIP SHA-256 e405c821403486017c27187816db399101f2ce282073940af3ba15d1930a35b4.

## Missing-date review

Two post-2007 XNYS sessions are absent from the source:
- 2010-11-11
- 2013-05-13

These are isolated one-session omissions; no consecutive missing sessions or other post-2007 XNYS gaps were found. The source file is not altered and no VVIX value is fabricated. In the daily as-of panel only, the last published close is carried forward for the next session, with a stale flag.

## What VVIX measures

VVIX is the CBOE expected volatility of the 30-day forward price of VIX, derived from VIX options. It is a volatility-of-volatility measure, distinct from VIX spot level and the VIX/VIX3M term structure. The series reflects Cboe Options Exchange (C1) data rather than every venue trading VIX options.

Official source: https://www.cboe.com/tradable_products/vix/vvix/

## Availability

Treat each daily VVIX close as available only at the next XNYS session open after its trade date.

## Reproducibility

- Retrieval/audit: research/cboe_vvix_retrieve_audit.py; .github/workflows/cboe-vvix-audit.yml.
- Screen specification: research/CBOE_VVIX_SCREEN_SPEC_2026-12-17.md.
- Screen script/workflow: research/cboe_vvix_incremental_screen.py; .github/workflows/cboe-vvix-incremental-screen.yml.
- Screen run 50155677780; artifact 17164105195; ZIP SHA-256 0301188ca1c85ad4567378e8a5a7b378c889b4b6452f62583883b5c30778501e.
