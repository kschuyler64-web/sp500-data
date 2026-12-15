# Combined CNN Extreme Fear + DGS10 Half-IEF/BIL 2×2 Ablation — 2026-12-15

**Status: PROMISING RESEARCH CHALLENGER; NOT ADOPTED.** Candidate A and B remain frozen. This is a matched preliminary screen, not the final explicit-cashflow audit.

## Question

Does the CNN Extreme Fear entry assist combine constructively with the 13-week DGS10 half-IEF-to-BIL defensive substitution, or does the defensive substitution give back too much of the entry assist's benefit?

The 2×2 design isolates both effects:
1. Existing client-ready control.
2. CNN Extreme Fear entry assist only.
3. Half IEF-to-BIL defensive substitution only.
4. Both together.

## Frozen strategy definitions

- **Candidate A:** SPY/XLU adjusted-close ratio compared with its value 10 completed months earlier; positive = 100% SPY, otherwise 75% IEF / 25% XLP.
- **Candidate B:** Candidate A plus 100% QQQ during risk-on when 14-month monthly Wilder RSI(QQQ) is strictly above RSI(SPY).
- Both preserve the existing 4% SPY rebound / 1% buffered reversal mechanism: 50% SPY plus 50% of saved pre-entry target allocation; normal confirmation is 20-session realized volatility below its value three sessions earlier; exit if raw SPY close falls below 99% of actual raw entry-session open; restore saved allocation at next eligible open; rearm only after a fresh lower close.
- **Fear assist:** after the mandatory 4% rebound, a prior-XNYS-session CNN Fear & Greed score of 25 or lower may substitute for the declining-volatility confirmation. The normal volatility confirmation remains sufficient. It cannot create an entry without the 4% rebound and has no exit authority. Active only from 2021-02-01; exact prior-session observations required.
- **Half-BIL defensive substitution:** at completed month-end risk-off signals, if DGS10 is above its value 65 XNYS sessions earlier, use 37.5% IEF / 37.5% BIL / 25% XLP. Otherwise retain 75% IEF / 25% XLP.
- No other changes. Signals at completed close; execute next eligible XNYS open. 5 bps per traded side.

## DGS10 point-in-time timing correction

The combined run uses the corrected H.15 publication calendar:
- H.15 is released on the next Federal business day at 4:15 p.m. ET, after the 4:00 p.m. ET equity close.
- A DGS10 observation is first usable at the close of the next XNYS session after the H.15 release.
- Standard Federal holidays plus the documented special Board closures of 2018-12-05 and 2025-01-09 are included.
- Therefore Friday's DGS10 observation is not used at Monday's close; it is released Monday after the close and is first usable at Tuesday's close.
- Latest DGS10 observation: 2026-12-11, 4.88%; H.15 release date 2026-12-14; first usable XNYS session 2026-12-15. At the 2026-12-14 close the latest usable observation was 2026-12-10 at 4.93%, and its 13-week change was +0.10 percentage points.
- The current completed monthly signal remains 2026-11-30; the monthly base regime was risk-on, so the defensive substitution was not active at that month-end.

## Data and provenance

- Period: 2007-06-01 through 2026-12-14; **4,916 common XNYS sessions**.
- Core ETF prices: pinned `prices.parquet`, SHA-256 `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`.
- DGS10 CSV: SHA-256 `a7fd97300ceab88575e387043854d621e6bdfad10d8a31e70de268d02a8dd8f5`.
- CNN Fear & Greed archive: pinned third-party repository commit `2e6bcba4cb7f7fd7d57c1f47738c68c1b80b67f2`; CSV SHA-256 `d21365e1ac273153c94661961ab1e8e458b9c345baf2e8f2182732e455b082b1`.
- Yahoo BIL split-adjusted OHLC: SHA-256 `b7dcf23d3a8faf54faf387dab1a0d536564c68b045a21e2b256082f032a7afd5`.
- BIL distribution ledger: SHA-256 `a630442ac2452eed9a822298f4926b2487d89752714d8a77e7d353109c420d6a`.
- CNN exact prior-session coverage in the overlap: **99.932%**; sessions without an exact prior-session observation disable the assist rather than carrying stale values forward.
- BIL NAV and distribution lineage has now been independently checked against SSGA's official NAV and distribution workbooks. The one $0.022 2022-03-01 override remains explicitly flagged. See `BIL_OFFICIAL_SSGA_NAV_DISTRIBUTION_LINEAGE_AUDIT_2026-12-15.md`.

## Results — full sample

All four variants use the same 4,916 sessions, 5-bps-per-side costs, and matched execution convention.

| Candidate | Variant | Ending value | CAGR | Max drawdown | Volatility | Sharpe (rf=0) |
|---|---|---:|---:|---:|---:|---:|
| A | Control | $925,706 | 12.0645% | -17.3093% | 12.5382% | 0.9731 |
| A | Fear assist only | $956,955 | 12.2551% | -17.3093% | 12.5962% | 0.9827 |
| A | Half BIL only | $890,346 | 11.8413% | -17.3093% | 12.4478% | 0.9632 |
| A | **Combined** | **$929,999** | **12.0911%** | **-17.3093%** | **12.5060%** | **0.9771** |
| B | Control | $1,066,200 | 12.8779% | -19.2470% | 14.4436% | 0.9127 |
| B | Fear assist only | $1,102,190 | 13.0699% | -19.3139% | 14.4939% | 0.9218 |
| B | Half BIL only | $1,025,468 | 12.6531% | -18.1281% | 14.3651% | 0.9030 |
| B | **Combined** | **$1,071,136** | **12.9046%** | **-17.0381%** | **14.4156%** | **0.9158** |

### Combined versus control

- **Candidate A:** ending wealth +$4,293 (+0.46%); CAGR +0.0265 percentage points; maximum drawdown unchanged; Sharpe +0.0041.
- **Candidate B:** ending wealth +$4,936 (+0.46%); CAGR +0.0267 percentage points; maximum drawdown improves by **2.2089 percentage points**; Sharpe +0.0031.
- Both combined candidates improve CNN-overlap CAGR by about **1.07–1.08 percentage points**. Overlap maximum drawdown improves by **2.38 pp for A** and **2.21 pp for B**; overlap Sharpe improves by 0.0824 and 0.0650 respectively.
- Seven early entries were specifically enabled by the fear assist. Total early-entry count was 35 in controls and combined variants; buffered reversals fell from 27 to 26.
- Combined BIL target exposure averaged about 4.47% of portfolio value and was present on 811 sessions.

### What the 2×2 interaction says

- Fear assist alone was the strongest full-sample return enhancer: ending wealth +3.38% and CAGR +0.19 pp versus control, with no A drawdown change and a very small B drawdown deterioration.
- Half-BIL alone reduced full-sample ending wealth by about 3.82% and CAGR by about 0.22 pp. It did not change A's worst drawdown, but improved B's worst drawdown by 1.12 pp.
- The combination offsets most of the half-BIL full-sample return penalty while retaining a material drawdown improvement for B. It does **not** dominate fear-assist-only on CAGR or Sharpe; it trades some return for lower drawdown, particularly in Candidate B.
- The defensive substitution was not uniformly protective. In the 2018 Q4 window, half-BIL and combined variants worsened peak-to-trough loss versus control. The 2022 peak-to-trough loss was also slightly worse in combined variants, although worst drawdown within that selected window improved modestly.

## Disposition

**Keep the combined variant as a promising Candidate B risk-reduction challenger, not as a replacement.** Candidate A's full-sample drawdown is unchanged, and the full-sample CAGR improvement is very small for both. Candidate B's roughly 2.21 pp full-sample maximum-drawdown improvement is meaningful enough to justify a deeper accounting audit, especially given the stronger 2021–2026 overlap results.

Do not change either frozen client-ready candidate. Do not tune the CNN 25 threshold or DGS10 65-session rule. The next step is to implement this exact 2×2 design in a versioned explicit-cashflow engine, including actual BIL payable-date receivables, the flagged 2022-03-01 distribution sensitivity, and identical control/challenger cashflow conventions. Compare the combined Candidate B against its fear-assist-only version as well as the original control.

## Reproducibility

- Script: `research/combined_cnn_extreme_fear_dgs10_half_bil_ablation.py`
- Workflow: `.github/workflows/combined-cnn-extreme-fear-dgs10-half-bil-ablation.yml`
- Successful corrected-timing run: `49565263891`
- Workflow URL: https://github.com/kschuyler64-web/sp500-data/actions/runs/49565263891
- Artifact ID: `16892198801`
- Artifact SHA-256 digest: `2a6ce9f28e732886aea67f7cf12096e077c39e1446ab362eff5e0652d179b74e`
- Code/workflow commit: `76df0b6658ea56047bbb1c6504d432e648fc13fa`
- Results include `summary.csv`, `paired_comparison_vs_control.csv`, daily equity/weights, state signals, entry/exit events, correction windows, DGS10 as-of calendar, CNN as-of calendar, and methodology/input hashes.

## Limitations

- Core ETF accounting uses adjusted-open/adjusted-close proxy returns; BIL uses split-adjusted Yahoo market OHLC plus SSGA distributions credited on ex-date in the overnight gap. This is not the explicit-cashflow engine.
- The DGS10 release calendar uses the official H.15 release schedule and known special closures, but current FRED history is not a full ALFRED real-time vintage reconstruction.
- The CNN series is a third-party archive, not a point-in-time licensed CNN feed.
- The BIL $0.022 2022-03-01 override is corroborated by independent public dividend histories but is not present in the SSGA workbook row; preserve as a flagged sensitivity.


## CNN source validation addendum — 2026-12-15

After the 2x2 run, the third-party CNN archive was compared with CNN's official graphdata endpoint. Of 1,474 overlapping dates, 1,473 scores matched exactly. One threshold-crossing mismatch occurred on 2026-12-11: archive 24.457 versus official API 27.8. The 2026-12-14 model state was MONTHLY_RISK_ON, so this mismatch did not create or veto an early-entry signal in the tested period. The official API also includes 2026-12-14 and 2026-12-15, absent from the archive snapshot.

The 2x2 backtest results above remain the third-party-archive run. The next explicit-cashflow audit uses the official CNN graphdata endpoint, saves the raw JSON and hash, and keeps the exact prior-XNYS-session availability rule. See `research/CNN_FEAR_GREED_OFFICIAL_API_VALIDATION_2026-12-15.md`. The official endpoint is still revisable and does not provide a full point-in-time vintage archive.
