# Whipsaw Reentry — SPY-Only Experimental Design
**Checkpoint:** 2026-12-09  
**Status:** Approved experimental structure; not a live rule and not a change to any frozen model.

## User-approved principle
During the experimental early-reentry / potential-whipsaw phase, buy **SPY only**. Do not buy a basket of equities or introduce QQQ, XLU, XLP, or other equity substitutes merely because an early recovery trigger has fired. The experiment is intended to test whether early SPY exposure succeeds or fails.

## Portfolio state transitions
The historical staged framework uses 0%, 50%, and 100% equity exposure:
- Defensive state: 0% SPY; defensive capital remains in the old model's defensive instrument (BIL for the historical SPY/BIL model).
- Early reentry: 0% → 50% SPY. This is the only purchase made by the early-entry trigger.
- Failed early entry: 50% → 0% SPY when the selected reversal condition is confirmed at a completed close; execute at the next eligible session open.
- Successful early entry: retain 50% SPY until the original model's ordinary second-stage upside confirmation is satisfied; then 50% → 100% SPY.
- Once ordinary model rules have restored the intended risk-on state, the temporary early-entry protection is no longer a separate allocation mandate. Normal model rules govern subsequent allocations/exits.

The experiment must not use a 100% SPY early entry unless a separate user-approved test explicitly requests it.

## Reversal variants
Keep these as independent experimental arms:
1. No reversal (participation reference only).
2. Exact-entry-price reversal: after the 50% SPY entry, a completed SPY close below the actual next-session entry fill triggers a return from 50% SPY to 0% SPY at the next eligible open.
3. 1% buffered reversal: a completed SPY close below 99% of the actual entry fill triggers the same reversal.

Use the actual SPY fill price, not the signal-date close, as the reversal reference. Charge 5 bps per traded side. After a failed entry, require a fresh entry signal under the tested trigger; do not reuse a stale signal.

## Monday Gap-Up Suspension Rule
For a Friday close-based reversal/sell signal:
- If the following Monday opens above Friday's close, suspend that Friday sell.
- Require a subsequent completed daily close to independently re-trigger the same reversal condition.
- Execute a fresh confirmed reversal at the next eligible session open.
- If Monday opens equal to or below Friday's close, execute the Friday signal at Monday's open.
- This exception applies only to the following Monday open, not to every later gap-up.

Test this separately against ordinary next-session execution. It modifies execution of a sell/reversal signal only; it does not change the early-entry trigger.

## Model-specific handling
### Historical SPY/BIL staged model (Model A / Model B reentry comparison)
- SPY is the only equity purchased on early reentry.
- BIL remains the defensive holding for capital not invested in SPY.
- The original 0% → 50% → 100% staged framework and original stage-two confirmation remain unchanged.
- Compare the conservative original reentry and faster Model B only when their original signal rules are faithfully available. Do not fabricate missing original signals.

### Model A + QQQ overlay
- The early-reentry purchase remains SPY only.
- QQQ is not purchased during the early/whipsaw stage.
- QQQ may replace SPY only when the existing QQQ-versus-SPY relative-strength overlay independently authorizes it under its existing completed-month rules.
- Do not accelerate, relax, or rewrite the QQQ overlay to help the early-reentry experiment.
- Keep the underlying Model A defensive allocation and all existing overlay rules intact outside the explicitly isolated early-reentry treatment.

## Required controlled comparisons
For each applicable base model, compare:
- Existing/conservative reentry control.
- Early SPY-only entry, no reversal.
- Early SPY-only entry, exact-fill reversal.
- Early SPY-only entry, 1% buffered reversal.
- Each reversal treatment with and without the Monday Gap-Up Suspension Rule.

Where the QQQ overlay is applicable, run it as a separate model arm: QQQ switches only after its existing signal. Report whether the early SPY-only stage changes the timing or frequency of subsequent QQQ switches; it must not change the QQQ signal itself.

## Execution and accounting
- Signals from completed closes only.
- Execute at the next eligible session open.
- Friday ordinary signal → following Monday open, subject to the Monday gap-up suspension exception.
- 5 bps per traded side.
- Use consistent total-return accounting for SPY and the defensive instrument; do not mix raw open fills with adjusted close returns without a documented corporate-action method.
- Apply costs to actual traded notional/turnover.
- Do not use retrospective event troughs, recovery labels, or future lows as signal inputs.
- Report CAGR, ending value from $100,000, maximum drawdown, recovery-cycle return, time in SPY, time defensive, allocation changes, reversal count, Monday suspensions, and transaction costs.
- Preserve a continuous chronological portfolio path. Event-window averages alone are not sufficient for adoption.

## Data and validity notes
The recent 38-episode early-entry test was a preliminary event-window sleeve diagnostic, not a continuous portfolio backtest. Its prior 75% IEF / 25% XLP defensive allocation was not faithful to the old SPY/BIL model. Do not use those defensive-allocation results as the new SPY/BIL portfolio result.
An older SPY/BIL full-history run8 artifact exists in the Library, but its old model signals and accounting need to be audited before using it as the base for this new treatment. The available canonical local ETF CSV includes SPY and QQQ but not BIL. The Library has a BIL daily adjusted-price file and a reconciled BIL distribution/source package; verify/materialize the appropriate raw prices and distribution ledger before claiming a new total-return-accurate backtest.

## Frozen-model boundary
This is a separate experimental reentry study. It does not change Leading Candidate A, the separate Candidate A + QQQ overlay, or the frozen testing protocol. No rule is adopted for live use without explicit user approval.