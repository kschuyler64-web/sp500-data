# QQQ RSI Sizing Diagnostic — 2026-12-08

## Status and scope

**Calculated exploratory challenger; no adoption.** Leading Candidate A remains frozen and unchanged.

This diagnostic asks whether partial QQQ exposure during the exact same risk-on months in which QQQ's 14-month monthly Wilder RSI leads SPY can retain some of the 100% QQQ growth premium while limiting the drawdown penalty.

All four strategies use the same canonical price rows, 5,012 common XNYS sessions (2007-01-03 through 2026-12-03), $100,000 initial capital, 5 bps per traded side, completed month-end signals, next common-session open execution, and the same adjusted-open proxy. Candidate A's signal remains the 10-month SPY/XLU adjusted-close ratio; defensive state remains 75% IEF / 25% XLP.

## Execution and validation

- Successful workflow run: [48073029405](https://github.com/kschuyler64-web/sp500-data/actions/runs/48073029405)
- Commit: `6600442d56bb140f41e6b9bdfa26bfe96a858815`
- Script: `research/qqq_rsi_sizing_diagnostic.py`, blob SHA `3d48c10e3e737a83e15dff3f7e93d69b2c36eedc`
- Artifact: `qqq-rsi-sizing-diagnostic`, ID `16173965560`
- ZIP size: 479,083 bytes
- ZIP SHA-256: `c116d5b11ad01f18412288dd22c02b37d38bdd62709a0c602371d9ca1a303fb2`
- Candidate A control reproduced the established ending value ($886,913.76), CAGR (11.5825%), and max drawdown (-17.3093%).
- The workflow validated 5,012 XNYS sessions for each of five required tickers (SPY, XLU, QQQ, IEF, XLP), with no duplicate date/ticker rows, null/nonpositive required prices, missing sessions, or extra sessions reported.
- The ZIP and all five output files were independently SHA-256 verified against the manifest.

### Output file hashes

| File | Bytes | SHA-256 |
|---|---:|---|
| summary.csv | 1,240 | dbd8bca89365fe0f5ce50db736064136af0f5cd67a81f50c48f266643bcf78e4 |
| daily_equity.csv | 1,967,564 | 941548964ac4c1284fb821d0ce2a0a9fde09b021e413477691182ee46636651d |
| monthly_signals.csv | 19,598 | c614ab385a7f76f9a3d915aea0a56d4d6d116a8521c6da05f8b69d9193a63757 |
| event_windows.csv | 4,972 | e0a7ee9dc49651d8f5f17a2891df6d24260e49defd847c84632bf925e4ee0d7d |
| methodology.json | 2,167 | a917c4a86755d71c915bd5622088ff2180adb59bc1bb99d234eb6dfba1d43956 |

## Full-sample results

| Strategy | Ending value | CAGR | Max DD | Ann. vol. | Sharpe (rf=0) | One-way turnover | Allocation changes |
|---|---:|---:|---:|---:|---:|---:|---:|
| Frozen Candidate A control | $886,913.76 | 11.5825% | -17.3093% | 12.2837% | 0.9553 | 60.0 | 30 |
| QQQ 100% when leading | $1,024,723.30 | 12.3947% | -19.0680% | 14.1878% | 0.8961 | 86.0 | 43 |
| QQQ 50% / SPY 50% when leading | $960,378.61 | 12.0293% | -17.1934% | 13.0086% | 0.9399 | 73.0 | 43 |
| QQQ 25% / SPY 75% when leading | $924,614.77 | 11.8160% | -16.5447% | 12.5833% | 0.9522 | 66.5 | 43 |

### Increment versus Candidate A

| Variant | Ending wealth difference | CAGR difference | Max-DD change | Volatility change | Sharpe change |
|---|---:|---:|---:|---:|---:|
| 100% QQQ | +$137,809.54 (+15.54%) | +0.8122 pp | 1.7587 pp deeper | +1.9041 pp | -0.0592 |
| 50% QQQ | +$73,464.85 (+8.28%) | +0.4468 pp | 0.1159 pp shallower | +0.7249 pp | -0.0154 |
| 25% QQQ | +$37,701.01 (+4.25%) | +0.2335 pp | 0.7646 pp shallower | +0.2996 pp | -0.0031 |

Average portfolio weights:
- Candidate A control: SPY 62.49%, IEF 28.13%, XLP 9.38%.
- 100% QQQ variant: SPY 21.31%, QQQ 41.18%, IEF 28.13%, XLP 9.38%.
- 50% QQQ variant: SPY 41.90%, QQQ 20.59%, IEF 28.13%, XLP 9.38%.
- 25% QQQ variant: SPY 52.19%, QQQ 10.30%, IEF 28.13%, XLP 9.38%.

There were 140 valid risk-on month-end observations; QQQ RSI led SPY in 98 (70%). Defensive exposure was unchanged at 37.51% of sessions. All variants incurred 43 allocation changes because the overlay state toggled in the same months; turnover differed with sizing.

## Correction-window comparison

Peak-to-trough portfolio returns for the 11 frozen review windows:

| Event | Candidate A | 100% QQQ | 50% QQQ | 25% QQQ |
|---|---:|---:|---:|---:|
| Great Recession | -4.31% | -4.31% | -4.31% | -4.31% |
| May–Aug 2015 | -11.86% | -11.09% | -11.44% | -11.64% |
| Nov 2015–Feb 2016 | -0.99% | -1.13% | -1.06% | -1.02% |
| Jan–Feb 2018 | -10.10% | -10.10% | -10.10% | -10.10% |
| Sep–Dec 2018 | -7.35% | -8.05% | -7.67% | -7.50% |
| Feb–Mar 2020 | -1.65% | -1.65% | -1.65% | -1.65% |
| Jan–Oct 2022 | -13.91% | -17.29% | -15.60% | -14.75% |
| Jul–Oct 2023 | -9.97% | -9.87% | -9.91% | -9.93% |
| Feb–Apr 2025 | +0.57% | +0.57% | +0.57% | +0.57% |
| Jan–Mar 2026 | -8.88% | -8.88% | -8.88% | -8.88% |
| Oct–Nov 2026 | -11.46% | -11.46% | -11.46% | -11.46% |

The 50% and 25% variants each beat Candidate A in two windows, lagged in three, and were unchanged in six (rounding may make tiny differences appear identical). Both retain some of QQQ's 2015 upside protection but worsen the 2018 Q4 and 2022 declines; the 25% allocation moderates those losses substantially relative to 100% QQQ.

## Interpretation

1. **100% QQQ is not a risk-adjusted improvement.** It adds the most wealth, but its max drawdown is materially deeper, volatility rises, Sharpe falls, and turnover increases.
2. **50% QQQ is a growth compromise, not a drawdown solution.** It adds 8.28% ending wealth and 0.45 pp CAGR, while max drawdown is only 0.12 pp shallower—effectively similar to Candidate A—and volatility and turnover rise.
3. **25% QQQ is the more balanced candidate in this fixed comparison.** It adds 4.25% ending wealth and 0.23 pp CAGR, improves maximum drawdown by 0.76 pp, and has only a very small Sharpe reduction. Its volatility increase is modest. This is the strongest balance of the two partial-sizing alternatives, but the advantage is not large.
4. Neither partial-size variant beats Candidate A on Sharpe, and neither improves every correction window. The gains are historical sample findings, not evidence of a durable forward advantage.

## Limitations and decision

- This run uses the same adjusted-open proxy as the corrected QQQ Restore Point study: adjusted open is approximated as raw open × adjusted close / raw close. It is **not** a fully reconciled explicit distribution cashflow ledger. Treat results as exploratory and subject to that accounting limitation.
- The monthly signal export includes a final December 2026 resample label even though source data end on December 3; that incomplete final month cannot trigger a trade within the tested portfolio window. It should be excluded or clearly marked in any subsequent signal export. It does not affect the reported daily portfolio through December 3.
- This sizing test was prespecified; no additional QQQ weights were optimized. Do not continue tuning 10%, 20%, 30%, etc. on this same sample.
- **No model change is approved.** Leading Candidate A remains the active, frozen model. Keep the 25% QQQ sizing variant as the strongest challenger from this experiment, and the 50% variant as a secondary comparator. Any promotion requires explicit user authorization and stronger validation, ideally including explicit distribution accounting and an out-of-sample or forward paper-tracking period.

## Artifact

GitHub Actions artifact: [qqq-rsi-sizing-diagnostic (16173965560)](https://github.com/kschuyler64-web/sp500-data/actions/runs/48073029405/artifacts/16173965560)
