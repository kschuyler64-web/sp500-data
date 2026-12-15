# DGS10 H.15 Release-Time Availability Correction — 2026-12-15

**Status: Timing correction implemented.** The prior next-calendar-day DGS10 availability mapping was too early for some close-based signals.

## Official publication timing

The Federal Reserve's H.15 Selected Interest Rates release is published at **4:15 p.m. ET** on business days, after the regular U.S. equity market close at 4:00 p.m. ET. It is not published on holidays or when the Board is closed.

The release dated 2026-12-14 includes Treasury constant-maturity observations through 2026-12-11. The release dated 2026-12-11 includes observations through 2026-12-10. Thus the 2026-12-11 DGS10 observation was not available at the 2026-12-14 equity close; it was released at 4:15 p.m. ET on December 14.

Special closures are also handled:
- 2018-12-05: the Federal Reserve postponed scheduled statistical releases to 2018-12-06.
- 2025-01-09: scheduled releases were postponed to 2025-01-10.

## Corrected point-in-time convention

For a DGS10 observation dated T:
1. Assign its H.15 release date to the next Federal business day after T.
2. Because H.15 is released after the equity close, make the observation usable only at the close of the next XNYS session after the H.15 release date.
3. At a completed month-end signal, use only the latest DGS10 observation available by that month-end close.
4. Compare that as-of observation with the value 65 XNYS sessions earlier.

Do **not** use observation_date + 1 calendar day as the availability date. For a Friday observation, this could allow Monday's close-based signal to use the value before Monday's 4:15 p.m. ET H.15 release.

## Impact on the half-IEF/BIL challenger

Matched preliminary screening run before the correction:
- Candidate A half-BIL challenger: $895,449 ending value, 11.8741% CAGR.
- Candidate B half-BIL challenger: $1,031,345 ending value, 12.6861% CAGR.
- 752 BIL defensive sessions.

Corrected H.15 availability run, including special Board closures:
- Candidate A half-BIL challenger: $890,346 ending value, 11.8413% CAGR.
- Candidate B half-BIL challenger: $1,025,468 ending value, 12.6531% CAGR.
- 772 BIL defensive sessions.

The corrected mapping reduced ending value by about 0.57% versus the premature-lag run for each candidate and reduced CAGR by about 0.033 percentage points. It changed 10 completed month-end 13-week rising/falling flags; only one of those months was a base risk-off month: **December 2011**. The corrected mapping classified the 13-week yield change as +0.02 pp (rising), versus -0.09 pp under the old mapping, so the half-BIL defensive substitution applied for that month.

Latest daily as-of difference:
- Premature mapping at 2026-12-14 close: 2026-12-11 observation, 4.88%, 13-week change -0.07 pp.
- Correct mapping at 2026-12-14 close: 2026-12-10 observation, 4.93%, 13-week change +0.10 pp.
- The latest completed month-end signal remains 2026-11-30. At that date both mappings indicated a positive 13-week yield change, and the monthly base strategy was risk-on, so no defensive BIL allocation was triggered.

## Corrected implementation

- Script: `research/dgs10_yield_trend_defensive_bil_half_substitution_corrected_release_screen.py`
- Workflow: `.github/workflows/dgs10-h15-release-corrected-half-bil-screen.yml`
- Final successful run including special closures: `49564885833`
- Workflow URL: https://github.com/kschuyler64-web/sp500-data/actions/runs/49564885833
- Artifact ID: `16892323196`
- Artifact SHA-256 digest: `73b0adfeb172800bd7588c51098f6928c230228effa916426d576e6467371b25`
- Code commit: `b13f6a9dd1148c571646e89e296585c571f53246`
- The corrected 2×2 combined ablation uses the same H.15 release convention: run `49565263891`, report `COMBINED_CNN_EXTREME_FEAR_DGS10_HALF_BIL_2X2_ABLATION_REPORT_2026-12-15.md`.

## Disposition

The next-calendar-day DGS10 mapping is superseded and must not be used in new tests. The corrected H.15 availability convention is the project standard for close-based DGS10 signals. Current FRED history is still not a full ALFRED point-in-time vintage reconstruction; if the combined strategy survives explicit-cashflow testing, obtain vintage/release-date data before promotion.
