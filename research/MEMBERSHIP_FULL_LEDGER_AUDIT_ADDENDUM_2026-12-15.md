# Post-2019 Membership Ledger Audit Addendum — Two Confirmed 2019 Date Errors
Date: 2026-12-15

## Confirmed errors

The 155-row post-2019 Wikipedia-derived change table has now been checked against S&P DJI primary announcements for two events where the same archived event row combined an addition and a deletion that did not share the same effective date.

### 1. Dow / Brighthouse Financial — April 2019

- Wiki change row: 2019-04-02, add DOW and remove BHF.
- S&P DJI: DOW added before the April 2 open; BHF removed before the April 3 open.
- Original membership interval: BHF [2017-08-07, 2019-04-02).
- Correct interval: BHF [2017-08-07, 2019-04-03).

Official source:
https://press.spglobal.com/2019-03-26-Dow-Set-to-Join-S-P-500-and-S-P-100-Brighthouse-Financial-and-Trex-Company-to-Join-S-P-MidCap-400-Pitney-Bowes-and-Xenia-Hotels-Resorts-to-Join-S-P-SmallCap-600

### 2. Corteva / Fluor — June 2019

- Wiki change row: 2019-06-03, add CTVA and remove FLR; a separate row changes DWDP to DD.
- S&P DJI: CTVA added before the June 3 open; FLR removed before the June 4 open. DowDuPont changed to DuPont / DD following the spin-off.
- Original membership interval: FLR [2000-12-22, 2019-06-03).
- Correct interval: FLR [2000-12-22, 2019-06-04).

Official source:
https://press.spglobal.com/2019-05-28-Corteva-Set-to-Join-S-P-500-Fluor-to-Join-S-P-MidCap-400-and-Realogy-and-Bloomin'-Brands-to-Join-S-P-SmallCap-600

These are not price-data gaps or ticker-identity ambiguities. They are effective-date errors caused by replaying an event table's single date as if it applied to both the addition and deletion.

## Corrected membership version v2

A cumulative isolated correction version was built successfully:
https://github.com/kschuyler64-web/sp500-data/actions/runs/49552421390

Artifact ID: 16884168817
Artifact SHA-256: `a141fe34f8268b00923be0277e40379719c540a5ed27c5f60dbeeb755fa1555a`

The v2 correction:
- Adds BHF to the April 2, 2019 event snapshot and inserts an April 3 snapshot without BHF.
- Adds FLR to the June 3, 2019 event snapshot and inserts a June 4 snapshot without FLR.
- Rebuilds intervals using the repository's exact sparse event-snapshot semantics: [start,end), where end is the next snapshot date.
- Asserts the only changed intervals are BHF and FLR.
- Preserves original files and hashes.

Corrected intervals:
- BHF: [2017-08-07, 2019-04-03)
- FLR: [2000-12-22, 2019-06-04)

Input hashes:
- `members.parquet`: `bcae0361a39346ad3515603d6c57b7e12a1f307459f706d08ab6a0da44327c11`
- `membership_intervals.parquet`: `bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa`

Output hashes:
- `members_corrected_v2.parquet`: `e226a6177da19bb063ca06530b77db8be41efb5f67a3f8a8d0da9ccf16653320`
- `membership_intervals_corrected_v2.parquet`: `79ad43f47ff03759adad50c7683cbee6a5aa7ed6b5f97daabbc6ba6962dcd1f9`

The corrected Parquet files and manifest are stored in the personal Library:
- `/Investment_Research/members_corrected_v2_BHF_FLR_2019.parquet`
- `/Investment_Research/membership_intervals_corrected_v2_BHF_FLR_2019.parquet`
- `/Investment_Research/MEMBERSHIP_OFFICIAL_DATE_FIXES_V2_2019_MANIFEST.json`
- `/Investment_Research/MEMBERSHIP_OFFICIAL_DATE_OVERRIDES_V2_2019.csv`
- `/Investment_Research/MEMBERSHIP_OFFICIAL_DATE_FIXES_V2_INTERVAL_DELTA.csv`

Repository override ledger:
`research/membership_provenance/official_effective_date_overrides_2019.csv`

## Full ledger status

- Extracted event rows: 155 (2019-01-18 through 2026-06-30).
- Confirmed effective-date errors: 2 (BHF, FLR).
- Remaining event rows not yet independently checked against S&P DJI primary announcements: 153.
- Separate manual changes after the Wikipedia table ends (June 30, 2026) remain a second audit queue.

A few spot checks in other years show that the source table sometimes does preserve separate effective dates correctly. For example, Vontier was added October 9, 2020 and Noble Energy was removed October 12, 2020; those dates appear separately in the change ledger:
https://press.spglobal.com/2020-10-05-Vontier-Set-to-Join-S-P-500

This does not certify other events. The next checks should prioritize event rows involving spin-offs, mergers, share-class changes, and any addition/deletion pair whose official dates may differ.

## Downstream breadth impact: BHF-only paired check completed

Before finding the FLR issue, a paired rebuild compared true new-high/new-low breadth with and without the BHF correction, holding the December 15 price and recycled-ticker inputs constant.

Workflow:
https://github.com/kschuyler64-web/sp500-data/actions/runs/49552288854

The BHF-only correction changed breadth output on April 2, 2019 only:
- Active members: 505 -> 506.
- Priced members: 504 -> 505.
- Eligible 252-session members: 501 -> 502.
- Percent new highs: 8.7824% -> 8.7649%.
- Percent new lows: 0.5988% -> 0.5976%.

This is a data-quality impact diagnostic, not a portfolio test. It does not change any model conclusion. A paired rebuild using cumulative BHF+FLR v2 correction completed successfully. Workflow: https://github.com/kschuyler64-web/sp500-data/actions/runs/49552608593; artifact ID 16883549423. It used identical December 15 price and recycled-ticker inputs for the baseline and corrected membership runs. Differences were confined to April 2 and June 3, 2019. On June 3, the corrected new-low count is 17 rather than 16, and net new highs are -2 rather than -1. The corrected series is stored at `/Investment_Research/sp500_true_new_high_low_corrected_membership_v2_2019.csv`; the paired impact CSV/JSON and manifest are also archived.

## Strategy/model status

No strategy rule, Candidate A or B parameter, challenger rule, allocation, or research priority has been changed. The correction is solely to historical constituent membership and derived breadth data.


## Additional effective-date control checks (2020–2022)

To determine whether the date-compression issue is universal or limited to selected archived rows, three additional split-off cases were compared with S&P DJI's official announcements. These cases show that the archived table sometimes preserves the distinct effective dates correctly:

- **Vontier / Noble Energy, October 2020:** VNT was added before the October 9 open; NBL was removed before the October 12 open. The archived ledger records the two events on separate dates. Official source: https://press.spglobal.com/2020-10-05-Vontier-Set-to-Join-S-P-500
- **Organon / HollyFrontier, June 2021:** OGN was added before the June 3 open; HFC was removed before the June 4 open. The archived ledger records the two events on separate dates. Official source: https://press.spglobal.com/2021-05-27-Organon-Set-to-Join-S-P-500-HollyFrontier-to-Join-S-P-MidCap-400-Service-Properties-Trust-to-Join-S-P-SmallCap-600
- **MasterBrand / First Solar, December 2022:** MBC was added as a temporary S&P 500 spin-off member on December 15, then removed on December 19 when FSLR entered and FBHS left. The archived ledger records the temporary MBC addition on December 15 and its removal on December 19. Official source: https://press.spglobal.com/2022-12-12-First-Solar-Set-to-Join-S-P-500-Fortune-Brands-Innovations-to-Join-S-P-MidCap-400-MasterBrand-to-Join-S-P-SmallCap-600

These are control checks, not a full reconciliation. They support a targeted audit of every addition and deletion date rather than assuming that all paired rows share the same effective date or that all paired rows are wrong.
