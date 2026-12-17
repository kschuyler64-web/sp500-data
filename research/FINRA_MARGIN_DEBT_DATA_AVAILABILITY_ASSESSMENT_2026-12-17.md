# FINRA Margin Debt Data Availability Assessment — 2026-12-17

## Question
Can FINRA monthly margin-account debit balances be tested as a point-in-time warning feature without using revised historical data as if it had been available contemporaneously?

## Findings
- FINRA's official Margin Statistics page says member firms report aggregate debit balances and free-credit balances as of the last business day of each month under Rule 4521(d).
- FINRA generally publishes updates in the third week of the following month.
- FINRA provides historical data from January 1997 in an Excel download, but explicitly says it does not provide the data outside its webpage and that data feeds are unavailable.
- FINRA warns that monthly variations may partly reflect member firms modifying their calculation methods.
- The current downloadable historical spreadsheet is a current history, not a preserved archive of each historical publication vintage. No complete point-in-time vintage archive or historical revision log was established.
- Third-party sites redistribute FINRA's current historical values and may record current publication dates, but do not establish an authoritative historical vintage archive. No paid data access is authorized.

## Disposition
**DATA-BLOCKED — NOT TESTED.** Do not backtest the current spreadsheet as if every historical observation were known at its reference month-end. A simple 3–4 week availability lag would solve publication timing, but not the missing vintage/revision history. Do not splice secondary vendor histories into a purported point-in-time record.

This is not evidence that margin debt has no predictive value. It is a data-integrity limitation. A prospective snapshot archive can be started from now onward, but it cannot validate a long historical model.

## Potential future route
If FINRA provides archived monthly releases with publication timestamps and original values, or the user supplies a legitimately licensed historical vintage archive, audit it before preregistering any feature test. Otherwise close the historical backtest route.

## Official sources
- FINRA Margin Statistics: https://www.finra.org/rules-guidance/key-topics/margin-accounts/margin-statistics
- FINRA states the reference date, release lag, methodology caveat, historical download start, and lack of feeds on the official page.
- Historical release timing is corroborated by FINRA's published explanation that updates generally occur in the third week of the following month.

## Project controls
Leading Candidates A and B remain frozen. No indicator, overlay, allocation, or execution rule was changed. No paid data source was used or authorized.
