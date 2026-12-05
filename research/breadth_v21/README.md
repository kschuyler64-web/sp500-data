# Isolated S&P 500 breadth research

This is a separate, manually dispatched workflow. It does not modify or run alongside the nightly data update, does not write release assets, and has `contents: read` permission only. It downloads the upstream `Johnbrick123/sp500-data` `data` release's `prices.parquet` and `membership_intervals.parquet`, computes a source inventory, and runs the corrected v21.1 breadth builder only when source selection is explicit and unambiguous.

## First run

Dispatch **Isolated S&P 500 breadth research** from the Actions tab. Keep `point-in-time` membership and leave `source_priority` blank. If any ticker has multiple primary sources, the workflow deliberately skips the breadth build and uploads `source_inventory.csv`. Review the inventory and dispatch again with an explicit, complete comma-separated source priority. Supplemental `*-patch`, `*-splice`, and `carried-patch` rows are classified separately and retained by the builder; they do not belong in the priority list.

## Outputs

The Actions artifact contains the daily breadth series, metric-specific coverage, source-selection report, source inventory, input SHA-256 hashes, and run manifest. If source selection needs review, the first run contains the inventory and manifest but no breadth output. This fail-closed behavior is intentional.

## Important limitations

This workflow builds breadth inputs only. It does not yet run the SPY/BIL allocation backtests, fetch or align VIX, SPY/BIL execution prices, or Treasury returns. Those are separate inputs to the next research stage. The current-constituents mode is retained only as a survivorship-biased sensitivity; point-in-time is the default.
