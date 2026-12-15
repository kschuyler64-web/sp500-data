# Smurfit WestRock (SW) Membership and Price-Lineage Audit — 2026-12-15

## Summary

The membership transition in the bridge is internally consistent:
- WRK membership interval ends 2024-07-08 (end-exclusive).
- SW membership interval begins 2024-07-08.
- The merger closed July 5, 2024; SW first traded on the NYSE July 8.

However, the selected SW price history is not a reliable continuation of WRK's price history, and its pre-listing observations should not automatically be treated as 252-session history for the S&P 500 constituent.

## Official-source status for membership

No public S&P DJI primary press release specifically documenting the SW/WRK S&P 500 treatment was located in this review. Bloomberg reported on June 19, 2024 that S&P DJI said WestRock would be considered the surviving entity for index purposes. That is secondary reporting of an S&P statement, not the underlying S&P primary communication:
https://finance.yahoo.com/news/p-smurfit-westrock-indices-sending-081518249.html

SEC/company filings confirm:
- The merger became effective July 5, 2024.
- Each WestRock share was converted into one Smurfit WestRock share plus $5 cash.
- SW ordinary shares began NYSE trading July 8, 2024.
- Before July 8, there was no public trading market for SW ordinary shares on U.S. domestic exchanges.

Primary sources:
- SEC merger materials: https://www.sec.gov/Archives/edgar/data/1732845/000110465924061213/tm2414246d6_425.htm
- SEC/annual report market information: https://www.sec.gov/Archives/edgar/data/2005951/000200595125000005/smur-20241231.htm
- NYSE delisting notice for WRK: https://www.sec.gov/Archives/edgar/data/876661/000087666124000561/ruleprovisionnotice.htm

## Frozen-release membership and price evidence

Snapshot:
- `members.parquet` SHA-256: `bcae0361a39346ad3515603d6c57b7e12a1f307459f706d08ab6a0da44327c11`
- `membership_intervals.parquet` SHA-256: `bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa`
- `prices.parquet` SHA-256: `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`

Membership intervals:
- WRK: [2015-07-02, 2024-07-08)
- SW: [2024-07-08, present)

Selected source histories:
- SW: Yahoo, 1,894 rows, 2008-06-17 through 2026-12-14.
- WRK: Tiingo, 2,273 rows, 2015-06-24 through 2024-07-05.

The Yahoo SW series contains 182 overlapping dates with the selected WRK Tiingo series between 2023-01-03 and 2024-07-03. On those dates:
- Adjusted-close correlation: 0.763.
- 91.8% of overlapping days have adjusted closes differing by more than 5%.
- Daily adjusted-return correlation: 0.262.
- Daily return signs agree on only 55.8% of overlapping observations.

The two histories are plainly not interchangeable and do not behave like a simple ticker rename.

## 251-observation lookback problem

The true-high/low builder uses a 251-prior-row rolling window. That counts 251 available observations, not necessarily 251 common-market trading sessions.

At SW's first S&P 500 membership date (July 8, 2024), the 251 prior Yahoo SW observations ran from August 16, 2022 through July 3, 2024:
- 251 SW observations.
- 692 calendar days.
- 473 SPY trading sessions.

Thus, the builder's nominal 252-session lookback for SW spans 473 common market sessions, not 252. The source series is also pre-listing history for a security whose SEC filing says its U.S. public trading market began July 8, 2024. The pre-listing Yahoo history may reflect a predecessor or another listing/series, but its exact lineage has not been proven from a primary source.

This can distort the SW new-high/new-low classification from the first day of index membership. It also demonstrates a broader implementation weakness: a rolling `ROWS BETWEEN 251 PRECEDING` window is not a 251-session window when the selected ticker source has missing dates.

## Correct treatment still unresolved

Do not blindly rename WRK to SW or splice the two raw series without adjustment. The transaction was one SW share plus $5 cash per WRK share. A possible index-survivor chain would require a documented corporate-action adjustment (e.g. accounting for the $5 cash consideration and 1:1 share exchange) and confirmation of S&P DJI's intended index treatment. The alternative conservative rule is to mark SW as lacking valid 252-session history until it has accumulated 251 actual post-listing market sessions.

No price series was altered in this audit.

## Required next work

1. Obtain or locate S&P DJI's primary index-treatment communication for the WestRock/Smurfit WestRock merger.
2. Establish the correct corporate-action adjustment for a WRK-to-SW historical price chain, including the $5 cash component.
3. Audit the true-high/low builder's lookback logic across all selected constituent sources. Use a common trading-session calendar; do not count 251 available observations as 251 market sessions.
4. Rebuild the true-high/low series in a new version using validated price lineage and calendar-session eligibility. Preserve all original files and manifests.
5. Re-run the chronological incremental validation only after the membership and price-lineage inputs are stable.

## Research disposition

- SW/WRK membership handoff date: internally consistent, but S&P primary-source confirmation remains unavailable.
- SW pre-listing Yahoo history: not approved as a validated continuation of WRK or of NYSE SW.
- The existing true-high/low breadth output and its incremental predictive diagnostic remain provisional with respect to SW history and the 251-row lookback implementation.
- No model rules, allocations, or candidate status changed.
