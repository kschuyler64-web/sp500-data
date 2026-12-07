# Model Registry and Preservation Rule — Active Leading Candidate A

## Active / frozen

**Leading Candidate A — SPY/XLU 10-month relative-ratio momentum**

- Completed month-end SPY adjusted close / XLU adjusted close.
- Compare current ratio with ratio 10 completed months earlier.
- Higher: 100% SPY.
- Equal or lower: 75% IEF / 25% XLP.
- Next common-session open execution.
- 5 bps per traded side for comparable tests; $100,000 initial capital.

This is the only current baseline. Preserve its exact definition. No live implementation changes without explicit user approval.

## Archived / historical model families

Preserve without allowing them to override the active model:
- Original V2 / V5 staged weekly SPY exit/reentry and related timing variants.
- SPY 10-month SMA with SPY/BIL or SPY/IEF defensive allocations.
- SPY/XLU/BIL A-E candidates.
- SPY/IEF 200-day SMA comparisons and Side Test B.
- CNN Fear & Greed filter experiments (no adoption).
- GDELT / ChatGPT Sentiment Indicator (ARCHIVED; do not continue).
- Breadth, Tides/Cabot, VIX, rate-regime and related indicator experiments.

## Naming rule

Do not reuse a model letter without a fully qualified name. When referring to the active model, write **Leading Candidate A (SPY/XLU ratio, 10-month, 75/25 IEF/XLP)**. Older models with “Candidate A” in their historical label must be called historical Candidate A and their signal/defensive allocation must be stated.

## Preservation rule

Never delete or overwrite source data, old experiment packages, manifests, or branches to clean up the active queue. Mark items ARCHIVED or SUPERSEDED, retain their hashes and identifiers, and keep them out of future active work unless the user requests revival.
