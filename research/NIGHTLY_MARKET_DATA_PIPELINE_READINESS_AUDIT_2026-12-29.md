# Nightly Market-Data Pipeline Readiness Audit — 2026-12-29

## Purpose

Determine what remains necessary to restart the nightly market-data pipeline after the S&P 500 constituent-source rename repair. This is operational readiness work only; it does not change either settled investment candidate.

## Confirmed main-branch failure

- Workflow: `Nightly market data update`
- Workflow ID: `441537971`
- Failed scheduled run: `52408902323`
- Run date: 2026-12-28 23:31 UTC
- Main-branch commit: `8227bd26ae42a46dab4b1b3b1468413e6e45df70`
- Job: `162115726942`
- Failure point: `python build_universe.py`
- Exact exception: HTTP 404 while pandas attempted to read the old historical S&P 500 constituents URL.
- All downstream steps were skipped: `bridge_membership.py`, `fetch_prices.py`, optional Tiingo delisted recovery, `compute_adjusted.py`, `verify.py`, and `tools/nightly_guard.py`.
- The failure was before any ETF price refresh. This run produced no new synchronized market-data snapshot.

Run: https://github.com/kschuyler64-web/sp500-data/actions/runs/52408902323

## Important secondary finding: no prior data release exists

Inspection of the repository's GitHub Releases collection returned an empty list (`[]`) on 2026-12-29.

The failed workflow log independently confirms that each of the five attempted downloads in the `Download previous dataset` step reported `release not found`:
- `raw.tar.zst`
- `tiingo_progress.json`
- `relabels.csv`
- `cross_source_ledger.csv`
- previous `prices.parquet`

The workflow's restore commands are intentionally permissive (`|| true`), so absence of the release did not itself stop the job. However, it means the next successful run cannot restore the expected prior raw store, previous prices, Tiingo progress, or cross-source ledger from the `data` release.

The current `fetch_prices.py` design explicitly performs a full historical re-pull of live tickers every run because Yahoo restates historical prices and distributions. Thus, a cold full rebuild may still be possible after the membership fix, but it has not yet been demonstrated. The nightly guard's history-vs-prior-release comparison also lacks its normal previous-price input until a valid release is created.

## Membership repair verification

The isolated repair branch `fix/sp500-membership-source-paths-2026-12-29` passed both:
- Push-triggered smoke test: https://github.com/kschuyler64-web/sp500-data/actions/runs/52552246876
- Pull-request-triggered smoke test: https://github.com/kschuyler64-web/sp500-data/actions/runs/52552259331

Both runs successfully executed `build_universe.py` and membership source/schema/output assertions. The branch head is `c66e2cae8ece80e801bc608eb84745a3464c88f6`.

This confirms the renamed upstream membership inputs and builder. It does **not** confirm price fetching, Tiingo recovery, adjustment computation, issuer distributions, verification, nightly guard, or publication.

Draft PR #6 remains open and unmerged:
https://github.com/kschuyler64-web/sp500-data/pull/6

## Recommended controlled recovery sequence

1. Keep PR #6 isolated until reviewed/authorized; do not silently merge or alter `main`.
2. Before a production scheduled run, prepare a no-publication, isolated full-pipeline validation on the repaired code path. It should run the membership build, bridge, price fetch, adjustment, verification, and nightly guard, but must not upload/overwrite the shared `data` release.
3. Record whether `TIINGO_API_KEY` is available to the run and whether delisted recovery executes. Do not expose secrets in logs.
4. If the isolated full build succeeds, preserve the complete output as a dated, immutable Actions artifact, including the prices file, raw input snapshot or archive, universe files, verification report, nightly guard report, cross-source ledger, and hashes.
5. Only after the full validation is reviewed and the user authorizes production recovery should the main nightly workflow be restarted and the first `data` release published. Confirm that the release contains all expected assets and that a subsequent run successfully restores them.
6. Do not begin the CNN Candidate A/B exact retest or NFCI prospective shadow until the synchronized price/distribution data snapshot and provenance are available.

## Research impact

- Candidate A and Candidate B remain unchanged and controlling.
- No model backtest was started from stale or mismatched inputs.
- The CNN Fear & Greed archive integrity work remains provisional; the archive was structurally checked, but official-endpoint reconciliation remains outstanding.
- The key current blocker is broader than the constituent URL: the repository has no published prior data release, so recovery must validate both a complete cold build and the subsequent persistence/restore cycle.
