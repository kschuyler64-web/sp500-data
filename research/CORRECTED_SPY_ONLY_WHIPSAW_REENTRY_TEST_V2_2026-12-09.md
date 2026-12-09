# Corrected SPY-Only Whipsaw Reentry Test — V2

**Status:** Corrected implementation after user confirmation of holdings-preservation rule. Exploratory challenger only; no frozen model changed and no rule adopted.

## User-confirmed treatment
At an early-reentry trigger, buy SPY only for 50% of NAV. Retain the other 50% in the exact holdings and proportions present immediately before the trigger. Save those pre-entry holdings as the restoration state. If the early entry fails, sell the temporary SPY position and restore the saved holdings in full. If the underlying model independently returns to risk-on, follow the ordinary model allocation. In the QQQ arm, QQQ remains governed only by its existing completed-month RSI rule; QQQ is never purchased by the early-entry trigger.

The corrected engine implements this dynamically from a saved pre-entry holdings snapshot. It does not hard-code IEF/XLP as a new reentry basket. All historical early entries occurred while Candidate A was defensive (75% IEF / 25% XLP). Therefore, retaining half of those already-held defensive positions naturally produced 50% SPY / 37.5% IEF / 12.5% XLP. The corrected results numerically match the earlier implementation because the pre-entry holdings were identical at every early-entry event; the corrected implementation now encodes the actual rule and restores the saved portfolio rather than assuming a fixed basket.

## Method
- Sample: 2007-01-03–2026-12-03; 5,012 common sessions.
- Starting capital: $100,000; transaction cost: 5 bps per traded side.
- Completed daily closes; next eligible session open execution.
- Existing adjusted-open proxy engine, split into close-to-open and open-to-close intervals. This is not explicit issuer-distribution cashflow accounting.
- Frozen Candidate A and separate A+100% QQQ RSI overlay remain unchanged.
- Triggers: 3% above running low; 5-session SMA reclaim.
- Reversals: none; close below actual entry open; close below 99% of actual entry open.
- Monday suspension: Friday-close reversal suspended only if following Monday opens above Friday close; a fresh completed-close reversal is required.
- Failed 3% entries require a fresh lower close before rearming; failed SMA entries require a fresh reclaim cross.

## Preferred results: 3% running-low trigger / 1% buffered reversal / no Monday suspension

| Model | Ending value | CAGR | Max drawdown | Entries | Reversals |
|---|---:|---:|---:|---:|---:|
| Candidate A control | $886,913.76 | 11.5825% | -17.3093% | — | — |
| Candidate A + early SPY | $1,046,278.90 | 12.5122% | -21.8449% | 45 | 32 |
| Candidate A + QQQ100 control | $1,024,723.30 | 12.3947% | -19.0680% | — | — |
| Candidate A + QQQ100 + early SPY | $1,203,419.09 | 13.3055% | -22.9373% | 45 | 32 |

The challenger increased ending wealth by about $159,365 (+17.97%) for A and $178,696 (+17.44%) for A+QQQ100. CAGR improved by about 0.93 and 0.91 percentage points, respectively, while max drawdown deepened by about 4.54 and 3.87 percentage points. This is higher wealth/CAGR with worse drawdown, not demonstrated risk-adjusted improvement.

With Monday suspension enabled, ending values were $1,023,087 (A; max DD -23.42%) and $1,176,744 (A+QQQ100; max DD -23.54%); neither beat its no-suspension counterpart in this sample.

## Validation and caveats
- Rebuilt all 20 configurations with dynamic pre-entry holdings snapshots.
- Daily target weights sum to 100%; no negative weights.
- Early entry holds 50% SPY and exactly 50% of saved pre-entry holdings; QQQ is zero during the temporary early phase.
- All early entries occurred while the base model was defensive.
- Failed entries restore the exact saved pre-entry holdings.
- QQQ's monthly RSI rule was not changed.
- All summary performance metrics and event counts match the earlier package within tolerance because pre-entry holdings were 75% IEF / 25% XLP at every historical entry.
- Early-exposure session counts were recomputed from actual daily target weights; the prior counter had an entry/exit-day timing shift.
- Adjusted-open proxy accounting remains a limitation; active A has not been independently rebuilt using explicit issuer-distribution cashflows.
- The previous `one_way_turnover` label is gross turnover (sum of absolute weight changes); conventional one-way turnover is half that for a fully invested portfolio. Cost arithmetic applies 5 bps to gross traded notional.
- Do not optimize triggers/stops on this same sample or adopt the challenger without further accounting and out-of-sample validation.

## Reproducibility
The Library package `corrected_spy_only_whipsaw_reentry_v2_2026-12-09.zip` contains the corrected script, summary, daily path, trade ledger, manifest, and full report. The raw five-ETF input snapshot remains preserved separately in the Library.
