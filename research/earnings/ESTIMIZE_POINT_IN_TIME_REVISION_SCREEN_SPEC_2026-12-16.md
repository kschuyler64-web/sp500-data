# Estimize point-in-time earnings-revision screen — preregistered specification

**Status:** PENDING DATA ACCESS. This is a research specification, not a result. It does not alter frozen Leading Candidate A.

## 1. Research question

Does point-in-time, constituent-level earnings-estimate revision breadth add out-of-sample warning information beyond the existing fixed SPY price-feature baseline for subsequent material SPY drawdowns?

This is an incremental-predictive-value screen only. It is not a standalone trading strategy, allocation rule, or candidate promotion.

## 2. Source and access gate

Estimize's current documentation describes:
- Daily point-in-time consensus snapshots, never restated; each row is the consensus as it stood at the end of that day.
- Individual estimate/revision rows with UTC creation timestamps; revisions are new records.
- Stable instrument IDs; ticker and CUSIP fields may be export-date identifiers and must not be treated as permanent historical keys.
- Academic research access to historical files, and institutional point-in-time history back to 2012.
- Premium Plus API history is limited to one year according to the current data dictionary; it is not a substitute for the full historical file pack.

Official references:
- https://www.estimize.com/data_dictionary
- https://www.estimize.com/access/academic
- https://www.estimize.com/data_access_faq

Do not scrape gated content, bypass authentication, or use current consensus snapshots as historical observations. Obtain a research/testing sample or academic history pack. Confirm permitted retention of raw data, derived features, and private-repository storage before committing any licensed raw data. Until access is granted, this work is BLOCKED at data acquisition.

## 3. Minimum required files / fields

Request the point-in-time US Equity EPS history pack and its documentation, including:
- consensus history: snapshot date, instrument_id (or a documented stable join path), fiscal year/quarter, reports_at, weighted EPS, simple-mean EPS, dispersion, contributor count, Wall Street EPS consensus, actual EPS;
- individual estimates: estimate ID, release ID, instrument ID, contributor ID, EPS, created_at, flagged status;
- releases: release ID, instrument ID, fiscal period, expected/actual report timestamp;
- instruments and dated identifier history (or complete mapping needed to reconcile instrument_id to security identity);
- splits file or unadjusted files if needed to verify split adjustment;
- README/schema, coverage dates, known gaps, and file checksums.

Do not infer missing fields or assume ticker is a stable key.

## 4. Universe and point-in-time membership

- Use the then-current S&P 500 constituents at each monthly signal date, not today's constituents backfilled historically.
- Use dated membership and stable security/instrument identifiers.
- The expected test start is the first date on/after January 2012 for which both complete Estimize coverage and valid point-in-time membership can be established. Report actual usable start/end dates.
- Report total constituents, covered constituents, coverage percentage, and sector coverage at every monthly observation.
- Do not impute missing estimates as unchanged or neutral.
- A month with insufficient universe coverage is marked unavailable, not silently filled.

## 5. Signal construction (predeclared primary features)

Use the last consensus snapshot dated on or before the completed XNYS month-end. No data timestamped after that cutoff may enter the feature. A signal computed at month-end is evaluated against future SPY outcomes beginning after that cutoff.

For each eligible constituent and each fiscal release:
- Use the same comparable forward fiscal period across the two snapshot dates.
- Primary revision window: compare current weighted EPS consensus with the most recent available snapshot at or before 30 calendar days earlier.
- Secondary robustness window: 90 calendar days.
- Exclude a release once its actual report timestamp has occurred; do not compare post-report estimates with pre-report expectations.
- Exclude flagged individual estimates if reconstructing consensus from estimate rows; prefer Estimize's published point-in-time consensus snapshots for the primary series.
- Apply documented split adjustments consistently. Check for negative, zero, and near-zero EPS denominators; do not calculate unstable percentage changes across sign changes.

Primary aggregate feature:
1. Negative revision breadth: percentage of covered constituents whose comparable forward EPS consensus decreased over 30 calendar days.

Secondary predeclared features:
2. Net revision breadth: percentage up minus percentage down.
3. Median cross-sectional percentage change in forward EPS consensus, calculated only where denominator/sign rules are satisfied.
4. 90-day negative revision breadth.
5. Revision breadth acceleration: current 30-day negative breadth minus its value one month earlier.
6. Sector-neutral negative revision breadth, computed as the equal-weight average of sector-level breadths where coverage thresholds are met.
7. Consensus dispersion and contributor-count coverage as quality controls, not standalone primary predictors.

Do not combine several features into an optimized composite before demonstrating single-feature incremental value.

## 6. Coverage and quality controls

Before modeling, report:
- monthly constituent coverage overall and by GICS sector;
- proportion of covered constituents with at least the minimum contributor count (test thresholds of 2 and 3 only as declared sensitivity checks);
- stale snapshot frequency and missing release history;
- identifier mapping failures, duplicate instrument/release/date rows, split adjustments, EPS sign changes, and post-report records;
- whether Estimize weighted consensus and simple mean lead to materially different results.

Primary breadth is eligible only if at least 60% of S&P 500 constituents and at least 50% of sectors have valid data that month. Also report sensitivity at 70% constituent coverage. Do not backfill missing constituents.

## 7. Predictive test

Use the same SPY price-only benchmark feature definitions and target labels as the CPATAX screen, on the overlapping period only:
- 20-session future drawdown event: at least -5%.
- 60-session future drawdown event: at least -8%.
- Logistic regression with standardized features and fixed regularization C=1.
- Compare price-only, revisions-only, and price-plus-revisions.
- No feature selection or hyperparameter tuning on the holdout.
- Preserve a chronological train/holdout split; choose the split only after actual valid Estimize sample coverage is known, then record it before examining holdout results.
- Purge training observations whose target horizon crosses the training cutoff.
- Report AUC, Brier score/skill, calibration, top-decile event rate/recall, and sample counts.
- Include monthly-only observations and predeclared subperiod checks as diagnostics, while clearly reporting reduced sample size.

The comparison must use identical dates and labels for price-only and combined models. If coverage gaps cause differing samples, rerun the price-only benchmark on the exact Estimize-valid subset.

## 8. Decision rules

- A feature is not useful merely because its standalone AUC exceeds 0.50.
- Require incremental improvement versus price-only in both discrimination and probability quality, with directionally consistent results across target horizons and reasonable coverage thresholds.
- Mixed results remain exploratory; do not promote a portfolio overlay.
- If the dataset is too sparse or sector-biased, stop and report infeasibility rather than loosen thresholds after seeing results.
- Any promising result must be independently replicated on a later untouched chronological period or separate data vintage before portfolio testing.

## 9. Explicit limitations

- Estimize history begins in 2012; it cannot validate the full 2007–present cycle.
- Estimize consensus is crowdsourced and distinct from sell-side consensus, although a Wall Street consensus field is included.
- S&P membership and stable identifier mapping are essential to avoid survivorship and ticker-history errors.
- A predictive screen is not a portfolio backtest and does not establish investable alpha.
- Leading Candidate A remains frozen and unchanged throughout this research.

## 10. Immediate next step

Request an academic/research sample covering at least 2012–2026, explicitly including consensus history, individual estimates, releases, instruments/identifier mapping, and schema/coverage documentation. Ask for the cost, allowed private research use, raw-data retention/storage restrictions, and whether derived aggregate features may be retained in a private GitHub repository. No paid subscription or license is authorized by this specification.
