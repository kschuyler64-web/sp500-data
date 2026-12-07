# Leading Candidate A — Drawdown Event Review

**Research date:** 2026-12-07  
**Model:** Frozen Leading Candidate A — SPY/XLU 10-month relative ratio, 75% IEF / 25% XLP defensive state  
**Status:** Historical event review; no model rules changed and no live approval implied.

## 1. Frozen model and source artifacts

- Signal: completed month-end SPY adjusted-close / XLU adjusted-close ratio versus its value 10 completed months earlier.
- If the ratio is higher: 100% SPY.
- If equal or lower: 75% IEF / 25% XLP.
- Execute at the next common trading-session open.
- Candidate A cost: 5 bps per traded side.
- Initial capital in the model artifact: $100,000.

Primary strategy path: GitHub Actions run `47709090615`, artifact `16012188418`, file `xlu-ratio-momentum-results_2026-12-06.zip`. SHA-256: `c17ba0ba537facd9bd73d2e6c98dd9fddaf7ffa2669252b10df1ee1e270eba37`.

SPY benchmark: `SPY_XLU_BIL_explicit_cashflow_inputs_2007-05-30_2026-12-03.csv` in the Library. SPY total return was reconstructed from split-adjusted, dividend-excluded close and the daily distribution ledger using the close-to-close total-return factor `(current close + current-date distribution) / prior close`. The reconstructed Jan 3, 2007–Dec 3, 2026 SPY buy-and-hold result reproduces the strategy package's SPY benchmark: $749,938.50 from $100,000, 10.6465% CAGR, and -55.2014% maximum drawdown.

**Important limitation:** Candidate A's original daily path uses the package's adjusted-open approximation (`raw open * adj_close / raw close`), not the later explicit-cashflow engine. Therefore these are the best event-level readings from the original frozen-model artifact, but not a fully reconciled explicit-cashflow re-backtest of Leading Candidate A. Do not confuse this with the separate Dec 7 SPY 10-month-SMA/BIL A/E explicit-cashflow study; that is a different historical model.

## 2. Full-period and post-Great-Recession comparison

| Period / metric | Leading Candidate A | SPY buy-and-hold |
|---|---:|---:|
| Full sample ending value, Jan 3 2007–Dec 3 2026 | $886,913.76 | $749,938.50 |
| Full sample CAGR | 11.5825% | 10.6465% |
| Full sample maximum drawdown | -17.3093% | -55.2014% |
| Return from Mar 9 2009 trough to Dec 3 2026 | +726.60% | +1,392.89% |
| CAGR from Mar 9 2009 trough to Dec 3 2026 | 12.6471% | 16.4650% |
| Growth multiple after Mar 9 2009 | 8.266x | 14.929x |

The full-period result is not evidence of persistent post-crisis outperformance. Candidate A's full-sample edge is substantially attributable to avoiding the 2007–09 collapse. On equal $100,000 capital invested at the March 9, 2009 trough, the post-crisis multiples imply approximately $826,602 for Candidate A versus $1,492,893 for SPY by Dec 3, 2026.

With both portfolios normalized to $100,000 on Jan 3, 2007:
- At the March 9, 2009 trough, Candidate A stood at approximately $107,296 versus $50,234 for SPY.
- By Dec 3, 2026, Candidate A stood at $886,914 versus $749,938 for SPY.
- Candidate A's relative wealth advantage over SPY was about 2.136x at the GFC trough, but only 1.183x by the end of the sample. SPY substantially narrowed the relative gap during the long post-GFC bull market.

The strategy's dollar profits accumulated mostly after the GFC, but the *relative advantage over buy-and-hold* was created primarily by the GFC protection. This distinction is essential.

## 3. Frozen ten-event set (9%+ S&P 500 closing-price declines)

For each event, the S&P column is the closing-price decline used to define the historical event. The SPY total-return column includes distributions over the same peak-close to trough-close interval. Candidate A return is its portfolio NAV change over those same dates, at 5 bps. “Worst A drawdown” is the deepest decline from Candidate A's running NAV high-water mark within the event window; it need not occur on the S&P trough date.

| S&P 500 peak → trough | S&P price decline | SPY total return | Candidate A return | Worst A drawdown in window | A allocation at peak → trough |
|---|---:|---:|---:|---:|---|
| May 21–Aug 25, 2015 | -12.4% | -11.86% | -11.86% | -11.91% | 100% SPY → 100% SPY |
| Nov 3, 2015–Feb 11, 2016 | -13.3% | -12.81% | -0.99% | -4.63% | 100% SPY → 75/25 IEF/XLP |
| Jan 26–Feb 8, 2018 | -10.2% | -10.10% | -10.10% | -10.10% | 100% SPY → 100% SPY |
| Sep 20–Dec 24, 2018 | -19.8% | -19.34% | -7.35% | -9.72% | 100% SPY → 75/25 IEF/XLP |
| Feb 19–Mar 23, 2020 | -33.9% | -33.70% | -1.65% | -5.42% | 75/25 IEF/XLP → 75/25 IEF/XLP |
| Jan 3–Oct 12, 2022 | -25.4% | -24.50% | -13.91% | -14.57% | 100% SPY → 75/25 IEF/XLP |
| Jul 31–Oct 27, 2023 | -10.3% | -9.97% | -9.97% | -9.97% | 100% SPY → 100% SPY |
| Feb 19–Apr 8, 2025 | -18.9% | -18.76% | +0.57% | -2.78% | 75/25 IEF/XLP → 75/25 IEF/XLP |
| Jan 27–Mar 30, 2026 | -9.1% | -8.88% | -8.88% | -8.88% | 100% SPY → 100% SPY |
| Oct 6–Nov 20, 2026 | -11.6% | -11.46% | -11.46% | -11.46% | 100% SPY → 100% SPY |

### Event interpretation

- Candidate A materially reduced losses in five of the ten events: 2015–16, 2018 Q4, COVID, 2022, and 2025.
- In the other five, it remained 100% SPY throughout and therefore tracked SPY's total return closely.
- It was already defensive before the COVID and 2025 peaks.
- It shifted to defensive during the 2015–16 decline on Jan 4, 2016; during 2018 Q4 on Nov 1, 2018; and during the 2022 decline on Apr 1, 2022.
- It did not protect against the 2015 summer decline, February 2018 decline, 2023 correction, or either 2026 event.

## 4. Separate Great Recession comparison

The GFC is not part of the frozen “last ten 9%+ events” set, so it is shown separately rather than silently mixed into that sample.

| S&P 500 peak → trough | S&P price decline | SPY total return | Candidate A return | Worst A drawdown in window | A allocation at peak → trough |
|---|---:|---:|---:|---:|---|
| Oct 9, 2007–Mar 9, 2009 | -56.8% | -49.77% | -4.31% | -9.92% | 100% SPY → 75/25 IEF/XLP |

Candidate A switched to its defensive allocation on Dec 3, 2007. Its worst in-window drawdown occurred earlier, on Nov 26, 2007; it subsequently recovered much of that decline while the broad market continued lower.

The model started Jan 3, 2007 at $100,000, stood at $112,133 on Oct 9, 2007, and at $107,296 on Mar 9, 2009. Thus it entered the post-GFC period with a modest gain over its initial capital, while SPY buy-and-hold had fallen to approximately $50,234.

## 5. The model's worst drawdown was not in the GFC

Candidate A's full-sample maximum drawdown of -17.3093% occurred from Apr 29, 2011 to Aug 8, 2011, while the model was still 100% SPY. The broader S&P 500 decline from Apr 29 to Oct 3, 2011 was approximately -19.4%; Candidate A's peak-to-trough portfolio return through Oct 3 was -9.10%, and it was defensive by the Oct 3 trough. This is outside the frozen last-ten event set, but it identifies the actual source of Candidate A's maximum drawdown.

## 6. Conclusion

1. The Great Recession was the primary source of Candidate A's *full-period relative outperformance* versus SPY buy-and-hold. Removing that period changes the conclusion: from Mar 9, 2009 onward, Candidate A materially lagged SPY's CAGR and cumulative return.
2. Candidate A nevertheless showed useful protection in several later selloffs—especially COVID, 2022, 2018 Q4, and 2025. It was not solely a one-crisis artifact in its ability to reduce losses during selected declines.
3. The model did not protect in every correction. It remained fully invested through five of the ten frozen episodes, and its largest drawdown occurred in 2011.
4. The right interpretation is therefore: **a crisis-sensitive risk-reduction model with meaningful historical drawdown control, but not a strategy that has demonstrated superior compounding across the post-2009 bull market.** Its full-sample CAGR advantage should not be presented without the post-GFC holdout comparison.
5. No model rule was changed. This report is diagnostic only and does not approve a live allocation.

## 7. Reproducibility

- Strategy package SHA-256: `c17ba0ba537facd9bd73d2e6c98dd9fddaf7ffa2669252b10df1ee1e270eba37`.
- Strategy row: `SPY_XLU10m_IEF75_XLP25`, `cost_bps=5`.
- Daily NAV fields: `date`, `equity`, `weight_SPY`, `weight_IEF`, `weight_XLP`.
- SPY benchmark input: `SPY_XLU_BIL_explicit_cashflow_inputs_2007-05-30_2026-12-03.csv`; use SPY `close` and `dividends` fields.
- Event selection: the frozen ten 9%+ closing-price declines from Dec 2, 2026 project notes; two distinct 2015–16 declines and both 2026 declines retained as separate events.
