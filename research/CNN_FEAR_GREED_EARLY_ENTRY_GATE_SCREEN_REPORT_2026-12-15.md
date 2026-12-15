# CNN Fear & Greed Early-Entry Gate Screen — 2026-12-15

**Status: CALCULATED preliminary screen; rejected.** Candidate A and Candidate B remain unchanged.

## Question

Does requiring the CNN Fear & Greed Index to be outside Extreme Fear improve the current 4% rebound / 1% buffered reversal early-entry mechanism?

## Rule

- The existing Candidate A/B monthly rules, early-entry sleeve, volatility gate, stop, rearm rule, and execution are unchanged.
- On a new 4% rebound entry signal, permit the entry only if the **prior XNYS session's CNN Fear & Greed score is strictly above 25** (outside the Extreme Fear band).
- Use one full trading-session lag so the model does not assume the same-day CNN score was available at the signal close.
- Gate active only from the CNN-era overlap beginning 2021-02-01. Before that date, challenger equals control.
- The gate only delays/permits early entries; it does not force exits or change monthly allocations.

## Data provenance

- Price snapshot SHA-256: `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`.
- Fear & Greed CSV SHA-256: `d21365e1ac273153c94661961ab1e8e458b9c345baf2e8f2182732e455b082b1`.
- Sentiment source repository: `whit3rabbit/fear-greed-data`, pinned commit `2e6bcba4cb7f7fd7d57c1f47738c68c1b80b67f2`.
- Dataset coverage: 2011-01-03 through 2026-12-11. The source repository documents that 2011-01-03 through 2021-01-29 is a frozen third-party historical archive; 2021-02-01 onward is refreshed from CNN's endpoint. **The gate uses only the 2021-02-01 onward CNN-era observations.**
- Test period: 2011-01-03 through 2026-12-14, 4,011 XNYS sessions.
- CNN overlap: 2021-02-01 through 2026-12-14, 1,475 sessions.
- Exact prior-session observation coverage in the CNN overlap: **99.9322%**. On sessions without an exact prior-session observation, the gate was disabled rather than using stale data.
- Latest source observation: **24.4571** on 2026-12-11, made available to the model on 2026-12-14. This was the latest value in the pinned archive; the test did not substitute a later value from another source.

## Primary results — CNN overlap period

| Model | Version | Overlap CAGR | Overlap max drawdown | Overlap volatility | Overlap Sharpe (rf=0) | Ending multiple |
|---|---|---:|---:|---:|---:|---:|
| A | Existing control | 11.1518% | -15.6410% | 12.6978% | 0.8979 | 1.85899x |
| A | Fear & Greed gate | 10.5979% | -18.1553% | 12.6189% | 0.8630 | 1.80531x |
| B | Existing control | 9.6316% | -19.2467% | 15.5786% | 0.6695 | 1.71475x |
| B | Fear & Greed gate | 9.0852% | -21.7211% | 15.5143% | 0.6393 | 1.66524x |

- Candidate A overlap CAGR fell **0.5540 percentage points**; maximum drawdown worsened by **2.5143 percentage points**.
- Candidate B overlap CAGR fell **0.5464 percentage points**; maximum drawdown worsened by **2.4744 percentage points**.
- Sharpe declined for both. Volatility declined only marginally.

## Full-period paired results (2011–2026)

| Model | Version | Ending value | CAGR | Max drawdown |
|---|---|---:|---:|---:|
| A | Existing control | $672,619.36 | 12.6972% | -17.3093% |
| A | Fear & Greed gate | $653,197.16 | 12.4903% | -18.1553% |
| B | Existing control | $745,140.91 | 13.4233% | -19.2467% |
| B | Fear & Greed gate | $723,624.62 | 13.2150% | -21.7211% |

The challenger reduced full-period ending wealth by **2.89%** for both models. Both had 22 early entries and 16 buffered reversals; the gate vetoed 10 qualifying signal days and delayed several entries. It did not reduce the number of eventual entries or stops.

## Disposition

**Reject the Fear & Greed >25 early-entry gate.** It delayed entries without reducing the number of eventual entries, lowered CAGR, worsened drawdown in both candidates, and reduced Sharpe. The small volatility reduction is not sufficient compensation. Do not tune the threshold.

This result rejects this specific sentiment confirmation rule. It does not reject all sentiment use.

## Important distinction from the user's prior extreme-greed proposal

This was an early-entry gate, **not** the separate user-proposed overlay that trims 10% of the currently held leading position when Fear & Greed reaches Extreme Greed and restores it when the index returns to Neutral. That distinct overlay remains a separate theory. The older archived four-candidate test used a 10% pro-rata portfolio trim rather than a literal 10% reduction of the currently held leading position; it therefore does not fully answer the literal version of the user's proposal on the current client-ready A/B models.

## Reproducibility and limitations

- Script: `research/cnn_fear_greed_early_entry_gate_screen.py`
- Workflow: `.github/workflows/cnn-fear-greed-early-entry-gate-screen.yml`
- Successful run: `49559600657`
- Workflow URL: https://github.com/kschuyler64-web/sp500-data/actions/runs/49559600657
- Artifact ID: `16888980795`
- Artifact SHA-256 digest: `8c57ed0dfc1efe05aa8354455f29924a233c0b555296aab3d446ae8d62502fd9`
- Code commit: `370bfde9fb8e353db3fe82e3c1ec98027f163114`
- This is an adjusted-open / adjusted-close preliminary screening engine, not the previous explicit-cashflow audit engine. Absolute figures are not replacements for the established 4%/1% benchmarks.
