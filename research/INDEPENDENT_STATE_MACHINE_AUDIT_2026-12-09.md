# Independent State-Machine Audit — Client-Ready Candidates A and B
**Date:** 2026-12-09

A standalone independent implementation reproduced the 4% running-low rebound / 1% buffered reversal / 20-session volatility-decline gate mechanics without importing or executing the original parameter-grid engine.

- Sample: 5,012 sessions, 2007-01-03 to 2026-12-03.
- Candidate A and Candidate A+QQQ100: exact date alignment and zero daily target-weight mismatches for SPY, QQQ, IEF, and XLP.
- Both arms: 33 early entries, 25 reversals, exact matching entry/exit dates and raw SPY opening fills.
- Actual early-sleeve target allocation sessions: 893 per arm. The old `early_exposure_sessions` diagnostic of 885 is shifted due to counter placement; it is not an accurate count.
- Entry sleeve: 50% SPY plus 50% of exact saved pre-entry holdings in original proportions; QQQ never enters the early sleeve.
- Stop: completed close strictly below 99% of actual entry-session SPY open; restore exact saved holdings next session open.
- Rearm: fresh lower close below prior exit-signal close required.
- Monday suspension OFF; 5 bps per traded side unchanged.

**Warm-up behavior preserved for parity:** the original engine truncates the monthly SPY/XLU ratio series to the backtest start before calculating the 10-month change. This leaves the first ten in-sample monthly observations without a ratio signal and retains the initial 100% SPY default. The independent implementation preserved this source behavior; it was not silently corrected.

This is mechanical parity, not performance validation, independent cashflow reconstruction, out-of-sample proof, or live adoption. Next step: rebuild explicit distribution cashflows from these independently generated weights and reconcile to the December 9 report.