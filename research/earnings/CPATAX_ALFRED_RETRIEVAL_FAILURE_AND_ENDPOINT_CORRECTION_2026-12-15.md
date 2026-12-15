# CPATAX point-in-time retrieval: failed runs and endpoint correction

**Date:** 2026-12-15  
**Status:** No predictive result; retrieval diagnosis in progress  
**Scope:** CPATAX incremental-value screen only. No changes to Leading Candidate A or B.

## Runs #6 and #7

| Run | ID | Result |
|---|---:|---|
| #6 | 49639711321 | Failed |
| #7 | 49640741598 | Failed |

Both runs passed Python/dependency setup and downloaded the pinned SPY Parquet file with the expected SHA-256:
13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba.

Both then failed on the first three-vintage request (2007-01-31 through 2007-03-30). The script attempted four requests, each with a 75-second read timeout, and received a ReadTimeout from fred.stlouisfed.org. No artifact was uploaded.

## Endpoint correction

The two failed runs used:
https://fred.stlouisfed.org/graph/fredgraph.csv

That is the current FRED graph CSV route, not the public keyless ALFRED historical-vintage route. The keyless vintage route is:
https://alfred.stlouisfed.org/graph/alfredgraph.csv

ALFRED vintage downloads pair repeated series IDs with comma-separated vintage dates. The official FRED observations API also supports vintage-date retrieval and output types 2, 3, and 4, but requires a registered API key. The user does not have one.

Sources:
- FRED observations API: https://fred.stlouisfed.org/docs/api/fred/series_observations.html
- ALFRED download help: https://alfred.stlouisfed.org/help/downloaddata
- Public graph endpoint behavior and batch testing: https://prismdatalab.com/posts/alfred-vintages-data-revisions.html

## Why this is not yet solved

The FRED-host tests do not establish whether the correct ALFRED endpoint is reachable. Earlier correct-host attempts also timed out:
- Run 49632854239: ALFRED host, batch size 12, 120-second timeout.
- Runs 49633539703 and 49633451737: ALFRED host, batch size 3, 75-second timeout and retries.

Therefore, the ALFRED endpoint has not been proven reachable from GitHub Actions, despite being the correct public endpoint.

## Isolated smoke test added

Files:
- research/alfred_endpoint_smoke_test.py
- .github/workflows/alfred-endpoint-smoke-test.yml

The test makes one request for CPATAX vintage 2018-12-31 against the correct ALFRED host and validates exact CSV header, sufficient observation count, numeric values, and no observation later than the requested vintage date. It does not need an API key, does not run the full predictive screen, and does not alter any allocation model.

Commits:
- Script: 4059319c2cfbc786622e0643032e993562d5491c
- Workflow: 65d7d82084184e9f045a16fe87cfe77c1b64cd3a

## Next action

Inspect the smoke-test Actions run(s). If the request succeeds, restore the full screen to the ALFRED hostname and resume with conservative batching and strict vintage validation. If it fails, stop repeating the same request and investigate a different official ALFRED download route or an authorized local transfer.

Do not use current-vintage FRED values as a substitute for historical point-in-time vintages. No CPATAX metrics or model conclusions exist yet.