# Data / Methodology Register Addendum — 2026-12-09

## BPBCI and market-pattern specific safeguards

1. **Full-calendar rolling features:** calculate all rolling averages, breadth changes and volume averages on the complete SPY trading calendar first. Apply quality/verified filters only after rolling features are computed. Filtering first can make separated observations appear consecutive.
2. **Verified directional volume:** verified observations begin 2010-03-01. Do not use pre-2010 directional-volume observations as verified. Require the stored quality/status fields; never impute missing volume as zero.
3. **Exact-date breadth joins:** join breadth to SPY by exact trading date. Do not forward-fill or interpolate missing breadth/volume without a separately approved methodology.
4. **Two different pullback definitions must remain separate:**
   - Market Pattern Event Library: first close at least 5% below running all-time adjusted-close high; retrospective episode recovery boundary at 99% of event peak.
   - BPBCI daily trigger: SPY at least 5% below rolling 63-session high.
   The 39 all-time-high events and the earlier 32 BPBCI pullback episodes are different groupings. Do not mix their signal counts without an explicit event crosswalk.
5. **No eventual-trough anchor in live tests:** trough and trough-plus-N dates are retrospective labels. For point-in-time analysis, use observable anchors such as first close at least 5% below running high, or a predeclared signal date. The Dec 9 threshold-sequence experiment uses +5/+10/+20 sessions from the observable threshold crossing.
6. **Observable bounce is not confirmed low:** first close 3% above running low-to-date and first close above 5-day SMA can both be followed by lower lows. Preserve failure labels and do not call these confirmed bottoms.
7. **Event segmentation:** baseline 99%-of-peak recovery event grouping is retrospective and sensitivity-tested. Keep alternative segmentation variants and disclose small/long overlapping macro episodes; do not imply event independence.
8. **Chronological analog maturity:** for each query date, only prior event outcomes that fully matured by the query date are eligible. Fit normalization/scaling on the prior training set only. Do not split snapshots from one event into independent train/test samples.
9. **Outcome vs trigger separation:** future trough, recovery date, later lower low and forward returns may be outcome labels only. They cannot be features or trigger inputs.
10. **Accounting convention:** BPBCI and MPRHAM event studies use SPY adjusted-close proxies. They are not explicit issuer-cashflow portfolio backtests and do not include trading costs/execution.

## Verified reconstruction
The Dec 9 BPBCI reconstruction exactly matched the stored daily flags:
- 81 breadth-reversal daily flags.
- 10 breadth-plus-volume daily flags.
- Zero mismatches for both.

See `BPBCI_POINT_IN_TIME_MILESTONE_AUDIT_2026-12-09.md` and its manifest for exact input hashes and definitions.