# NFCI Bidirectional Overlay — Prospective Shadow Validation Protocol

**Protocol date:** 2026-12-28  
**Status:** PRE-REGISTERED SHADOW TEST DESIGN; not a live allocation instruction.  
**Applies only to:** Settled Candidate A and Settled Candidate B, plus the single bidirectional NFCI 50-week exploratory overlay already screened on 2026-12-28.

## 1. Purpose

Determine whether the bidirectional NFCI overlay adds durable, incremental value when evaluated prospectively, using only data available at each decision time. The historical screen is hypothesis-generating, not proof of out-of-sample performance.

This protocol does not authorize a change to either settled candidate. Candidate A and B remain the controlling models. The overlay remains a shadow challenger only.

## 2. Frozen challenger definition

For each settled candidate independently:

1. Calculate NFCI's trailing 50-week simple average from observations available in the contemporaneous ALFRED vintage. Do not use today's revised historical series to reconstruct prior signals.
2. At a completed session close, if the base candidate is in its full monthly risk-on state and NFCI is strictly above its point-in-time 50-week average, set an NFCI defensive latch.
3. Execute the shadow target at the next common trading session open: 75% IEF / 25% XLP.
4. While the latch is active, if NFCI is at or below its point-in-time 50-week average and the base candidate remains fully monthly risk-on, clear the latch and restore that candidate's own current risk-on target at the next session open.
5. If the base candidate itself enters its monthly defensive state, its own allocation logic takes authority and clears the NFCI latch.
6. Existing early-entry state-machine behavior is not overridden. The overlay must not change its triggers, saved defensive holdings, entry price, reversal logic, volatility gate, or re-arm rule.
7. No signal is generated before a valid 50-week NFCI average exists. Candidate baselines continue normally during that period.

No lookback, threshold, allocation, execution, or state-machine parameter may be tuned during the shadow period.

## 3. Point-in-time data controls

- NFCI: ALFRED vintages, preserving vintage date and the exact observation values present in that vintage. Use the latest vintage demonstrably available by the decision close; if publication timing cannot be established, conservatively delay use until the next session.
- Prices and distributions: same source hierarchy and accounting conventions as the 2026-12-28 historical screen. Preserve raw input files, retrieval timestamps, source URLs, and SHA-256 hashes.
- Monthly Candidate A/B signals: only completed month-end information; apply the existing model's prescribed execution timing.
- Daily early-entry signals: only completed close information; execute next session as already specified.
- Missing, late, revised, or stale source data must be flagged. Do not silently backfill a signal using later revisions.
- Maintain a frozen copy of each day's inputs and output. Corrected source data may be stored as a separate revision, never silently substituted into the original daily record.

## 4. Daily shadow ledger

For each candidate and each trading session, record:

- Date and timestamp of data retrieval.
- NFCI vintage date, latest observation date/value, 50-week mean, and availability date.
- NFCI state: tightening (strictly above mean), easing (at or below mean), or unavailable.
- Base candidate monthly regime and target.
- Base candidate early-entry state and target.
- NFCI latch before and after the close.
- Shadow target for next session, with the reason for any change.
- Actual next-session open execution reference price (shadow only).
- Baseline and overlay units, cash, receivables, NAV, turnover, and 5-bps-per-traded-side estimated cost.
- Data-quality flags and hashes.

Maintain separate ledgers for A baseline, A plus NFCI, B baseline, and B plus NFCI. The overlay must never feed back into the settled baseline ledger.

## 5. Evaluation schedule and metrics

- Start only after the repository has a synchronized, verified current price/distribution snapshot and a current ALFRED vintage archive. The 2026-12-03 historical cutoff is not a valid prospective start if newer market sessions are missing.
- Evaluate monthly for data integrity only; do not make adoption decisions from interim performance.
- First formal review: after 12 complete calendar months from the first valid prospective signal date.
- If too few NFCI state changes occur, report the result as underpowered/inconclusive rather than extending or redefining the test after seeing results.
- Report paired differences versus each candidate's own baseline: ending wealth, CAGR, max drawdown, annualized volatility, Sharpe (rf=0), turnover, total costs, time in defensive latch, number/duration of exits and re-entries, and worst missed-recovery episodes.
- Report both full-period and event-level attribution. Preserve all daily NAVs and decisions.
- Do not use the 2026 historical results as part of the prospective return calculation.

## 6. Predeclared interpretation

The overlay is not considered successful merely because it improves Sharpe or reduces drawdown. It must show a credible risk-adjusted improvement without a material sacrifice in ending wealth or CAGR, and without an unreasonable increase in turnover/costs. Judge A and B separately.

A result that improves one candidate but harms the other is candidate-specific evidence, not a universal overlay endorsement. Any proposed adoption requires a separate review and explicit user authorization. No automatic allocation change is permitted.

## 7. Known historical warning

The 2026-12-28 historical screen found that the exit-only version was harmful and is rejected. The bidirectional version modestly improved Sharpe for both candidates, improved B's max drawdown, increased turnover/costs, slightly reduced B's ending wealth, and produced only a negligible A ending-wealth advantage. One observed latch interval missed much of the sharp 2020 recovery. These findings motivate prospective testing; they do not justify parameter changes.

## 8. Audit and reproducibility

Each prospective monthly package must include:
- Frozen raw input snapshots and SHA-256 manifest.
- ALFRED vintage archive and vintage-to-session mapping.
- Daily base and overlay decisions/weights.
- Daily NAV and cashflow ledgers.
- Monthly comparison table and event attribution.
- Code commit SHA and environment/dependency versions.
- A statement of any missing data, revisions, or operational deviations.

If a data or code defect is found, preserve the original record, document the defect, issue a corrected version, and show both results. Never overwrite a prior month's signed-off snapshot.

## 9. Current disposition

**Candidate A and Candidate B remain unchanged.**  
**Bidirectional NFCI 50-week overlay: exploratory shadow only.**  
**Exit-only NFCI overlay: rejected.**  
No investment recommendation or live execution is made by this protocol.
