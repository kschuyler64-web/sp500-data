# Post-2019 S&P 500 Membership Provenance Audit — 2026-12-15

## Status

**Initial source and code review; not a complete reconciliation.** No membership intervals or model inputs were changed. Candidate A, Candidate B, and the separate 4%/1% challenger remain frozen.

## Scope and method

The purpose is to independently validate the repository's post-2019 S&P 500 membership bridge against S&P Dow Jones Indices (S&P DJI) primary announcements. The upstream historical-components snapshot used by the bridge ends on 2019-01-11. The bridge then replays Wikipedia's change log and applies a manual-change list; it also reconciles the latest state to a current constituents list.

Reviewed:
- `bridge_membership.py`: source selection, manual changes, replay mechanics, current-list reconciliation.
- `build_universe.py`: historical snapshot source and current-constituent fallback.
- `README.md`: documented provenance limitations.
- S&P DJI press releases covering selected 2019–2026 changes.

This is a sample cross-check, not an exhaustive event-by-event reconciliation. The full Wikipedia-derived event ledger and generated membership intervals were not available in the source review as directly comparable audit tables.

## Confirmed provenance facts

1. The bridge's own header says the historical-constituents file ends 2019-01-11 and that subsequent changes are replayed from a Wikipedia revision's change-log table.
2. `build_universe.py` obtains the current constituent list from Wikipedia's live constituents table when available, falling back to another current-list CSV.
3. The bridge appends `MANUAL_CHANGES` as extra change rows, but those rows are only a partial manual supplement (including post-log changes and selected spin-offs), not an independently complete replacement for the Wikipedia replay.
4. The README explicitly discloses that 2019-to-present membership is replayed from Wikipedia's change log. The current membership provenance therefore should not be described as uniformly S&P-primary-source point-in-time data.

## Official S&P DJI spot checks

The following events were located in S&P DJI's own press-release archive and provide primary-source reference dates:

| Event | S&P DJI effective date / finding | Official source |
|---|---|---|
| Fox Corp / Twenty-First Century Fox | Fox Corp's Class A and Class B lines were added before the March 19, 2019 open; Twenty-First Century Fox was removed before the March 20 open. The release explicitly says Fox Corp's two share classes continue in the S&P 500. | https://press.spglobal.com/2019-03-14-Fox-Set-to-Join-S-P-500-Adobe-to-Join-S-P-100 |
| W.R. Berkley / Viacom | W.R. Berkley added and Viacom deleted effective Dec. 5, 2019. | https://press.spglobal.com/2019-11-27-W-R-Berkley-Set-to-Join-S-P-500-RLI-to-Join-S-P-MidCap-400-The-St-Joe-Company-to-Join-S-P-SmallCap-600 |
| Tesla / Apartment Investment & Management | Tesla added and AIV deleted effective Dec. 21, 2020. | https://press.spglobal.com/2020-12-11-Tesla-Set-to-Join-S-P-500-100-Apartment-Income-REIT-to-Join-S-P-MidCap-400 |
| NXP, Penn National, Generac, Caesars | Four additions and four deletions effective March 22, 2021. | https://press.spglobal.com/2021-03-12-NXP-Semiconductors-Penn-National-Gaming-Generac-Holdings-and-Caesars-Entertainment-Set-to-Join-S-P-500-Others-to-Join-S-P-MidCap-400-S-P-SmallCap-600-and-S-P-100 |
| Signature Bank, SolarEdge, FactSet | Three additions and three deletions effective Dec. 20, 2021. | https://press.spglobal.com/2021-12-03-Signature-Bank-SolarEdge-Technologies-and-FactSet-Research-Systems-Set-to-Join-S-P-500-Others-to-Join-S-P-MidCap-400-and-S-P-SmallCap-600 |
| Molina Healthcare / IHS Markit | Molina added and IHS Markit deleted effective March 2, 2022. | https://press.spglobal.com/2022-02-25-Molina-Healthcare-Set-to-Join-S-P-500-Range-Resources-to-Join-S-P-MidCap-400-Golden-Entertainment-to-Join-S-P-SmallCap-600 |
| CoStar / Invitation Homes | Two additions and two deletions effective Sept. 19, 2022. | https://press.spglobal.com/2022-09-02-CoStar-Group-Invitation-Homes-Set-to-Join-S-P-500-Others-to-Join-S-P-100-S-P-MidCap-400-and-S-P-SmallCap-600 |
| First Solar / Fortune Brands | First Solar added effective Dec. 19, 2022; MasterBrand had a short S&P 500 interval Dec. 15–19 as described in the announcement. | https://press.spglobal.com/2022-12-12-First-Solar-Set-to-Join-S-P-500-Fortune-Brands-Innovations-to-Join-S-P-MidCap-400-MasterBrand-to-Join-S-P-SmallCap-600 |
| Fair Isaac / Lumen | FICO added and LUMN deleted effective March 20, 2023. | https://press.spglobal.com/2023-03-03-Fair-Isaac-Co-Set-to-Join-S-P-500-Others-to-Join-S-P-MidCap-400-and-S-P-SmallCap-600 |
| Blackstone / Airbnb | Two additions and two deletions effective Sept. 18, 2023. | https://press.spglobal.com/2023-09-01-Blackstone-and-Airbnb-Set-to-Join-S-P-500-Others-to-Join-S-P-100-S-P-MidCap-400-and-S-P-SmallCap-600 |
| Uber, Jabil, Builders FirstSource | Three additions and three deletions effective Dec. 18, 2023. | https://press.spglobal.com/2023-12-01-Uber-Technologies-Jabil-and-Builders-FirstSource-Set-to-Join-S-P-500-Others-to-Join-S-P-MidCap-400-and-S-P-SmallCap-600 |
| Super Micro / Deckers | Two additions and two deletions effective March 18, 2024. | https://press.spglobal.com/2024-03-01-Super-Micro-Computer-and-Deckers-Outdoor-Set-to-Join-S-P-500-Others-to-Join-S-P-100-S-P-MidCap-400-and-S-P-SmallCap-600 |
| KKR, CrowdStrike, GoDaddy | Three additions and three deletions effective June 24, 2024. | https://press.spglobal.com/2024-06-07-KKR-CrowdStrike-Holdings-and-GoDaddy-Set-to-Join-S-P-500-Others-to-Join-S-P-MidCap-400-and-S-P-SmallCap-600 |
| Palantir, Dell, Erie Indemnity | Three additions and three deletions effective Sept. 23, 2024. | https://press.spglobal.com/2024-09-06-Palantir-Technologies-Dell-Technologies-and-Erie-Indemnity-Set-to-Join-S-P-500-Others-to-Join-S-P-MidCap-400-and-S-P-SmallCap-600 |
| Apollo / Workday | Two additions and two deletions effective Dec. 23, 2024. | https://press.spglobal.com/2024-12-06-Apollo-Global-Management-and-Workday-Set-to-Join-S-P-500-Others-to-Join-S-P-MidCap-400-and-S-P-SmallCap-600 |
| CRH, Carvana, Comfort Systems | Three additions and three deletions effective Dec. 22, 2025. | https://press.spglobal.com/2025-12-05-CRH-Carvana-and-Comfort-Systems-USA-Set-to-Join-S-P-500-Others-to-Join-S-P-MidCap-400-and-S-P-SmallCap-600 |
| Ciena / Dayforce | Ciena added and Dayforce deleted effective Feb. 9, 2026. | https://press.spglobal.com/2026-02-04-Ciena-Set-to-Join-S-P-500-Arrowhead-Pharmaceuticals-to-Join-S-P-MidCap-400-ADT-and-OneSpaWorld-Holdings-to-Join-S-P-SmallCap-600 |
| Marvell / Pool; Flex / Campbell's | Two additions and two deletions effective June 22, 2026. | https://press.spglobal.com/2026-06-05-Marvell-Technology-and-Flex-Set-to-Join-S-P-500-Others-to-Join-S-P-MidCap-400-and-S-P-SmallCap-600 |

These checks establish a usable primary-source reference set. They do **not** establish that the repository's replay matches every one of these events; that requires comparing the source event ledger and resulting intervals row-by-row.

## High-priority code-review item: Fox ticker/share-class transition

The current `MANUAL_CHANGES` block contains:
- 2019-03-19: add `FOXA-201903` and `FOX-201903`;
- 2019-03-20: remove both of those labels.

The S&P DJI March 14, 2019 release states that Fox Corp's Class A and Class B lines were added before the March 19 open and **both continued to be included** in the S&P 500; the legacy Twenty-First Century Fox lines were removed before the March 20 open after their symbols changed to TFCFA and TFCF.

This creates a material identity/label question: the manual rows appear to remove the two labels created for the new Fox Corp share classes one day after adding them. It may be a deliberate attempt to separate the old and new issuer histories, but the code comments and ticker labels alone do not demonstrate that the correct issuer and price lineage are preserved. **Do not patch this from inference.** Next step is to inspect the actual membership snapshots/intervals and price-source rows for FOXA, FOX, TFCFA, TFCF, FOXA-201903, and FOX-201903 around March 2019, then compare both share-class membership to the S&P announcement.

## Current conclusion

- Post-2019 membership provenance remains **provisional**, not independently certified.
- No global membership correction is justified yet.
- The Fox transition is a targeted high-priority validation item.
- No breadth or strategy tests should use the post-2019 membership series as if it had been fully S&P-verified. Existing true-high/low breadth findings remain subject to the membership-era caveat already documented.
- No model rules, parameters, or allocations are changed.

## Next steps

1. Obtain the exact membership interval and daily membership rows for the Fox transition from the same frozen data-release snapshot used by the true-high/low calculation.
2. Obtain the associated price-source rows and ticker mapping for both share classes.
3. Reconcile the complete 2019–2026 event ledger against S&P DJI releases, with an explicit record of missing announcements, ambiguous spin-off treatment, symbol changes, and effective dates.
4. Only if a specific mismatch is confirmed, create a corrected membership artifact as a new version; preserve the original file, its hash, and the full change log. Re-run downstream breadth data only after the correction is independently validated.

## Source code reviewed

- https://github.com/kschuyler64-web/sp500-data/blob/main/bridge_membership.py
- https://github.com/kschuyler64-web/sp500-data/blob/main/build_universe.py
- https://github.com/kschuyler64-web/sp500-data/blob/main/README.md

## General S&P methodology context

S&P DJI states that S&P 500 constituent changes are made on an ongoing, as-needed basis, not on a fixed reconstitution schedule; announcements generally precede implementation by at least three business days, subject to exceptions. This is why an audit must compare effective dates rather than infer them from press-release publication dates.

Source: https://www.spglobal.com/spdji/en/research/article/what-happened-to-the-index-effect-a-look-at-three-decades-of-sp-500-adds-and-drops/
