# Research Depository — Active Leading Candidate A

**Current canonical status:** 2026-12-07. This file supersedes the older SPY/XLU/BIL rotation depository as the active project index. The older depository is preserved in the ChatGPT Library as `RESEARCH_DEPOSITORY_ARCHIVE_2026-12-06.md`.

## Read these first

1. `PROJECT_SOURCE_OF_TRUTH.md` — active objective, exact frozen Leading Candidate A, exclusions, process rules.
2. `PROJECT_HANDOFF_PROMPT_2026-12-07.md` — self-contained new-chat handoff.
3. `DATA_WORKAROUND_REGISTER.md` — known data sources, successful workarounds, solved inconsistencies, and artifact identifiers.
4. `CONTINUITY_LOG.md` — dated changes and next-step pointer.
5. `BACKTEST_PROTOCOL.md` — current comparison and execution requirements.
6. `MODEL_REGISTRY_AND_PRESERVATION_RULE.md` — active model and archived naming distinctions.

## Active model

At completed month-end, calculate SPY adjusted close / XLU adjusted close and compare with the ratio 10 completed months earlier. If higher, allocate 100% SPY. If equal or lower, allocate 75% IEF / 25% XLP. Execute at the next common trading-session open. Use 5 bps per traded side and $100,000 standard starting capital for comparable tests.

The original objective remains measured risk reduction, restoration of risk when warranted, trading-cost awareness, and potential outperformance versus buy-and-hold. All user-directed research must be applied to unchanged Leading Candidate A. No unrequested indicators or broad side-test matrices.

## Archived work

GDELT/ChatGPT Sentiment Indicator is ARCHIVED at the user's instruction because it was lagging rather than leading. Do not continue it or poll its workflows. CNN Fear & Greed is a completed diagnostic with no adoption. Older staged timing, SPY/BIL, SPY/IEF, SPY/XLU/BIL A-E, breadth, Tides/Cabot, VIX, and rate-regime work are preserved as historical research, not current baselines.

## Permanent repository structure

The GitHub fork `https://github.com/kschuyler64-web/sp500-data` stores versioned model specifications, scripts, manifests, workflows, and artifact identifiers. The ChatGPT Library stores canonical project docs and raw/shared inputs/output packages. Update both at every substantive session. Do not rely on chat history or model memory as the sole record.

## Core evidence rule

Separate reported results from reproduced calculations and verified input data. Do not claim a workflow run is a completed backtest unless the artifact proves it. Preserve raw data, hashes, corporate-action exceptions, code commit, execution schedule, costs, and benchmark alignment. Preserve old work; mark it ARCHIVED or SUPERSEDED rather than deleting it.


## 2026-12-08 indicator investigation — first theory

- **Theory 1: short-term SPY/XLU relative-momentum deterioration.** Initial event study completed; provisionally retain as a candidate exit-warning feature only, not as a standalone allocation or reentry signal. No overlay backtest and no model change.
- Report: `research/SHORT_TERM_RELATIVE_MOMENTUM_EVENT_STUDY_2026-12-08.md`.
- Reproducible script: `research/short_term_relative_momentum_event_study.py`.
- Event data: `research/short_term_relative_momentum_events_2026-12-08.csv`; metrics: `research/short_term_relative_momentum_metrics_2026-12-08.csv`.
- User must decide whether to retain this theory before Theory 2 begins. See latest continuity log entry.


## 2026-12-08 Theory 1 — short-term relative-momentum exit overlay (final initial portfolio test)

- **Status: EXCLUDED in the tested form.** The initial event study suggested provisional exit-warning value, but the subsequent matched historical portfolio test showed substantial opportunity cost under the agreed no-reentry latch rule.
- Test: negative one-month SPY/XLU adjusted-close ratio return at completed month-end exits risk-on Candidate A to 75% IEF / 25% XLP at next common XNYS open. Remain defensive until Candidate A itself signals defensive; later Candidate A risk-on signal reenters. Overlay cannot reenter.
- Matched sample 2007-01-03–2026-12-03, 5,012 sessions, $100k start, 5 bps/traded side. Control reproduced exactly: $886,913.76. Overlay: $370,002.36; CAGR 6.79% vs 11.58%; max DD -17.12% vs -17.31%; vol 8.20% vs 12.28%; Sharpe 0.844 vs 0.955. Overlay fired 13 times, latched for 100 monthly decisions, defensive sessions 4,233 vs 1,880.
- Decision: no strategy change; exclude this trigger/latch implementation. No parameter variants or reentry tests authorized.
- Report: research/SHORT_TERM_RELATIVE_MOMENTUM_EXIT_OVERLAY_REPORT_2026-12-08.md. Script: research/short_term_relative_momentum_exit_overlay.py. Run 48103612368; artifact 16188195515; SHA-256 30022de26c91ffe773aaf1eed9afa71f82be8cc8d12c7042aaf32fe0b8e3bb3e.
- Full artifact and report are stored in Library under /Investment_Research/.
- Next candidate: Theory 2, market-breadth deterioration, only after user confirms proceeding.
