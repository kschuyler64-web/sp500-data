# Candidate A Early-Entry Transition Latency — 2026-12-29

## Purpose

This is a descriptive analysis of the existing Candidate A event ledger, not a proposed rule change. It asks how quickly the early-entry state is usually resolved by either an early-exit reversal or a monthly risk-on override. The objective is to understand the timing problem before considering any additional indicator.

## Sample and method

- Source: canonical Candidate A event ledger retained in workflow artifact `18169277808`.
- SKEW daily Cboe history was used only as a complete trading-session calendar; no SKEW values enter this timing analysis.
- 35 early-entry events have a subsequent first state event:
  - 26 first resolve as early-entry reversals.
  - 9 first resolve as monthly risk-on overrides.
- Trading-session latency is the count of Cboe index sessions between signal date and first subsequent state-event date. Calendar-day latency is also reported for transparency.
- These are clustered state-machine events, not independent market episodes.

## Results

| First subsequent event | Events | Median trading sessions | Mean trading sessions | Median calendar days |
|---|---:|---:|---:|---:|
| Early-entry reversal | 26 | 4 | 9.5 | 6 |
| Monthly risk-on override | 9 | 42 | 80.2 | 62 |

For the 26 early-entry reversals:
- 4/26 (15%) occurred by the next trading session.
- 12/26 (46%) occurred within 3 trading sessions.
- 18/26 (69%) occurred within 5 trading sessions.
- 20/26 (77%) occurred within 10 trading sessions.
- 23/26 (88%) occurred within 30 trading sessions.
- All 26 occurred within 60 trading sessions.

The monthly-override outcomes are materially slower: median 42 trading sessions, with a range of 13 to 230 sessions. This is not a clean binary distinction in real time; the eventual outcome may take weeks or months to become known.

## Interpretation

The first transition after an early-entry signal is usually a reversal, and most reversals occur relatively quickly. This suggests that the operational challenge is concentrated in the first several sessions after an early-entry signal. However, 12 of 26 reversals took more than five sessions, and 6 took more than 20 sessions, so a simple short waiting period would not eliminate reversals.

Conversely, the nine monthly-override cases often remained in the early-entry state for substantially longer. A future research question is whether evidence available during the first 5–10 sessions after entry can distinguish a short-lived rebound from a durable improvement without delaying the successful entries materially.

This note does **not** recommend adding a waiting period, changing the existing reversal rule, or changing Candidates A/B. It defines a more precise research question for any future sequential evidence test.

## Governance

- No change to Settled Candidate A or B.
- No allocation or execution recommendation.
- This is descriptive timing analysis only.
