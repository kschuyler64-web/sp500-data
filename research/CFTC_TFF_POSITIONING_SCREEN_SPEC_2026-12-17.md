# CFTC TFF S&P 500 Positioning Incremental Screen — Preregistered Specification — 2026-12-17

## Status
Registered; **not yet executed**. Data-readiness gate passed with conditions. No portfolio overlay is authorized.

## Question
Do reported leveraged-money and asset-manager positions in E-mini S&P 500 futures add out-of-sample warning information for SPY drawdowns beyond the fixed price-only feature baseline?

## Frozen baseline and scope
- Leading Candidate A remains the project benchmark/control and is not modified.
- This is a predictive screen, not a portfolio backtest.
- No broad feature search, threshold optimization, contract shopping, or additional positioning markets.
- 5 bps per traded side applies only if a later portfolio test is authorized.

## Input
CFTC TFF Futures Only public dataset `gpe5-46if`; contract `E-MINI S&P 500`, code `13874A`.
Use the TFF Futures Only filtered view, never TFF_All (which contains both futures-only and combined records). Required fields include report date, open interest, Asset Manager long/short, and Leveraged Money long/short positions. Preserve raw response and SHA-256.

## Sample / exclusions
- Use only report dates >= 2010-07-22 (TFF launch era); exclude historical TFF backcast rows from 2006 through 2010-07-21.
- Exclude report dates >= 2026-12-14 to avoid mixing the semiweekly regime introduced 2026-12-16 with the historical weekly series.
- Data audit must confirm actual first valid report date, weekly continuity, unique contract/report-date keys, stable contract identity, positive OI, numeric positions, and missing-data behavior before modeling.
- No silent zero fill or forward fill. If gaps exceed the preregistered availability rule, stop and resolve the source issue rather than impute.

## Availability
For each weekly report, define knowledge date as report date + 7 calendar days. Make the observation available at the next XNYS session open on or after that knowledge date. This fixed lag is intentionally conservative because CFTC says the weekly report was generally published Friday afternoon but does not retain a full historical release-date list. The fixed lag is a declared proxy, not an actual release timestamp. It must not be shortened after results are seen.

## Fixed feature set
1. Leveraged Money net positioning / total open interest.
2. Asset Manager net positioning / total open interest.
3. Four-report change in Leveraged Money net positioning / OI.
4. Four-report change in Asset Manager net positioning / OI.

Net position = long minus short. Do not add spreading to net position in this first screen. Do not test alternate horizons, percentiles, or thresholds.

## Targets
- 5% downside event: within next 20 SPY sessions, minimum adjusted close <= -5% from signal-date close.
- 8% downside event: within next 60 SPY sessions, minimum adjusted close <= -8% from signal-date close.

## Model and comparison
- Price-only comparator uses the exact fixed price features/model/regularization/top-decile alert budget used in the prior downside-volume and yield-curve screens.
- Challenger adds only the four COT features to that fixed price-only comparator.
- Chronological training ends 2018-09-28; holdout begins 2019-01-02. The training sample begins after the live TFF launch and four-report warm-up. Do not use pre-launch backcast data.
- Report Brier score, AUC, top-decile event rate/recall/precision/FPR, sample sizes, event counts, calibration, month-end results, and 2019–2022 versus 2023+ stability.
- No tuning or re-selection using holdout results.

## Decision rule
- If data validation fails: DATA-BLOCKED, no model run.
- If added COT features do not improve the price-only model consistently in the full holdout and subperiods: NOT PROMOTED; close the definition.
- If there is a robust incremental improvement: retain as a research candidate only. A separate matched portfolio test against unchanged Leading Candidate A would still be required before any adoption.
