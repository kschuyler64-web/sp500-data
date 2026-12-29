# Credit / Financial-Stress Data Source Audit and Test Protocol

**Prepared:** 2026-12-29  
**Branch:** `research/ai-discretionary-candidate-c-charter-2026-12-29`  
**Status:** Research design; no allocation rule adopted  
**Controlling models:** Settled Candidate A and B remain unchanged.

## 1. Executive finding

Credit and financial-stress information may add useful context to A/B, but the data cannot be treated as a simple, clean 2007–2026 panel.

The most important constraints found so far:

1. FRED's ICE BofA US High Yield OAS series is restricted to only three years of observations beginning in April 2026. It is therefore not a usable public 2007–2026 backtest series in its current FRED form.
2. The St. Louis Fed Financial Stress Index (STLFSI4) is a revised methodology version. The ALFRED release record shows the STLFSI4 series began in November 2022, with 1,390 new/revised observations in the December 23, 2026 release. Its 1993-onward history is not evidence that STLFSI4 was available to investors in 1993–2022.
3. The Chicago Fed NFCI is released Wednesday at 8:30 a.m. ET for the preceding Friday and is revised as underlying data are revised. A Friday decision cannot use that same Friday's NFCI observation; it can use only the latest already-published vintage.
4. The Kansas City Fed KCFSI offers official historical real-time data and a monthly update around the fifth of each month, making it a promising point-in-time source. However, its methodology changed in September 2021 and the current series uses predicted replacement-index values for 1989–2004. The methodology transition must be tracked.

**Implication:** Do not run a full-period credit overlay using today's revised NFCI/STLFSI4 history or a truncated high-yield OAS series. First obtain and validate historical real-time vintages or use a clearly labelled shorter subperiod.

## 2. Source-by-source audit

### A. ICE BofA US High Yield Index Option-Adjusted Spread — BAMLH0A0HYM2

- Source: ICE Data Indices via FRED.
- Frequency: daily close.
- Current latest observation available at this research cutoff: 3.52% on December 28, 2026; updated December 29, 2026.
- Recent observations: 3.53% on Dec 24, 3.55% on Dec 23, 3.58% on Dec 22, 3.57% on Dec 21, and 3.91% on Dec 15.
- Critical limitation: FRED series notes state that, beginning April 2026, this series includes only three years of observations.
- Disposition: useful for prospective monitoring and recent-period diagnostics; do not use FRED's current download as a 2007–2026 historical backtest. A longer history requires a properly licensed ICE source or another clearly identified proxy.

### B. Moody's Baa corporate spread proxy — BAA10Y

- Source: Moody's Baa seasoned corporate bond yield minus the 10-year Treasury constant-maturity yield, published on FRED.
- Frequency: daily.
- Available history: January 2, 1986 through December 23, 2026 at the current retrieval.
- Important distinction: this is investment-grade Baa corporate credit, not high-yield credit. It is a different risk segment and should not be labelled a high-yield spread.
- Licensing: FRED series notes carry Moody's proprietary-use restrictions, including restrictions on copying, repackaging, redistributing, or storing the licensed information for subsequent use.
- Disposition: do not make this the default shared research dataset. It may be considered only if the project has the appropriate licensed access and its use/retention is permitted. If used, label it Baa spread and treat it as a distinct proxy.

### C. St. Louis Fed Financial Stress Index — STLFSI4

- Source: Federal Reserve Bank of St. Louis via FRED / ALFRED.
- Frequency: weekly, ending Friday.
- Current series history displayed: December 31, 1993 through December 18, 2026.
- Latest value available at cutoff: -0.2358 for Dec 18, published Dec 23. Prior observations include -0.2243 (Dec 11), -0.4534 (Dec 4), -0.1424 (Nov 27), and -0.0692 (Nov 20).
- Interpretation: zero is the index's long-run average; negative values indicate below-average financial stress.
- Critical point-in-time issue: ALFRED's Dec 23, 2026 release record lists 1,390 new/revised observations for STLFSI4. The series is a later methodology version, not a contemporaneously available 1993 series. The release record shows STLFSI4 beginning Nov 10, 2022, while earlier STLFSI, STLFSI2, and STLFSI3 versions have separate end dates.
- Disposition: use only as a separate versioned series. For decisions before the STLFSI4 launch, do not backfill with the modern STLFSI4 history and claim it was known then. If a historical point-in-time study is pursued, use the index version actually published at the time and explicitly mark methodology breaks, or reconstruct inputs with archived vintages.

### D. Chicago Fed National Financial Conditions Index — NFCI / ANFCI

- Source: Federal Reserve Bank of Chicago.
- Frequency: weekly.
- Publication: Wednesday at 8:30 a.m. ET, covering the previous Friday; holiday weeks can shift the release to Thursday.
- NFCI is a weighted average of 105 measures of financial activity across money markets, debt/equity markets, and traditional/shadow banking.
- ANFCI adjusts the financial variables for prevailing economic activity and inflation.
- The Chicago Fed states the historical series can change from week to week as underlying monthly and quarterly data are revised.
- Latest value available at this cutoff: NFCI -0.438 for the week ending Dec 18, published Dec 23. The Dec 25 observation was scheduled for release Dec 30 and was not yet available on Dec 29.
- Interpretation: negative NFCI values indicate looser-than-average financial conditions. A less negative value can indicate tightening relative to the prior observation even while conditions remain looser than average.
- Disposition: promising weekly regime context, but use the latest release actually available on each historical decision date. Current revised history must not be treated as point-in-time truth. Also avoid counting NFCI and STLFSI4 as two independent confirmations: both are broad composite stress indexes with overlapping market inputs.

### E. Kansas City Fed Financial Stress Index — KCFSI

- Source: Federal Reserve Bank of Kansas City.
- Frequency: monthly, updated on or around the fifth of each month.
- Official page provides a Historical Real-Time Data download.
- Latest observation available at cutoff: -0.62390 for November 2026, updated Dec 5. October was -0.88655 and September -0.98684.
- Interpretation: positive values indicate above-average financial stress; negative values indicate below-average stress.
- Methodology note: beginning with the Sept 14, 2021 release, the SNL U.S. Bank index input was replaced with the S&P U.S. BMI Banks Index; the replacement index's limited history led to predicted values for 1989–2004.
- Disposition: strongest candidate for an official monthly point-in-time stress series because the Kansas City Fed exposes historical real-time data. Before using it, retrieve and validate the historical vintage file, record release dates, and flag the 2021 methodology transition and the 1989–2004 estimated input period.

## 3. Current cross-check as of December 29, 2026

| Measure | Latest available observation | Direction / interpretation |
|---|---|---|
| ICE BofA HY OAS | 3.52% on Dec 28 | Tight / recently narrowed; current FRED history only three years |
| STLFSI4 | -0.2358 on Dec 18 | Below-average stress; slightly lower than prior week, but much less negative than mid-November |
| NFCI | -0.438 for week ending Dec 18 | Looser-than-average conditions; latest Dec 25 observation not yet released |
| KCFSI | -0.62390 for Nov | Below-average stress, but rising from -0.98684 in Sep |

The indicators are not all saying exactly the same thing. HY spreads have narrowed recently. Broad stress indices remain below their long-run averages, but KCFSI and STLFSI4 have moved upward from particularly low readings over the prior month or two. This is a mixed picture: some normalization/tightening from very easy conditions, but no clear signal of acute systemic stress.

Do not turn these current levels into an allocation instruction. They are context, not a validated trading signal.

## 4. Point-in-time rules for all tests

Every observation must carry at least four distinct dates:

1. Observation period/date.
2. First publication/release date.
3. Vintage/revision date, where applicable.
4. Decision cutoff date at which the observation was actually available.

For each historical Friday decision:
- Use only values whose publication timestamp is no later than the Friday decision cutoff.
- For NFCI, use the latest Wednesday/Thursday release already published, not the Friday-ending observation released the following week.
- For KCFSI, use the latest monthly release already published. Do not treat a month-end value as known on month-end if the release occurs on the fifth of the following month.
- For STLFSI, use the version available at the time, not a later index methodology's backcast.
- For macroeconomic releases, use first-release values or archived vintages and their actual publication timestamps.
- If a historical vintage cannot be obtained, classify that feature as unavailable for a true point-in-time backtest. Do not silently substitute today's revised value.

## 5. Recommended initial feature set — intentionally small

Do not combine every stress index into a broad score. Begin with distinct questions:

1. **Stress level:** latest point-in-time value relative to its own historical norm, calculated using only past information.
2. **Stress direction:** change over approximately 4 weeks and 13 weeks, using only observations published by the decision date.
3. **Credit confirmation:** high-yield spread change only for periods where a consistent licensed history exists; Baa spread, if legally available, is a separately labelled robustness proxy, not a substitute.
4. **Recovery repair:** whether financial stress is easing while breadth and equity leadership are improving.

Do not count NFCI and STLFSI as independent votes in the same composite. Their input universes overlap. KCFSI is also a broad composite, so correlations among indices must be measured before any combination is considered.

## 6. How this will be tested against A and B

### First stage: event-centered diagnostic

Use the existing A/B event ledger and common-data panel. Restrict predictors to information actually published before each signal date. Examine whether stress levels and changes differ around:

- A/B defensive transitions;
- A/B early-entry signals;
- A/B early-entry reversals;
- monthly risk-on transitions;
- Candidate B QQQ leadership entries and exits.

Use state-matched controls and report sample sizes, event/control distributions, uncertainty intervals, and out-of-sample splits. The existing 2007–2026 event ledger contains relatively few independent allocation events (36 early-entry signals, 27 early-entry reversals, 15 monthly defensive transitions, and 16 monthly risk-on transitions for A in the common test window). This is not enough to support a large multivariable model or a broad threshold search.

### Second stage: pre-registered portfolio challenger

Only if the event study shows a plausible incremental effect:
- specify one simple rule before running the portfolio test;
- apply it to A and B separately;
- preserve the existing A/B rules;
- use identical data dates, execution timing, and 5 bps per traded side;
- measure CAGR, drawdown, Sharpe, turnover, recovery participation, and performance by subperiod;
- require the improvement to survive more than one market episode and a held-out period.

No broad threshold optimization. No standalone replacement model. No changes to settled A/B without explicit approval.

## 7. Immediate data-acquisition tasks

1. Retrieve the Kansas City Fed official Historical Real-Time KCFSI file; preserve the raw file, retrieval timestamp, checksum, and vintage/release fields.
2. Determine whether the Chicago Fed offers a downloadable archive of NFCI/ANFCI historical vintages sufficient to reconstruct what was known on each Friday. If not, use a clearly limited point-in-time period or omit it from historical portfolio claims.
3. Retrieve ALFRED STLFSI release/vintage history and document when each version was available. Do not splice STLFSI, STLFSI2, STLFSI3, and STLFSI4 into a seamless series without an explicit methodology bridge.
4. Obtain licensed long-history high-yield OAS data only if access and retention rights permit. Otherwise keep the HY OAS series prospective / recent-period only.
5. Keep the BAA10Y series outside the default dataset until the licensing and storage restrictions are resolved.

## 8. Sources

- Chicago Fed NFCI current data and release timing: https://www.chicagofed.org/research/data/nfci/current-data
- Chicago Fed data release calendar: https://www.chicagofed.org/research/data/data-release-calendar
- Chicago Fed NFCI methodology: https://www.chicagofed.org/research/data/nfci/about
- FRED ICE BofA US High Yield OAS series notes: https://fred.stlouisfed.org/series/BAMLH0A0HYM2
- FRED BAA10Y series and licensing notes: https://fred.stlouisfed.org/series/BAA10Y
- FRED STLFSI4 data: https://fred.stlouisfed.org/data/STLFSI4
- ALFRED STLFSI4 release history: https://alfred.stlouisfed.org/release?rd=2026-12-23&rid=187
- FRED KCFSI data: https://fred.stlouisfed.org/series/KCFSI
- Kansas City Fed KCFSI current data and Historical Real-Time Data: https://www.kansascityfed.org/data-and-trends/kansas-city-financial-stress-index/
- ALFRED real-time period documentation: https://fred.stlouisfed.org/docs/api/fred/realtime_period.html

## 9. Disposition

No credit or financial-stress indicator is accepted as an A/B overlay at this stage. The source audit supports a narrower, more defensible research path: prioritize KCFSI historical real-time data, investigate NFCI vintages, treat STLFSI versions separately, and restrict high-yield OAS historical tests to a licensed data period. The next step is data provenance and event diagnostics, not portfolio optimization.
