# SLOOS Point-in-Time Credit-Supply Indicator Feasibility — 2026-12-29

## Research question

Can the Federal Reserve Senior Loan Officer Opinion Survey on Bank Lending Practices (SLOOS) provide an independent, point-in-time measure of bank credit-supply tightening that adds information to Settled Candidate A or B around early-entry, reversal, and monthly regime transitions?

This is a source-feasibility assessment only. No SLOOS overlay is accepted and no Candidate A/B rule is changed.

## Candidate series

| Series | Description | Frequency | Observation history | ALFRED release history |
|---|---|---|---|---|
| DRTSCILM | Net percentage of domestic banks tightening C&I standards for large and middle-market firms | Quarterly | 1990-04-01 to 2026-10-01 | Begins 2010-04-20 |
| DRTSCIS | Net percentage of domestic banks tightening C&I standards for small firms | Quarterly | 1990-04-01 to 2026-10-01 | Begins 2010-04-20 |

Primary source: Board of Governors of the Federal Reserve System, Senior Loan Officer Opinion Survey; series are distributed through FRED/ALFRED.

- DRTSCILM: https://fred.stlouisfed.org/data/DRTSCILM
- DRTSCIS: https://fred.stlouisfed.org/data/DRTSCIS
- ALFRED DRTSCILM download form: https://alfred.stlouisfed.org/series/downloaddata?seid=DRTSCILM
- ALFRED DRTSCIS download form: https://alfred.stlouisfed.org/series/downloaddata?seid=DRTSCIS
- ALFRED SLOOS release history: https://alfred.stlouisfed.org/release?ob=pv&od=desc&rid=191
- Federal Reserve SLOOS survey archive: https://www.federalreserve.gov/data/sloos.htm

FRED reports both series as quarterly, not seasonally adjusted, in percent. The latest currently reported observation is 2026-10-01. DRTSCILM was 1.7 and DRTSCIS was 5.1. These are the current revised series values, not yet confirmed as the point-in-time values available on the publication date; the ALFRED vintage acquisition is intended to establish that.

## What the measure means

The survey's net percentage is the share of domestic banks reporting tighter standards minus the share reporting easier standards. It is a survey diffusion measure, not the share of loans affected and not a direct measure of credit spreads or default probability.

The October 2026 survey summary says banks reported C&I lending standards for large and middle-market firms were basically unchanged, while standards tightened for small firms. The survey was received by banks in September 2026 and responses were due October 5, 2026. The observation quarter and the publication/vintage date must not be confused.

Official survey reference: https://www.federalreserve.gov/data/documents/sloos-202610.pdf

## Point-in-time availability and limitations

- ALFRED's SLOOS release history begins 2010-04-20. The series has observation history back to 1990, but those pre-2010 observations cannot be treated as historically available to a live decision in 1990–2009.
- Use the vintage start date from ALFRED, strictly earlier than the strategy signal date. Do not assign a quarterly observation to a decision merely because its observation date is earlier.
- SLOOS is quarterly and released after survey responses. It is therefore a slow-moving, lagged credit-supply measure; publication timing is central to avoiding look-ahead bias.
- DRTSCILM and DRTSCIS are two cuts of the same survey, not independent confirmations. Their correlation and differences by borrower size must be measured before considering any combined score.
- The survey is based on respondent banks and equal survey responses do not necessarily correspond to the dollar-weighted supply of credit to the economy.
- The series may be revised. Use ALFRED vintages, not current FRED history, for all event features.

## Predeclared diagnostic features

For each series, use only the latest observation whose ALFRED real-time interval was active before the decision date:

1. Level: latest published net percentage tightening.
2. Quarter-over-quarter change: latest level minus the previous available quarterly observation.
3. Four-quarter change: latest level minus the observation four quarters earlier.
4. Observation age in calendar days: decision date minus the latest observation date, to quantify staleness.

No threshold search or multivariable model is planned. DRTSCILM and DRTSCIS will first be evaluated separately. Any comparison must use the same event and control dates, with the actual publication vintage available at each date.

## Proposed test sequence

1. Acquire every listed ALFRED vintage for DRTSCILM and DRTSCIS using the same validated batch method as NFCI/KCFSI.
2. Reconstruct real-time intervals and validate every snapshot-observation cell against the wide vintage matrix.
3. Check the two SLOOS series' correlation and how often their tightening/easing directions diverge.
4. Test point-in-time levels and changes around Candidate A early-entry signals and their first subsequent state-machine outcome (reversal versus monthly risk-on override).
5. Use state-matched controls only where the control date itself is inside SLOOS vintage coverage. Do not use pre-2010 controls with backfilled survey values.
6. If and only if the event result is stable across eras and adds information beyond NFCI/KCFSI and HYG/LQD, consider a portfolio challenger. Any challenger must be tested against both settled candidates with common data, next-session execution, and 5 bps per traded side.

## Current status

The ALFRED acquisition workflow completed successfully on 2026-12-29 (run [52590358195](https://github.com/kschuyler64-web/sp500-data/actions/runs/52590358195)). It retrieved 67 vintages for each SLOOS series, from 2010-04-20 through 2026-11-02. Internal vintage-matrix checks found zero mismatches across 15,276 SLOOS observation-vintage cells.

The point-in-time event diagnostic is complete. The small-firm quarter-over-quarter change showed nominal pooled separation, but the result did not survive Holm adjustment and was near random in within-era comparisons. The existing matched-control sample has complete post-vintage coverage for only four early-entry events. **No SLOOS overlay or portfolio challenger is advanced.**

Full outcome report: [SLOOS point-in-time credit-supply outcome check](SLOOS_PIT_CREDIT_SUPPLY_OUTCOME_CHECK_2026-12-29.md).

Candidate A and Candidate B remain frozen and unchanged.