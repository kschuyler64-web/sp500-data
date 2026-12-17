# CBOE VIX / SPY Realized-Variance Data Readiness — 2026-12-17

## Decision

**PASS WITH REVIEW.** The official CBOE VIX history file is publicly accessible and complete on every XNYS session in the SPY model sample. The file also contains 34 additional calendar dates that are not XNYS sessions (mostly U.S. market holidays). Those extra dates are preserved in the raw source but excluded from the SPY-aligned model panel.

## Source and integrity

- Official CBOE history: https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv
- Original source SHA-256: 402538483cd50855371517550f0af31fdc036a1ee2659d251b4fbe5bc20ece35.
- Full normalized CSV SHA-256: 3cbf3f8d8dea83daf587f92a88a7bacc149c9e48711757e36f0448db73bf656a.
- XNYS-only model CSV SHA-256: 60a26903e3a6a8a523d1323c05df862f041c0dba1d413ca35c1d7084edb3ac65.
- 9,339 rows, 1990-01-02 through 2026-12-16; VIX range 9.14–82.69.
- Post-2007: 5,055 source rows; 5,021 XNYS sessions, 2007-01-03 through 2026-12-16. No missing XNYS sessions.
- 34 non-XNYS dates (mainly holidays) are excluded from the SPY-aligned model panel. The full raw file and their values remain preserved.
- Audit run 50156795416; artifact 17163648041; ZIP SHA-256 d9537de3f5a66bb085f9430f58de888a0c5db77bfee0313cafdf686854551633.

## Independent cross-check attempt

A separate attempt to compare CBOE VIX with FRED VIXCLS timed out at the public FRED host. No FRED values were used. CBOE remains the primary source. The VIX model therefore uses only the official CBOE series restricted to XNYS dates.

## Feature construction

- VIX is CBOE's 30-day implied volatility index derived from SPX options.
- Compute 21-session annualized SPY realized variance from adjusted-close log returns: rolling sample variance multiplied by 252.
- Compute VIX-implied annualized variance: (VIX close / 100)^2.
- VRP proxy = implied variance minus trailing realized variance.
- Model features: five-session trailing mean of the VRP proxy and five-session absolute change.
- VIX close and matching realized variance are available to the model at the next XNYS session open after the trade date.

This is an implied-minus-trailing-realized variance spread, not a pure ex-ante variance risk premium: the realized component is historical, not future realized variance.

## Limitations

- CBOE history is a current snapshot; no separate historical revision archive is supplied.
- The CBOE file contains 34 non-XNYS dates; those values are not used in the SPY-aligned model.
- FRED cross-check timed out and is not part of the validation.
- VIX reflects CBOE SPX option market data, not every venue or all market participants.

## Reproducibility

- Retrieval/audit: research/cboe_vix_retrieve_audit.py; .github/workflows/cboe-vix-audit.yml.
- Cross-check attempt: research/cboe_vix_fred_crosscheck.py; .github/workflows/cboe-vix-fred-crosscheck.yml.
- Screen specification: research/CBOE_VIX_REALIZED_VARIANCE_SCREEN_SPEC_2026-12-17.md.
- Screen script/workflow: research/cboe_vix_vrp_incremental_screen.py; .github/workflows/cboe-vix-vrp-incremental-screen.yml.
- Final screen run 50157056846; artifact 17164720612; ZIP SHA-256 4653fc1c1a00c0eff4bcf09dba0ed231f0274dec259769e43e5f1d6ce54b108e.
