# QQQ RSI Leadership-Gap Magnitude Diagnostic
**Date:** 2026-12-22  
**Inputs:** Archived monthly signal ledger and archived adjusted-close ETF price snapshot from the fixed-sizing explicit-cashflow audit artifact.  
**Scope:** Frozen Candidate A risk-on filter and existing 14-month monthly RSI QQQ-versus-SPY leadership rule. No rule or threshold changes.

## Question
Does the magnitude of the monthly RSI(14) gap, QQQ RSI minus SPY RSI, at an existing overlay entry or SPY Restore Point provide useful information about subsequent QQQ-versus-SPY relative returns?

## Reproducible method
- Gap = QQQ_RSI14 − SPY_RSI14, in RSI points.
- Entry = Candidate A risk-on and QQQ RSI strictly greater than SPY RSI, when the combined condition was false in the previous completed month.
- Restore Point = previous month had Candidate A risk-on and QQQ RSI greater than SPY RSI; current month remains Candidate A risk-on but QQQ RSI is no longer greater.
- Forward relative return = QQQ adjusted-close return divided by SPY adjusted-close return, minus one, from signal month-end to the last available session on or before the corresponding calendar-month horizon.
- This is a relative ETF adjusted-close proxy, not explicit portfolio accounting.
- The archived snapshot ends 2026-12-14. The May 2026 entry has a 6-month result but no complete 12-month result. The July 2026 Restore Point has a 3-month result but no complete 6- or 12-month result.

## Entry events and RSI gaps
There were 16 entry events. RSI gaps ranged from +0.045 to +11.072 points; median +3.254 points.

| Signal month | RSI gap at entry |
|---|---:|
| 2009-04 | +9.272 |
| 2009-08 | +6.070 |
| 2010-10 | +5.388 |
| 2012-06 | +2.747 |
| 2013-08 | +0.696 |
| 2014-07 | +3.450 |
| 2015-02 | +3.109 |
| 2015-10 | +4.754 |
| 2017-05 | +0.835 |
| 2018-02 | +5.018 |
| 2019-11 | +0.777 |
| 2020-04 | +11.072 |
| 2023-03 | +0.045 |
| 2023-05 | +3.400 |
| 2025-06 | +1.547 |
| 2026-05 | +1.606 |

### Does a larger entry gap predict stronger relative performance?
No persuasive evidence emerged.

Spearman rank correlation between entry RSI gap and subsequent QQQ-versus-SPY relative return:

| Horizon | n | Spearman correlation | p-value |
|---|---:|---:|---:|
| 1 month | 16 | +0.162 | 0.549 |
| 3 months | 16 | -0.082 | 0.762 |
| 6 months | 16 | -0.118 | 0.664 |
| 12 months | 15 | -0.443 | 0.098 |

The 12-month relationship is negative rather than positive: larger RSI gaps did not correspond to stronger subsequent QQQ relative returns in this small sample. It is not statistically persuasive and should not be converted into an inverse sizing rule.

A simple split at the sample median gap (+3.254) also fails to support larger-gap entries. The lower-gap half had mean 6-month relative return +2.27%, versus +1.18% for the higher-gap half. At 12 months, the corresponding means were +6.54% and +3.54%. These figures are highly sensitive to individual episodes and are descriptive only.

The 2019-11 entry is an influential observation. Removing it reduces mean 12-month relative return across the remaining 14 complete observations from +5.14% to +3.77%. It does not reverse the positive mean, but demonstrates concentration.

## Restore Point events and RSI gaps
There were 7 Restore Point events. The gap was negative at each event, ranging from -0.815 to -6.872 RSI points (median -2.706).

| Signal month | RSI gap at Restore Point |
|---|---:|
| 2012-10 | -2.141 |
| 2014-03 | -1.641 |
| 2017-06 | -4.879 |
| 2022-01 | -2.706 |
| 2023-04 | -0.815 |
| 2024-07 | -1.171 |
| 2026-07 | -6.872 |

The sample is too small to assess whether a deeper negative gap improves exit timing. The largest negative gap occurred in July 2026, but the snapshot provides only a three-month subsequent relative-return observation. No gap threshold or persistence requirement is justified.

## Transition-return recalculation and correction
Using the exact archived signal ledger and adjusted-close snapshot, the entry-event mean relative returns are:
- 1 month: -0.086% (8 of 16 positive)
- 3 months: +1.478% (13 of 16 positive)
- 6 months: +1.796% (11 of 16 positive)
- 12 months: +5.136% (13 of 15 positive)

The prior transition-attribution note stated +4.35% for the 12-month entry mean. The direct recalculation from the archived inputs gives +5.136%; this note supersedes that earlier summary figure. The earlier report's 2022 Restore Point six- and twelve-month figures are confirmed by this calculation at -5.514% and -10.967%, respectively.

For Restore Points, the recalculated means are:
- 1 month: +1.103% (4 of 7 positive)
- 3 months: +0.148% (3 of 7 positive)
- 6 months: +1.339% (4 of 6 positive)
- 12 months: +3.547% (5 of 6 positive)

The earlier transition note's Restore Point horizon summaries differ slightly; this recalculation uses the archived snapshot's last available trading date on or before each calendar-month horizon. The event-level returns should be considered authoritative for this calculation.

## Decision
1. RSI gap magnitude does not add a robust, monotonic signal at entry.
2. No threshold, graduated sizing, or gap-based delay is supported.
3. No Restore Point change is supported by seven events.
4. Keep Candidate A and B frozen; retain the 25% QQQ sizing variant as an unapproved challenger.
5. The most defensible next work is independent source-to-portfolio validation and prospective tracking, not further threshold mining in this small event sample.

## Limitations
- Only 16 entries and 7 Restore Points; the 12-month windows overlap.
- Adjusted-close prices are used for relative ETF returns, not issuer-level cashflow portfolio accounting.
- This is an in-sample descriptive analysis.
- RSI and base signal values are read from the archived monthly signal ledger, not independently recomputed here from raw prices.
