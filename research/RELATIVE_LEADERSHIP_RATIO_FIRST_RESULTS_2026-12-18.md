# Relative Leadership Ratio Screen — First Results
**Date:** 2026-12-18  
**Status:** EXPLORATORY / NOT ADOPTED  
**Code:** `research/relative_leadership_ratio_event_study.py`  
**Workflow:** [Run 50338421456](https://github.com/kschuyler64-web/sp500-data/actions/runs/50338421456)  
**Artifact:** `relative-leadership-ratio-event-study` (ID 17246225144)  
**Code commit:** `053c805a7aeeff53f491c532345dc3888f7197f6`

## Question
Do daily relative-leadership signals from VUG/VTV (growth/value) and VDC/VCR (consumer staples/discretionary) provide early warning of SPY weakness or useful reentry confirmation?

## Data and timing
- Yahoo Finance through yfinance; daily OHLC downloaded with `auto_adjust=True`.
- Five tickers: VUG, VTV, VDC, VCR, SPY.
- 5,759 common daily observations, 2004-01-30 through 2026-12-18.
- Main evaluation window: 2007-01-01 through 2026-12-18.
- Ratios use adjusted close. Signals use completed daily close; forward SPY outcomes begin at the next common-session open.
- This is a secondary-source exploratory screen, not an audited total-return portfolio backtest. Yahoo adjusted OHLC should be validated before any adoption.

## Predefined signal families
For each ratio:
- Ratio crosses below EMA(20).
- Ratio crosses below SMA(50).
- EMA(20) crosses below SMA(50).
- SMA(50) crosses below SMA(200).
- RSI(14) crosses below 50.
- MACD(12,26,9) crosses below its signal line.

The screen measures SPY 20- and 60-session forward returns and maximum adverse excursion after each event. It does not simulate a portfolio or change either existing candidate.

## Main finding: individual bearish crosses were not reliable forward downside warnings
The event days generally had positive average forward SPY returns. Selected results:

| Pair / bearish signal | Events | SPY forward 20d | SPY forward 60d |
|---|---:|---:|---:|
| VUG/VTV ratio crosses below EMA20 | 336 | +1.24% | +2.49% |
| VUG/VTV ratio crosses below SMA50 | 188 | +0.79% | +1.82% |
| VUG/VTV EMA20 crosses below SMA50 | 58 | +0.51% | +1.97% |
| VUG/VTV SMA50 crosses below SMA200 | 16 | +1.34% | +4.06% |
| VDC/VCR ratio crosses below EMA20 | 345 | +0.69% | +2.04% |
| VDC/VCR ratio crosses below SMA50 | 192 | +0.69% | +1.95% |
| VDC/VCR EMA20 crosses below SMA50 | 58 | +1.50% | +1.48% |
| VDC/VCR SMA50 crosses below SMA200 | 14 | -1.84% | +3.63% |

The unconditional daily forward SPY averages over the same sample were +0.87% at 20 sessions and +2.73% at 60 sessions. The individual bearish crossover events therefore do not show a consistent negative forward-return advantage. A few small differences exist, but the slow crossover samples are especially small.

The unadjusted Mann–Whitney p-values in the raw event metrics are descriptive only. Forward-return windows overlap heavily, event observations are not independent, and the unconditional comparison includes event days. These p-values are not valid evidence of statistical significance or a basis for selection.

## Combined confirmation: a potentially useful research lead, not a validated signal
A separate descriptive calculation identified 19 occasions when the VUG/VTV and VDC/VCR MACD lines both crossed above their signal lines within two sessions of one another.

- Mean SPY forward return: +2.15% over 20 sessions and +3.63% over 60 sessions.
- Positive 60-session SPY return in 63.2% of these cases.
- Small sample; no claim of statistical significance.

This is worth further study as a possible reentry condition, but it does not yet demonstrate a robust edge.

### November 2026 observation
The growth/value MACD bullish cross occurred on **November 18, 2026**; the staples/discretionary MACD bullish cross occurred on **November 16, 2026**. Thus the two ratios did give a close-together bullish MACD confirmation, with the second signal available after the November 18 close and next-session execution on November 19.

However, the SPY return from the next-session open after the November 18 signal through the following 20 sessions was approximately **-2.48%**, with a maximum adverse excursion of approximately **-6.63%**. The subsequent short-term recovery did not make this a clean reentry. The observation matches the timing the user recalled, but it also illustrates the danger of treating a momentum crossover as a dependable bottom signal.

## October 2026 observation
For the adjusted-close data and the exact crossover definitions in this screen:
- VUG/VTV crossed below its 20-day EMA on October 14.
- VUG/VTV crossed below its 50-day SMA on October 16.
- Its 20-day EMA crossed below its 50-day SMA on October 27.
- Its 50-day SMA crossed below its 200-day SMA on November 17.
- VDC/VCR crossed below its 20-day EMA on October 28.

Therefore, the exact October 9 early-warning observation from the chart is not reproduced by these specific crossover rules. The ratio was already rolling over, but it had not yet crossed below the 20-day EMA in this adjusted-close dataset. This discrepancy may reflect the chart's ratio construction, intraday versus closing observations, or a visual slope/turning-point judgment rather than a formal crossover. It must be reconciled before calling October 9 a confirmed signal.

## Historical episode observations
The first bearish ratio signals were uneven:
- 2007–09: VUG/VTV EMA20 cross came after SPY was already down about 5.4% from its peak; defensive-ratio EMA20 cross came after about 16% drawdown.
- 2015: VDC/VCR EMA20 cross was relatively early (about 0.8% below the SPY peak); VUG/VTV EMA20 cross came after about 2% drawdown.
- February 2018 volatility shock: VUG/VTV EMA20 cross came after about 1.7% drawdown; slow SMA50/SMA200 cross came after about 7.9%.
- 2018 Q4: VDC/VCR EMA20 cross came about two sessions after the SPY peak, with SPY down about 0.4%; VUG/VTV EMA20 cross came later, after about 1%.
- COVID decline: VDC/VCR SMA50 cross occurred after SPY had already fallen about 12.4%; VUG/VTV EMA20 cross was later still.
- 2022: VDC/VCR EMA20 cross occurred on the SPY peak date; VUG/VTV EMA20 cross came after SPY was down about 6.2%.
- 2025: VUG/VTV EMA20 cross occurred on the SPY peak date; VDC/VCR EMA20 cross came after about 6.1% drawdown.
- 2026: VUG/VTV EMA20 cross came about six sessions after the October 6 SPY peak, with SPY down about 1.2%; VDC/VCR EMA20 cross came about 16 sessions after the peak, with SPY down about 0.9%.

These episode observations are descriptive and not a portfolio result. They show that leadership can deteriorate early in some episodes, but its timing varies materially across regimes.

## Interpretation
1. The VUG/VTV and VDC/VCR ratios are useful market-leadership diagnostics, but an isolated bearish crossover is not a dependable sell signal.
2. VDC/VCR occasionally turns early, notably in the 2018 Q4 and 2022 episodes, but is not consistently early.
3. The close-together bullish MACD crosses may be worth testing as reentry confirmation. The November 2026 example is a caution: it fired before a further SPY decline.
4. Relative ratios describe relative price performance; they do not establish literal ETF fund flows.
5. Neither existing candidate is changed. No allocation recommendation follows from this screen.

## Next research step
Do not expand into a broad indicator search. First run a tightly controlled incremental portfolio test using the existing frozen Candidate A and Candidate B controls:
- Test one rule at a time: a VUG/VTV bearish relative-leadership overlay, then the VDC/VCR overlay, then the predeclared two-ratio agreement rule.
- Give the overlay exit authority only; preserve each candidate's existing reentry rules. Separately test the two-ratio bullish MACD condition as an entry-confirmation challenger only if a clear, predeclared test can be specified without changing the control.
- Use identical canonical price snapshot, explicit distributions/cash accounting, next-session execution, $100,000 starting capital, and 5 bps per traded side.
- Report CAGR, ending wealth, max drawdown, volatility, Sharpe (rf=0), turnover, time defensive, and event-by-event impact. Include the exact October/November 2026 episode.
- Validate the four ETF price histories and corporate-action adjustments against an independent source before treating any result as decision-grade.

**Disposition: KEEP RESEARCHING; DO NOT ADOPT.**
