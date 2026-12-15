# Analyst-estimate data feasibility — Estimize review — 2026-12-15

## Finding

Estimize is a potentially strong source for point-in-time quarterly EPS estimate revisions, but the full historical data needed for a constituent-level S&P 500 breadth backtest is licensed, not freely downloadable as a public historical CSV.

Official data dictionary: https://www.estimize.com/data_dictionary
Official FAQ/data access: https://www.estimize.com/data_access_faq
API docs: https://www.estimize.com/api_docs/v1

## What the source says it provides

- U.S. equities and ADR quarterly EPS/revenue estimates since January 2012.
- Every estimate and revision, with timestamp; revisions are new rows with later created_at.
- Daily point-in-time consensus snapshots that are explicitly not restated.
- Stable instrument IDs; tickers and CUSIPs can change over time, so history should be joined by instrument_id/CUSIP rather than current ticker.
- Consensus fields include Estimize weighted EPS, simple mean, high/low, standard deviation, contributor count, Wall Street EPS consensus, and actual EPS.
- Individual estimate records include release_id, contributor/user ID, EPS, created_at and flagged status.
- History packs provide pre-joined files such as combined_consensus.csv and combined_estimates.csv.
- Their published data dictionary says consensus rows preserve what was known on each date; point-in-time integrity is specifically a product feature.

## Access and licensing

- Premium Plus API: one year of history; API authentication requires an Estimize key. The published trial offers 21 days and current rate limits depend on approval.
- Institutional daily files: full history back to 2012, delivered nightly by SFTP or S3, on onboarding.
- Academic/trial history packs: full historical point-in-time data may be made available for research/testing; publication requires an academic license.
- Public documentation and free website access do not equal access to the full history files.
- We must not scrape gated data, bypass authentication, or infer that a free API trial provides the full 2012+ backtest history.

## Fit for our project

Estimize could support a better test than CPATAX because it supplies point-in-time equity-level EPS consensus and revisions. Potential aggregate monthly features for the then-current S&P 500 membership:
1. Percentage of constituents with negative 30-/90-day forward fiscal-year EPS consensus revisions.
2. Median percentage change in next-12-month / next-fiscal-year EPS consensus over 30 and 90 days.
3. Net revision breadth = up-revision share minus down-revision share.
4. Dispersion and contributor-count breadth, to distinguish broad estimate deterioration from low-coverage noise.
5. Sector-neutral revision breadth and sector contributions.
6. Earnings revision diffusion acceleration (current 30-day breadth minus prior 30-day breadth).

Crucial methodological requirements:
- Reconstruct historical S&P 500 membership point-in-time, not current constituents backfilled to 2012.
- Join Estimize by stable instrument_id and map constituents through dated security identifiers; ticker alone is unsafe.
- Freeze each monthly feature from the last available consensus snapshot before the signal cutoff, and execute only after the cutoff.
- Exclude estimates created after actual earnings release time for that release.
- Distinguish Estimize community consensus from sell-side Wall Street consensus; do not call it analyst revisions without specifying source.
- Require minimum contributor count and minimum covered-constituent coverage. Report coverage gaps and sector bias.
- Compare incremental value against the same SPY price-only benchmark and identical drawdown targets before portfolio tests.
- Because the data begins in 2012, it cannot provide a full 2007 test. Treat 2012 onward as a separate later-period research arm, not as proof over the full cycle.

## Decision / next action

Estimize is the leading identified candidate for actual point-in-time estimate revisions. To proceed, obtain a research/testing sample or academic history pack with point-in-time combined_consensus / combined_estimates plus instruments and identifier history, and confirm allowed retention/derived-output use for this private research repository. Until a usable licensed file is provided, do not fabricate the history or use current snapshots as historical data.

## Current separate CPATAX work

The ALFRED CPATAX screen is still a macro-profit proxy and remains a separate experiment. It is not an analyst estimate-revision dataset. Workflow run 49623256122 had passed setup and pinned SPY hash validation, but the vintage-retrieval/model step remained in progress at the last status check, with no artifact available. Do not infer results until the run completes and its artifact is inspected.
