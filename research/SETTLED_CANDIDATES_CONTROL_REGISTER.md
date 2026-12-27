# Settled Candidates — Controlling Model Register

**Status:** CONTROLLING / ACTIVE  
**Adopted:** 2026-12-27  
**Repository:** `kschuyler64-web/sp500-data`

## 1. Authority and scope

The two models designated **Settled Candidate A** and **Settled Candidate B** are the project's current winning/settled candidates and the only controlling models for client-ready daily allocation reporting.

All future project work—including refinements, re-analysis, validation, data repairs, robustness checks, and improvement attempts—must be directed only at improving these two Settled Candidates. Candidate A is the base model; Candidate B is Candidate A plus its QQQ overlay. Do not replace either model with a later strategy, revive a retired research branch as a competing active model, or broaden the research scope without the user's explicit instruction.

The exact user command:

> run the daily allocation report for client ready model a and b

**always means Settled Candidate A and Settled Candidate B as defined in this register.** It does not mean any later model that happens to have been called Candidate A/B, nor the December 27 fixed-sizing comparison models. Reports must print the full Settled Candidate names prominently and identify the controlling register/version.

If an implementation, data file, or required rule cannot be verified, disclose the limitation. Do not silently substitute another model or fill gaps with assumptions.

## 2. Settled Candidate A — Early-Entry / Volatility-Gated

Candidate A is the underlying model with monthly SPY/XLU regime classification and the early-entry/reversal state machine.

### Monthly regime

- Use completed monthly adjusted closes.
- Calculate SPY / XLU ratio and its 10-month change: current month-end ratio divided by the ratio 10 completed months earlier, minus one.
- Positive ratio change: monthly risk-on.
- Zero or negative ratio change: monthly defensive.
- Use completed month-end information only. The monthly decision takes effect at the next eligible common XNYS session open.

### Defensive allocation

- 75% IEF
- 25% XLP

### Monthly risk-on allocation

- 100% SPY

### Early-entry overlay during a defensive regime

- Track the SPY closing-price low during the armed defensive recovery phase.
- After an early reversal has occurred, re-arm only after SPY closes below the prior reversal reference close; begin tracking the new low from that lower close.
- Early-entry trigger: SPY closes at least 4% above the tracked low **and** the volatility gate is true.
- Volatility gate: 20-session annualized standard deviation of SPY daily close-to-close returns is lower than its value three sessions earlier (`vol20 < vol20.shift(3)`).
- Signal is based on the completed close; execute at the next eligible common XNYS session open.
- On early entry, move 50% of the saved defensive allocation into SPY, retaining the other 50% of the saved defensive allocation. With the normal defensive mix this results in 50% SPY / 37.5% IEF / 12.5% XLP.
- Early-entry reversal: if SPY closes below 99% of the SPY entry fill (a 1% decline from the entry fill), restore the saved pre-entry defensive allocation at the next eligible common XNYS session open.
- Following reversal, disarm and wait for the lower-close re-arm condition above.
- A completed monthly risk-on signal overrides the early-entry state and resets the early-entry tracking state, as implemented in the controlling state machine.

## 3. Settled Candidate B — Candidate A + 100% QQQ RSI Leadership Overlay

Candidate B inherits **all** Candidate A rules, timing, early-entry behavior, defensive holdings, and execution assumptions. It adds only the following overlay to the monthly risk-on allocation:

- Calculate 14-month monthly Wilder RSI for QQQ and SPY from adjusted monthly closes.
- When the completed month-end regime is risk-on, if QQQ RSI is strictly greater than SPY RSI, allocate 100% QQQ instead of 100% SPY.
- If QQQ RSI is equal to or below SPY RSI, allocate 100% SPY.
- During the defensive regime and early-entry/reversal states, Candidate B follows the same Candidate A allocation/state-machine behavior. The QQQ overlay does not independently change defensive or early-entry allocations.
- Monthly signal decisions execute at the next eligible common XNYS session open.

## 4. Shared execution and reporting conventions

- Trading costs: 5 basis points per traded side.
- Signal timing: completed close / completed month-end only, as applicable.
- Execution: next eligible common XNYS session open.
- Use common verified data dates and disclose source coverage and stale/missing inputs.
- Daily allocation reports are model-target reports, not brokerage position reports or order instructions. If actual account holdings/fills are unavailable, label them UNKNOWN; never imply an account-specific trade has been placed.
- Preserve the existing implementation's established initialization/warm-up behavior unless an explicitly approved audit demonstrates a necessary correction. Any proposed correction must be separately documented and tested against the controlling rules before adoption.

## 5. Historical reported results — preserve as a separate record

The December 10, 2026 research record reported the following for January 3, 2007–December 3, 2026, starting capital $100,000, 5 bps per traded side:

| Model | Reported ending value | Reported CAGR | Reported maximum drawdown |
|---|---:|---:|---:|
| Settled Candidate A | $1,005,837 | 12.29% | -17.32% |
| Settled Candidate B — QQQ overlay, volatility-gated | **$1,158,628** | **13.09%** | -19.24% |
| Candidate B — unfiltered diagnostic variant | $1,137,853 | 12.99% | -22.62% |

These are **historical reported figures**, not a claim that the December 27, 2026 independent fixed-sizing audit revalidated these models. The later $809,342 / $935,122 figures belong to a different SPY/XLU baseline and its QQQ sizing comparisons; they must not be presented as replacement results for the Settled Candidates.

The exact December 10 source run, code, ledgers, and audit artifacts must be recovered and pinned in this repository before these historical results are described as independently reproduced. Until then, preserve the reported figures with this provenance caveat and do not overwrite them.

## 6. Explicitly non-controlling / do not substitute

The following are not the current Settled Candidates and must not be used for the client-ready Model A/B daily allocation report:

- Later SPY/XLU-only 10-month relative-strength baseline without the 4%/1% early-entry and volatility-gate state machine.
- Later fixed 25%, 50%, or 100% QQQ sizing challengers built on that different baseline.
- VIX-conditional QQQ sizing experiments, RSI spread/persistence experiments, and other exploratory overlays.
- Any model or branch that reuses the labels “Candidate A” or “Candidate B” without matching this register.

Those studies may remain archived for historical context, but they are not active substitutes and are not the target of further research unless the user explicitly reauthorizes them.

## 7. Research governance

1. Keep Settled Candidate A and B as immutable control definitions.
2. Test every proposed improvement as a challenger against both settled controls using the same dates, source data, execution timing, and 5 bps per-side cost convention.
3. No challenger becomes a settled candidate without explicit user approval.
4. Do not change model rules, rename the settled controls, or silently migrate daily reporting to another branch.
5. Maintain source manifests, hashes, signals, event ledgers, trades, distribution/cash-flow accounting, daily NAV, and audit outputs for each formal test.
6. If the historical December 10 artifacts cannot be recovered, say so plainly and preserve the provenance distinction; do not reconstruct missing history from memory and label it audited.

## 8. Immediate repository follow-up

Recover the December 10, 2026 run and pin:
- exact source code and immutable commit SHA;
- exact input data snapshot and hashes;
- model parameter/configuration files;
- daily state, signal, event, trade, distribution, and NAV ledgers;
- audit report and workflow run/artifact identifiers;
- the original report containing the $1,005,837 and $1,158,628 results.

Until this recovery is complete, the controlling daily report implementation should be checked against this register before each client-ready run.