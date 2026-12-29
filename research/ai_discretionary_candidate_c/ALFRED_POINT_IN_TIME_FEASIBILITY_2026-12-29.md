# Point-in-Time Financial Stress Data — ALFRED Feasibility Update

**Prepared:** 2026-12-29  
**Branch:** `research/ai-discretionary-candidate-c-charter-2026-12-29`  
**Status:** Source feasibility confirmed; raw vintage files not yet ingested  
**Controls:** Settled Candidate A and B remain unchanged.

## 1. Material new finding

The ALFRED website exposes a dedicated download workflow that explicitly retrieves historical data vintages: users can select vintage dates and download observations that actually existed on those dates. Its download page states that past observation-period values are revised and that vintage-date selection retrieves the revisions actually available as of those dates.

This materially improves the feasibility of a point-in-time financial-stress test. It does not yet mean that the raw vintage data have been downloaded into the project repository. The ALFRED web interface is verified; the raw export remains an acquisition task.

## 2. Earliest documented ALFRED release dates

| Series | First release date in ALFRED release history | Frequency | Implication for 2007-start tests |
|---|---:|---|---|
| KCFSI | 2010-11-08 | Monthly | No archived ALFRED vintage before Nov 2010 |
| NFCI | 2011-05-25 | Weekly | No archived ALFRED vintage before May 2011 |
| STLFSI release | 2010-03-05 | Weekly | No archived ALFRED vintage before Mar 2010 |

Important distinction: these dates describe the start of the archived ALFRED release history, not the beginning of the underlying observation series. The current KCFSI/NFCI/STLFSI histories reach further back, but those earlier values cannot be treated as verified point-in-time observations from ALFRED.

Sources:
- ALFRED KCFSI release dates: https://alfred.stlouisfed.org/release/downloaddates?rid=198
- ALFRED NFCI release dates: https://alfred.stlouisfed.org/release/downloaddates?rid=221
- ALFRED STLFSI release history: https://alfred.stlouisfed.org/release?rid=187&soid=4
- ALFRED vintage download instructions for NFCI: https://alfred.stlouisfed.org/series/downloaddata?seid=NFCI
- KCFSI series and methodology / vintage notes: https://alfred.stlouisfed.org/series?seid=KCFSI

## 3. KCFSI details

ALFRED records KCFSI releases from 2010-11-08 through 2026-12-05. The December 5, 2026 release includes the November 2026 observation (-0.6238993799) and reports 442 new/revised observations. The KCFSI series page provides a vintage selector and explicitly identifies the current and prior vintage.

The KCFSI methodology note states that, starting with the September 14, 2021 release, the SNL U.S. Bank index input was replaced with the S&P U.S. BMI Banks Index. Because the replacement index has limited history, predicted values are used for 1989–2004. The provider says the revised method produces highly correlated values with previous values and suggests a minimal effect, but this remains a documented methodology break for our analysis.

**Proposed use:** use the last KCFSI vintage published on or before each weekly decision cutoff. Do not use a vintage published after the decision date, and do not infer that pre-November 2010 values were historically available.

## 4. NFCI details

ALFRED records NFCI release dates beginning 2011-05-25. It records a methodology/revision break in the release series from 2019-06-26, and current observations extend through 2026-12-18 as of the December 23, 2026 release.

The ALFRED download page explicitly supports selecting vintage dates and exporting historical values. The Chicago Fed says NFCI is updated weekly Wednesday at 8:30 a.m. ET for the preceding Friday; holiday weeks may be Thursday. The Chicago Fed also says history changes as monthly and quarterly inputs are revised.

**Proposed use:** on each Friday decision, use the latest NFCI vintage released by that Friday's cutoff (normally the Wednesday/Thursday release covering the prior Friday). Never use the observation for the current Friday if its release is the following Wednesday.

A useful next-level diagnostic is to compare the broad NFCI with its credit and leverage subindexes, which have their own ALFRED histories. These should be examined as alternative explanations, not counted as independent confirmations alongside the broad index.

## 5. What this does to the sample size

The project common-data event ledger covers 2007-01-03 to 2026-12-28. Using the ALFRED start dates:

- From the KCFSI first release date (2010-11-08), Candidate A has 22 early-entry signals, 16 early-entry reversals, 12 monthly defensive transitions, and 12 monthly risk-on transitions.
- From the NFCI first release date (2011-05-25), the same counts apply in this ledger.
- Candidate B's QQQ leadership events are even fewer: 6 QQQ leadership entries and 7 exits after these cutoffs.

The two models share the core A state transitions, so these are not independent samples for A and B. This is a small event sample. It rules out a broad multivariable regression or threshold search. The first test should be a focused event-centered diagnostic with transparent counts, effect sizes, uncertainty intervals, and leave-one-crisis-out checks.

## 6. Exact proposed vintage acquisition method

For each series:

1. Open the ALFRED series page and its “Download Data” workflow.
2. Select all historical vintage dates and choose the output format “Observations by Vintage Date, All Observations” (or the closest equivalent exposed by the current interface).
3. Preserve the unmodified downloaded file, retrieval timestamp, URL, and SHA-256 checksum.
4. Normalize each vintage into a long table with: series_id, observation_period, vintage_date, value, and source release date.
5. Join to the event ledger by selecting, for each decision date, the latest vintage_date not later than the decision cutoff.
6. Apply the series-specific publication timing: NFCI Wednesday/Thursday release lag; KCFSI monthly release date; STLFSI release vintage.
7. Compare each selected historical vintage value with the current revised value to quantify revision magnitude and whether revisions change the sign, rank, or proposed signal classification.

If ALFRED's bulk download cannot export all vintages in one file, acquire only the vintages needed for the event dates and matched-control dates, preserving the exact dates used.

## 7. Research sequence

**Stage 1 — Data integrity**
- Obtain KCFSI all-vintages export.
- Obtain NFCI all-vintages export.
- Obtain NFCICREDIT and NFCILEVERAGE vintage exports if available in the same ALFRED interface.
- Obtain STLFSI version-specific vintage records only if they add something not already covered by NFCI/KCFSI.
- Validate release dates and point-in-time joins before any outcome analysis.

**Stage 2 — Event diagnostics**
- Focus first on A defensive entries and A early-entry / reversal events.
- Test KCFSI level and 1-, 3-, and 6-month direction using only the latest vintage available at the signal cutoff.
- Test NFCI level and 4-, 13-, and 26-week direction; then compare credit and leverage subindexes as alternatives.
- Evaluate whether stress adds information after conditioning on the already-known A state, SPY trend, and volatility gate.
- Use matched controls, report all event counts, and leave one major crisis episode out at a time.

**Stage 3 — Portfolio challenger**
Only if a stable event-level effect appears, preregister one simple overlay rule and test it against both settled models on the common available period. Preserve A/B definitions, 5 bps per traded side, next-session-open execution, and identical dates. Do not compare a 2011-onward overlay to a 2007-onward baseline without clearly reporting the common-period baseline for A and B.

## 8. Current limitation and status

The source documentation and ALFRED vintage workflow are confirmed. However, the raw KCFSI/NFCI all-vintage export has not yet been ingested into the project data repository, so no point-in-time indicator values have yet been joined to events and no credit-stress event test has been run.

**Conclusion:** proceed with ALFRED-vintage acquisition. The feasible primary point-in-time window for both KCFSI and NFCI begins no earlier than May 25, 2011, and the event count is modest. This is a viable narrow research experiment, not yet evidence that credit stress improves A/B.
