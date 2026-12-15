# True High/Low Breadth Source-Selection Audit — SW and HWM Findings
Date: 2026-12-15

## Purpose

This is a data-quality follow-up triggered by the post-2019 membership audit. It does not change any strategy model or indicator rule.

## 1. HWM: maximum-row-count source selection chooses a stale source

The true-high/low builder selects one source per ticker by maximum row count, alphabetical tie-break, after filtering to positive high and low values.

For HWM, the builder's source report selects:
- `kaggle-splice`: 5,206 rows, ending 2016-10-31.

The same frozen price snapshot contains:
- `yahoo`: 2,543 rows, beginning 2016-11-01 and continuing through 2026-12-14.

The selected Kaggle source is therefore stale by more than ten years while a current Yahoo source exists. The HWM membership interval remains active, and the current price source should not be considered valid merely because it has more historical rows.

The corrected source-coverage audit replicated the builder's exact positive-high/positive-low filter and maximum-row-count source selection:
- Latest SPY session: 2026-12-14.
- Current members: 503.
- Builder row-count eligibility: 500.
- True 251-common-session eligibility: 499.
- False eligible current member due to stale selected source: **HWM**.
- Three recent additions (VYLR, HONA, FDXF) correctly have fewer than 251 sessions of history and are not row-eligible.

Workflow:
https://github.com/kschuyler64-web/sp500-data/actions/runs/49554203262
Artifact: 16886345437

This finding shows that choosing a dominant source by total row count can select a source that has not been updated for years. Source selection must account for date coverage and continuity, not only row count.

## 2. SW: pre-listing history is not a validated 252-session lookback

As documented in `MEMBERSHIP_SW_WRK_PRICE_LINEAGE_AUDIT_2026-12-15.md`, SW's selected Yahoo series begins in 2008 even though its NYSE ordinary shares first traded July 8, 2024. At its first membership date, the 251 preceding Yahoo observations span 692 calendar days and 473 SPY sessions. The series does not behave like a continuation of WRK.

This is a historical lookback issue even though SW now has full current daily coverage.

## 3. Correction to the first 251-session diagnostic

An initial diagnostic version selected source rows without replicating the builder's `high>0 AND low>0` filter. That caused CRSP splice rows with unusable OHLC values to be selected for AEE, FE, and MCO, producing false stale-source flags. That first result is superseded.

The corrected audit now exactly reproduces the builder's OHLC-valid source filter and row-count source selection. It leaves one genuine false-eligibility finding: HWM. Do not use the superseded first diagnostic's four false-positive list.

## 4. Required data-builder work

Before relying on true-high/low breadth or its earlier incremental validation:
1. Replace max-row-count-only source selection with a quality-aware source choice that considers valid OHLC rows, latest available date, missing-session coverage, and overlap continuity.
2. For HWM, determine whether the 2016 Kaggle history can be safely spliced to Yahoo beginning 2016-11-01, with overlap/price continuity checks. Until then, use a validated source or mark HWM ineligible.
3. For SW, do not use pre-July-8, 2024 Yahoo history as an established NYSE SW price series. Locate the S&P survivor communication and establish a corporate-action chain that accounts for one SW share plus $5 cash per WRK share, or conservatively require 251 post-listing sessions.
4. Replace per-ticker `ROWS BETWEEN 251 PRECEDING` with a common-market-session calendar. A 251-row count is not equivalent to 251 trading sessions for sparse sources.
5. Rebuild baseline and corrected high/low series from the same pinned price snapshot after source lineage and lookback logic are validated; rerun the chronological incremental diagnostic only then.

## Disposition

The existing true-high/low series and its December 14 incremental predictive diagnostic remain provisional for SW and HWM source/eligibility issues. The membership corrections for BHF and FLR remain valid and separate. No model rule or allocation changed.
