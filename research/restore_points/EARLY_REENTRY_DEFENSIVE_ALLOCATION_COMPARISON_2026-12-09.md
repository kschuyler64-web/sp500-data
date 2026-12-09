# Early Reentry Defensive-Allocation Comparison — December 9, 2026

User approved using 75% IEF / 25% XLP while outside SPY. Experimental active state: 50% SPY + 37.5% IEF + 12.5% XLP; inactive state: 75% IEF + 25% XLP. This is not a change to Leading Candidate A.

Sample: 26 overlapping-merged drawdown/recovery episodes with common SPY/IEF/XLP coverage. Thirteen earlier episodes excluded because IEF data unavailable. Signals: +3% above running low or close-cross above 5-session SMA. Reversal: none, close below actual next-session entry open, or close below 99% of entry open. Monday gap-up suspension applies only to Friday close sell signal followed by Monday open above Friday close; require fresh close signal after suspension. 5 bps per traded side.

Mean episode returns:
- 3% trigger / 1% buffer: 4.36% standard; 4.64% Monday suspension.
- 3% trigger / exact reversal: 2.98%; 2.92%.
- 5-day SMA / 1% buffer: 4.95%; 5.27%.
- 5-day SMA / exact reversal: 4.32%; 4.57%.
- No reversal: 5.36% for 3% trigger; 5.67% for 5-day SMA.

Baselines: 100% defensive 75/25 IEF/XLP mean episode return 3.53%; 100% SPY buy-and-hold 7.56%. The staged 50% SPY sleeve improves over all-defensive in most variants but does not beat SPY buy-and-hold in this sample.

Caveat: this is an event-window screening study, not a continuous portfolio backtest. Next-session-open fills are scheduled but daily adjusted close-to-close returns are approximated with post-transition weights; overnight and intraday intervals are not split. No CAGR reported. A precise chronological portfolio simulation is still required. Frozen Leading Candidate A and its QQQ overlay remain unchanged.
