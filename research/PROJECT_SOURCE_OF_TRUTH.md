# Project Source of Truth — Leading Candidate A

**Status date:** 2026-12-07  
**Purpose:** Persistent index for the user's S&P 500 investment research. This record prevents model-name collisions, repeated tests, rediscovery of data workarounds, and loss of prior conclusions.

## 1. Active objective

Develop and evaluate improvements to the user's **settled Leading Candidate A**. The original investment objective remains: build a model that intelligently reduces investment risk in a measured and reasonable way, restores risk when warranted, considers trading costs, and potentially beats S&P 500 buy-and-hold over the long run.

The current model is already selected as the baseline. Do not restart model selection or replace it because another old experiment used the same letter/name. Future user-requested tests must be applied to Leading Candidate A and compared with the unchanged baseline.

## 2. Frozen Leading Candidate A — authoritative definition

| Item | Frozen rule |
|---|---|
| Equity instrument | SPY |
| Relative-momentum series | SPY adjusted close divided by XLU adjusted close |
| Signal frequency | Monthly, completed calendar month only |
| Lookback | 10 completed months |
| Positive signal | Current month-end SPY/XLU ratio is greater than the ratio 10 completed months earlier |
| Positive allocation | 100% SPY |
| Non-positive signal | 75% IEF / 25% XLP |
| Execution | Next common trading-session open |
| Cost convention | 5 basis points per traded side for comparable tests |
| Standard starting capital | $100,000 |

**Do not alter:** the 10-month lookback, ratio definition, monthly frequency, 100% SPY / 75% IEF+25% XLP allocation, or next-common-open execution. Do not add CNN sentiment, GDELT sentiment, breadth, VIX, rates, regime labels, other indicators, or new asset weights to the baseline. A proposed change is a separately named challenger and must be directly compared against this unchanged model.

The ratio signal is the adjusted-close definition actually used in the original Leading Candidate A research. Do not silently relabel it as price-only momentum. Any price-only signal reconciliation would be a separate audit, not a silent repair.

## 3. Historical names that are NOT the active Leading Candidate A

Preserve these records for audit history, but never use them to redefine the active baseline:

- Older weekly SPY/BIL staged exit and reentry systems (including Original V2, V5, E4/S0, and related versions).
- SPY 10-month moving-average models with 50/50 SPY/BIL or SPY/IEF defensive sleeves.
- SPY/XLU/BIL Candidate A–E matrices.
- SPY/IEF 200-day moving-average comparisons and Side Test B.
- SPY/XLU ratio models with other defensive sleeves (e.g. 100% IEF, XLP/IEF blends, XLU, SHY), except the exact 75% IEF / 25% XLP allocation frozen in active A.
- CNN Fear & Greed reentry filters (completed diagnostic only; no rule adopted).
- GDELT / ChatGPT Sentiment Indicator research (archived and out of scope because it was lagging rather than leading).
- Breadth, Tides, Cabot, VIX, rate-regime, and other broad market-timing studies (historical only; do not restart unless explicitly requested).

Do not delete old files or branches merely because a research arm is retired. Mark them archived/dormant and preserve their provenance.

## 4. Evidence discipline

Use explicit statuses: **CONFIRMED** (directly inspected), **CALCULATED** (reproduced from data), **REPORTED** (in an existing report but not independently rerun), **PROXY**, **PENDING**, **BLOCKED**, **CONFLICTING**, **SUPERSEDED**, and **ARCHIVED**.

Distinguish data discovery, download, parsing, validation, calculation, and historical backtest. A successful workflow is not automatically a successful backtest; synthetic tests validate mechanics, not investment performance. Never call an estimate a verified result. Never treat an unverified condition as a pass.

## 5. Known leading-model research result (historical, exploratory)

The archived original ratio-momentum package has now been inspected directly: `xlu-ratio-momentum-results_2026-12-06.zip`, 7,612,267 bytes, SHA-256 `c17ba0ba537facd9bd73d2e6c98dd9fddaf7ffa2669252b10df1ee1e270eba37`, workflow run `47709090615`, artifact `16012188418`. Its `ief_xlp_output/summary.csv` gives the exact active allocation row (strategy `SPY_XLU10m_IEF75_XLP25`) over 5,012 observations from 2007-01-03 through 2026-12-03:

- At the frozen 5 bps per side: ending value **$886,913.76**, CAGR **11.5825%**, max drawdown **-17.3093%**, annualized volatility **12.2825%**, Sharpe rf=0 **0.9552**.
- At 10 bps per side: ending value **$860,662.70**, CAGR **11.4143%**, max drawdown **-17.3093%**.
- At 0 bps per side: ending value **$913,938.02**, CAGR **11.7508%**, max drawdown **-17.3093%**.
- The package's SPY buy-and-hold row is reported at 0 bps: ending value **$749,938.50**, CAGR **10.6465%**, max drawdown **-55.2014%**. This is not a perfectly cost-matched benchmark row; disclose that distinction rather than claiming strict same-cost parity.

This remains a **REPORTED historical exploratory result** using adjusted-close ratio signals and adjusted-open approximation (`adjusted_open = raw_open * adjusted_close / raw_close`), not a fully reconciled explicit-cashflow backtest. The package methodology explicitly says it reconstructs the ratio hypothesis and is not an authenticated exact copy of an earlier claimed 17.3% result. Preserve these caveats. Do not present it as generated by the later explicit-cashflow engine. The model's frozen comparison convention remains 5 bps per side.

## 6. Research process — deliberately narrow

At the start of each session:
1. Read this file, `PROJECT_HANDOFF_PROMPT_2026-12-07.md`, and `DATA_WORKAROUND_REGISTER.md`.
2. Inspect current GitHub branches/workflows and the relevant artifact before running anything.
3. Search the ChatGPT Library for existing files before requesting another upload or downloading a duplicate.
4. Identify exactly which part of frozen Leading Candidate A the user asked about.
5. Change only the requested experimental dimension; keep all other model rules fixed.
6. Use the same dates, next-session execution, benchmark alignment, cost basis, and corporate-action treatment for baseline and challenger.
7. Report a direct comparison to unchanged A; do not add side tests without a clear reason.
8. Update this index, the handoff, the data register, and continuity log after substantive work.

No unsolicited broad test matrix. No repeated rediscovery. No speculative composite indicators. If the user says “continue,” advance the existing requested task rather than opening adjacent research arms.

## 7. Permanent record architecture

- **GitHub fork:** versioned scripts, workflow definitions, source documentation, manifests, and artifact identifiers. Canonical project documents live under `research/`.
- **ChatGPT Library:** persistent copy of the project handoff, continuity log, data/workaround register, raw/shared inputs, and downloadable output artifacts.
- **GitHub Actions artifacts:** reproducible execution outputs when local Parquet tooling or network access is unavailable. Copy important artifacts and manifests into the Library; record run ID, artifact ID, commit SHA, and hashes.

The GitHub fork is the durable version-controlled project record; the Library is the durable research-file archive. Both must be updated each working session. Never rely on chat history or model memory as the only record.

## 8. Current archive decisions

- GDELT/ChatGPT Sentiment Indicator: **ARCHIVED / DO NOT CONTINUE**. It was a news/media sentiment research arm, not a demonstrated leading investor signal. Its scripts, sampled data, and artifacts remain preserved for audit only.
- CNN filter: completed diagnostic, **no adoption**. CNN A matched baseline; B/C delayed reentry and reduced ending wealth without improving max drawdown. Do not resume unless asked.
- Historical breadth/timing work: archive; retain data-quality workarounds, not the indicator research agenda.
- Current active work: only user-directed research applied to the frozen Leading Candidate A.