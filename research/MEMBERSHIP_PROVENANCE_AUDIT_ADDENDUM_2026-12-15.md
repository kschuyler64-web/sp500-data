# Membership Provenance Audit Addendum — Fox Transition Resolution and Next Corporate-Action Checks
Date: 2026-12-15

## Correction to initial audit note

The Fox Corp / Twenty-First Century Fox transition flagged in the initial review is **not a confirmed mismatch**. The initial note misread the ticker identity transition and should be superseded by this addendum.

S&P DJI's March 14, 2019 announcement states:
- Fox Corp was added before the March 19 open, using pre-transition symbols FOXAV and FOXBV which became FOXA and FOX on March 19.
- Twenty-First Century Fox was removed before the March 20 open, using pre-transition symbols FOXA and FOX which became TFCFA and TFCF on March 19.
- For index purposes S&P DJI treated Fox Corp as the surviving entity and continued both Class A and Class B share lines.

Primary source: https://press.spglobal.com/2019-03-14-Fox-Set-to-Join-S-P-500-Adobe-to-Join-S-P-100

The exact frozen-release extraction confirms:
- March 19 membership includes `FOX`, `FOXA`, `FOX-201903`, and `FOXA-201903`.
- March 20 membership includes only `FOX` and `FOXA`.
- Intervals: `FOX` and `FOXA` begin 2019-03-19 and remain current; `FOX-201903` and `FOXA-201903` end 2019-03-20.
- Separate price-source rows exist for old and new labels, with different price levels, consistent with distinct security lineages.

Thus the bridge's one-day overlap is consistent with the explicit S&P DJI timing, not evidence of an erroneous duplicate. The initial "high-priority code-review item" is closed as a false alarm.

## Exact data snapshot and reproducibility

The Fox extraction used the published `data` release files:
- `members.parquet`: SHA-256 `bcae0361a39346ad3515603d6c57b7e12a1f307459f706d08ab6a0da44327c11`
- `membership_intervals.parquet`: SHA-256 `bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa`
- `prices.parquet`: SHA-256 `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`

Workflow run: https://github.com/kschuyler64-web/sp500-data/actions/runs/49550655701
Artifact ID: 16885565973

## Additional primary-source spot check: Arconic Corp spin-off

S&P DJI's April 1, 2020 release states that:
- Howmet Aerospace (formerly Arconic Inc.) remained in the S&P 500 after the spin-off.
- Arconic Corp was added to the S&P SmallCap 600 effective before the April 6 open.
- The spin-off transaction was completed April 1.

Primary source: https://press.spglobal.com/2020-04-01-Arconic-Set-to-Join-S-P-SmallCap-600

The repository's manual change list records `ARNC-202308` as an interim S&P 500 member from 2020-04-01 until 2020-04-06. The official press release confirms the spin-off date and SmallCap 600 effective date but does not, by itself, explicitly document the temporary S&P 500 membership interval or whether the start should be dated April 1 versus the first ex-distribution trading session. This is therefore a targeted validation question, **not yet a confirmed discrepancy**. A frozen-snapshot extraction of daily membership and price records for ARNC, Howmet, and the surrounding dates is being generated.

## Additional primary-source spot check: Apartment Income REIT

S&P DJI's December 11, 2020 release states:
- AIV was removed from the S&P 500 and Tesla added effective before the December 21 open.
- AIRC replaced Dunkin' Brands in the S&P MidCap 400 effective on the same date.
- AIV's spin-off of AIRC was expected to complete after the December 14 close.

Primary source: https://press.spglobal.com/2020-12-11-Tesla-Set-to-Join-S-P-500-100-Apartment-Income-REIT-to-Join-S-P-MidCap-400

The bridge records AIRC as a temporary S&P 500 member beginning December 15 and ending December 21. This is plausible under the spin-off handling described in the bridge, but the press release does not explicitly state that temporary S&P 500 membership. The extracted interval and price records are being checked against the effective-date convention. Do not classify it as an error absent additional official evidence.

## Fortrea spin-off cross-check

S&P DJI's June 28, 2023 release explicitly lists FTRE as an S&P 500 addition on July 3 and deletion on July 6, when it joined the S&P SmallCap 600. The bridge's `MANUAL_CHANGES` entries use those same dates. This is a directly matching example of a temporary spin-off interval.

Primary source: https://press.spglobal.com/2023-06-28-Fortrea-Holdings-and-PHINIA-Set-to-Join-S-P-SmallCap-600

## Current disposition

- Fox transition: **resolved; no correction required**.
- Fortrea transition: **directly matches S&P DJI published effective dates**.
- Arconic and AIRC: **temporary spin-off intervals require exact date/price-level validation**; not proven wrong.
- No membership file or model input has been changed.
- Post-2019 membership remains provisional pending broader event-by-event review.
