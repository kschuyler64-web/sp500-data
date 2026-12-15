# Corporate-Action Membership Audit Update — 2026-12-15

## Newly completed checks

This update supersedes the unresolved status of the Arconic and Apartment Income REIT (AIRC) spin-off timing questions in the first addendum.

### 1. Arconic Corp (ARNC), April 2020 — interval consistent with S&P spin-off policy

Frozen release membership interval:
- `ARNC-202308`: 2020-04-01 through 2020-04-05 (end-exclusive 2020-04-06)
- `HWM` (Howmet): remains in the S&P 500.

Extracted membership snapshots include ARNC on April 1 and April 3, then no longer include it on April 6. Price data has ARNC trading regular-way on April 1, April 2, April 3, April 6 and later dates.

S&P DJI's April 1, 2020 company-specific announcement states the spin-off transaction was completed April 1, Howmet remained in the S&P 500, and Arconic Corp was added to the S&P SmallCap 600 before the April 6 open:
https://press.spglobal.com/2020-04-01-Arconic-Set-to-Join-S-P-SmallCap-600

S&P DJI's published U.S. equity index spin-off policy says a spin-off security is added to all indices where its parent is a constituent on the ex-date at a zero price, and an ineligible spin-off is removed after at least one day of regular-way trading:
https://www.spglobal.com/spdji/en/documents/methodologies/methodology-sp-equity-indices-policies-practices.pdf

The observed interval (April 1 to April 6) is consistent with the transaction/ex-date and the later SmallCap 600 placement. No mismatch is identified. The official company-specific release does not itself spell out the temporary S&P 500 holding period; the policy supplies the general rule.

### 2. Apartment Income REIT (AIRC), December 2020 — interval consistent with S&P spin-off policy

Frozen release membership interval:
- `AIRC`: 2020-12-15 through 2020-12-20 (end-exclusive 2020-12-21)
- `AIV`: S&P 500 member through December 20.
- `TSLA`: S&P 500 member beginning December 21.

Extracted membership snapshots show AIRC and AIV together on December 15, then Tesla on December 21. Price data shows AIRC regular-way trading beginning December 15.

S&P DJI's December 11, 2020 announcement states the AIV spin-off was expected to complete after the December 14 close, AIV would be replaced by Tesla in the S&P 500 before the December 21 open, and AIRC would enter the S&P MidCap 400 on December 21:
https://press.spglobal.com/2020-12-11-Tesla-Set-to-Join-S-P-500-100-Apartment-Income-REIT-to-Join-S-P-MidCap-400

The temporary S&P 500 interval beginning on the ex-date (December 15) and ending when AIRC moved to the MidCap 400 (December 21) is consistent with S&P DJI's general spin-off policy. No mismatch is identified.

### 3. Fortrea (FTRE), July 2023 — direct announcement match

S&P DJI's June 28, 2023 announcement explicitly identifies FTRE as an S&P 500 addition on July 3 and deletion on July 6, when it joined the S&P SmallCap 600:
https://press.spglobal.com/2023-06-28-Fortrea-Holdings-and-PHINIA-Set-to-Join-S-P-SmallCap-600

The repository's manual changes use July 3 and July 6. Direct match.

### 4. Fox Corp / Twenty-First Century Fox, March 2019 — resolved

See `MEMBERSHIP_PROVENANCE_AUDIT_ADDENDUM_2026-12-15.md`. This was not an error; ticker identities and the one-day overlap match the explicit S&P DJI announcement.

## Reproducible extraction

Workflow:
https://github.com/kschuyler64-web/sp500-data/actions/runs/49550991394

Artifact ID: 16885206836

Input SHA-256:
- `members.parquet`: `bcae0361a39346ad3515603d6c57b7e12a1f307459f706d08ab6a0da44327c11`
- `membership_intervals.parquet`: `bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa`
- `prices.parquet`: `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`

## Current audit disposition

| Case | Result |
|---|---|
| Fox 2019 ticker transition | Consistent with S&P DJI announcement |
| Arconic 2020 spin-off | Consistent with S&P spin-off policy and subsequent SmallCap 600 placement |
| AIRC 2020 spin-off | Consistent with S&P spin-off policy and subsequent MidCap 400 placement |
| Fortrea 2023 spin-off | Directly matches S&P DJI announced S&P 500 dates |

These are four targeted case checks, not an exhaustive reconciliation of all 2019–2026 changes. No membership file was modified. Post-2019 membership remains provisional until the full event ledger is reconciled against primary-source announcements, including ticker renames, mergers, spin-offs, share-class changes, and effective dates.
