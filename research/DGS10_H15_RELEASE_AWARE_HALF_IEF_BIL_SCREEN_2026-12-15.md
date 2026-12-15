# H.15 Release-Aware DGS10 13-Week Trend — Half IEF-to-BIL Defensive Substitution — 2026-12-15

**Authoritative DGS10-timing version.** This supersedes the earlier one-calendar-day DGS10 screen. Candidate A/B remain unchanged; the challenger is not adopted.

## Correct signal availability

The Federal Reserve's H.15 Selected Interest Rates release is published at **4:15 p.m. Eastern**, after the 4:00 p.m. ET equity close. Therefore, a DGS10 observation is not usable on its observation date or at the next session's 4:00 p.m. close merely because it has appeared in the FRED CSV.

The corrected calendar:
1. Maps each DGS10 observation to the next Federal business day, when H.15 is released at 4:15 p.m. ET.
2. Makes that observation usable at the close of the next XNYS session after the H.15 release.
3. Includes the special federal closure dates 2018-12-05 and 2025-01-09.
4. Evaluates the monthly yield signal only from observations actually available by the completed month-end close, then executes the allocation at the next eligible XNYS open.

This corrects the earlier one-calendar-day shortcut, which made some DGS10 observations available too early.

## Rule tested

At each completed month-end risk-off signal:
- If the latest available DGS10 is above its value 65 XNYS sessions earlier (approximately 13 weeks), replace half of the 75% IEF sleeve with BIL: **37.5% IEF / 37.5% BIL / 25% XLP**.
- If the 13-week yield change is zero or negative, retain **75% IEF / 25% XLP**.
- Risk-on SPY/QQQ rules, the 4% rebound, 20-session volatility gate, 1% buffered reversal, saved-allocation restoration, and rearming remain unchanged.
- BIL total return uses Yahoo split-adjusted OHLC plus the reconciled SSGA distribution ledger.
- Trading cost: 5 bps per traded side.

## Full-sample results

Test period: **2007-06-01 through 2026-12-14**, 4,916 XNYS sessions.

| Model | Version | Ending value | CAGR | Max drawdown | Annualized volatility | Sharpe (rf=0) |
|---|---|---:|---:|---:|---:|---:|
| A | Existing IEF/XLP control | $925,706 | 12.0645% | -17.3093% | 12.5382% | 0.9731 |
| A | H.15-aware half IEF-to-BIL | $890,346 | 11.8413% | -17.3093% | 12.4478% | 0.9632 |
| B | Existing IEF/XLP control | $1,066,200 | 12.8779% | -19.2470% | 14.4436% | 0.9127 |
| B | H.15-aware half IEF-to-BIL | $1,025,468 | 12.6531% | -18.1281% | 14.3651% | 0.9030 |

- Ending wealth fell about **3.82%** for both candidates.
- CAGR fell by about **0.22 percentage points** for both.
- Candidate A's full-sample maximum drawdown was unchanged. Candidate B's improved by **1.12 percentage points**.
- Volatility declined modestly; full-sample Sharpe was slightly lower.

## Regime comparison

| Period | Model | Control CAGR | Half-substitution CAGR | Control max DD | Half-substitution max DD |
|---|---|---:|---:|---:|---:|
| 2007-2010 | A | 9.07% | 8.91% | -15.70% | -15.70% |
| 2011-2020 | A | 13.94% | 13.41% | -17.31% | -17.31% |
| 2021-2026 | A | 11.15% | 11.40% | -15.64% | -14.67% |
| 2007-2010 | B | 10.04% | 9.88% | -15.61% | -15.61% |
| 2011-2020 | B | 15.99% | 15.44% | -16.10% | -16.10% |
| 2021-2026 | B | 9.63% | 9.88% | -19.25% | -18.13% |

In the 2021-2026 overlap, A and B each gained about 0.25 percentage points of CAGR, improved maximum drawdown by 0.97 and 1.12 points respectively, and improved Sharpe. In 2011-2020, CAGR fell about 0.53-0.54 points.

Selected corrections:
- 2022 bear-market peak-to-trough: A improved from -12.37% to -10.55%; B from -15.81% to -14.07%.
- 2018 Q4 worsened: A from -9.39% to -10.37%; B from -10.07% to -11.04%.

The BIL defensive target was used on 772 sessions (15.7% of the sample), with an average target BIL weight of 4.44%.

## Correct latest DGS10 state

- Latest raw DGS10 observation: **4.88% on 2026-12-11**.
- H.15 release: **2026-12-14 at 4:15 p.m. ET**.
- It becomes usable at the close of the next XNYS session, **2026-12-15**.
- Therefore, at the 2026-12-14 close, the latest usable observation was **4.93% on 2026-12-10**, released 2026-12-11 and available 2026-12-14.
- The 65-XNYS-session change as of 2026-12-14 was **+0.10 percentage points**. If the base model were defensive at that signal, the half-BIL mix would be selected. Both client-ready candidates were risk-on at the latest close, so there was no current allocation change.

## Disposition

The half substitution remains the strongest macro risk-reduction challenger: it improves both candidates' 2021-2026 CAGR, drawdown, and Sharpe, and improves Candidate B's full-sample maximum drawdown. It still lowers full-sample CAGR and Sharpe, and worsens the selected 2018 correction. **Do not adopt it yet.**

The earlier one-calendar-day DGS10 screen and its current-signal reading are superseded. The corrected H.15-aware half-substitution run is the authoritative version. The 100% IEF-to-BIL substitution has not yet been rerun with this corrected release calendar and should not be compared as though it had.

The BIL official NAV/distribution audit found the price lineage broadly consistent; one $0.022 distribution override on 2022-03-01 remains flagged. The next step is the matched 2×2 ablation of (1) control, (2) CNN Extreme Fear entry assist, (3) H.15-aware half-BIL substitution, and (4) both together. If the combination is promising, rerun with the explicit-cashflow engine.

## Reproducibility

- Script: `research/dgs10_yield_trend_defensive_bil_half_substitution_corrected_release_screen.py`
- Workflow: `.github/workflows/dgs10-h15-release-corrected-half-bil-screen.yml`
- Successful run: `49564885833`
- Workflow URL: https://github.com/kschuyler64-web/sp500-data/actions/runs/49564885833
- Artifact ID: `16892323196`
- Artifact SHA-256 digest: `73b0adfeb172800bd7588c51098f6928c230228effa916426d576e6467371b25`
- Code/workflow commit: `b13f6a9dd1148c571646e89e296585c571f53246`
