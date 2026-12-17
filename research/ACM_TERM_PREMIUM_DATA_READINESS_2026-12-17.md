# NY Fed ACM 10-Year Term Premium Data Readiness — 2026-12-17

## Decision

**PASS WITH REVIEW.** The official New York Fed ACM workbook is publicly downloadable and contains a complete daily 10-year term-premium estimate series from 1961-06-14 through 2026-12-16. The source calendar differs from XNYS because the ACM series is based on Treasury-yield data. The as-of model panel maps each source observation to the next XNYS session open and carries forward the last available estimate on XNYS sessions without a new Treasury-calendar observation. No interpolation is used.

## Source and integrity

- Official NY Fed workbook: https://www.newyorkfed.org/medialibrary/media/research/data_indicators/ACMTermPremium.xls
- Original workbook SHA-256: 726f633a54664b4aa4e46961420ff209c69d4a0cadda68fa174ac735cb3f6464.
- Normalized ACM Daily CSV SHA-256: 61d03722eebd5af018d681c207ef8022e63b951f57d36906864da93410182b27.
- Workbook sheets: ACM Monthly and ACM Daily.
- Daily rows: 16,341, 1961-06-14 through 2026-12-16.
- ACMTP10 range: -1.6658 to +5.2802 percentage points.
- Post-2007 source rows: 4,994, 2007-01-02 through 2026-12-16.
- Audit run 50158018132; artifact 17164563426; ZIP SHA-256 ec210d2ac4cab430e850e91ee5a75317cc1354406ee9299f6b40de741e6eb1db.

## Calendar and availability handling

The 2007+ source has 38 XNYS sessions with no same-day ACM observation and 11 source dates outside XNYS. These reflect differences between Treasury-yield data availability and the equity-market calendar, not missing values in the source workbook. The source series has a maximum four-calendar-day gap.

- Preserve all source dates and values, including observations outside XNYS.
- Map each ACM observation to the next XNYS session open strictly after its source date.
- If multiple source dates map to the same next XNYS session (for example, the Thursday before Good Friday and Good Friday itself), use the latest source date.
- On XNYS sessions with no new ACM observation, carry forward the last available estimate and mark it stale.
- Maximum stale age in the model panel: four calendar days.
- Do not interpolate or fabricate estimates.

## What the series represents

The ACM model decomposes Treasury yields into expected future short rates and a term premium: the compensation investors require for bearing interest-rate risk. The 10-year term premium is a model estimate, not a directly observed market price. The NY Fed provides daily and monthly estimates for maturities from one to ten years. The NY Fed also states that these data are not official estimates of the Bank, its President, the Federal Reserve System, or the FOMC.

Sources:
- NY Fed Treasury Term Premia page: https://www.newyorkfed.org/research/data_indicators/term-premia-tabs
- NY Fed background article: https://libertystreeteconomics.newyorkfed.org/2014/05/treasury-term-premia-1961-present/

## Revision / point-in-time limitation

The workbook is a current historical snapshot, not a point-in-time vintage archive. ACM estimates are model-based and may be revised as the underlying model and yield data are updated. The screen is exploratory and cannot be treated as final real-time validation without historical vintages.

## Reproducibility

- Retrieval/audit: research/acm_term_premium_retrieve_audit.py; .github/workflows/acm-term-premium-audit.yml.
- Screen specification: research/ACM_TERM_PREMIUM_SCREEN_SPEC_2026-12-17.md.
- Screen script/workflow: research/acm_term_premium_incremental_screen.py; .github/workflows/acm-term-premium-incremental-screen.yml.
- Final screen run 50158387648; artifact 17163054859; ZIP SHA-256 cfd32441d51a6428186502548e76824134eb883efeb0c1fcc7c8d341ca85182e.
