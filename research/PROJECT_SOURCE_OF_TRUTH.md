# Project Source of Truth — Leading Candidate A

**Status date:** 2026-12-07  
**Purpose:** Persistent index for the user's S&P 500 investment research. This record prevents model-name collisions, repeated tests, rediscovery of data workarounds, and loss of prior conclusions.

## 1. Active objective

Develop and evaluate improvements to the user's **settled Leading Candidate A**. The original investment objective remains: build a model that intelligently reduces investment risk in a measured and reasonable way, restores risk when warranted, considers trading costs, and potentially beats S&P 500 buy-and-hold over the long run.

The current model is already selected as the baseline. Do not restart model selection or replace it because another old experiment used the same letter/name. Future user-requested tests must be applied to Leading Candidate A and compared with the unchanged baseline.

## 2. Frozen Leading Candidate A — authoritative definition

| Item | Frozen rule |
|---|---|
| Equity instrument | SPY |
| Relative-momentum series | SPY adjusted close divided by XLU adjusted close |
| Signal frequency | Monthly, completed calendar month only |
| Lookback | 10 completed months |
| Positive signal | Current month-end SPY/XLU ratio is greater than the ratio 10 completed months earlier |
| Positive allocation | 100% SPY |
| Non-positive signal | 75% IEF / 25% XLP |
| Execution | Next common trading-session open |
| Cost convention | 5 basis points per traded side for comparable tests |
| Standard starting capital | $100,000 |

**Do not alter:** the 10-month lookback, ratio definition, monthly frequency, 100% SPY / 75% IEF+25% XLP allocation, or next-common-open execution. Do not add CNN sentiment, GDELT sentiment, breadth, VIX, rates, regime labels, other indicators, or new asset weights to the baseline. A proposed change is a separately named challenger and must be directly compared against this unchanged model.

The ratio signal is the adjusted-close definition actually used in the original Leading Candidate A research. Do not silently relabel it as price-only momentum. Any price-only signal reconciliation would be a separate audit, not a silent repair.

## 3. Historical names that are NOT the active Leading Candidate A

Preserve these records for audit history, but never use them to redefine the active baseline:

- Older weekly SPY/BIL staged exit and reentry systems (including Original V2, V5, E4/S0, and related versions).
- SPY 10-month moving-average models with 50/50 SPY/BIL or SPY/IEF defensive sleeves.
- SPY/XLU/BIL Candidate A–E matrices.
- SPY/IEF 200-day moving-average comparisons and Side Test B.
- SPY/XLU ratio models with other defensive sleeves (e.g. 100% IEF, XLP/IEF blends, XLU, SHY), except the exact 75% IEF / 25% XLP allocation frozen in active A.
- CNN Fear & Greed reentry filters (completed diagnostic only; no rule adopted).
- GDELT / ChatGPT Sentiment Indicator research (archived and out of scope because it was lagging rather than leading).
- Breadth, Tides, Cabot, VIX, rate-regime, and other broad market-timing studies (historical only; do not restart unless explicitly requested).

Do not delete old files or branches merely because a research arm is retired. Mark them archived/dormant and preserve their provenance.

## 4. Evidence discipline

Use explicit statuses: **CONFIRMED** (directly inspected), **CALCULATED** (reproduced from data), **REPORTED** (in an existing report but not independently rerun), **PROXY**, **PENDING**, **BLOCKED**, **CONFLICTING**, **SUPERSEDED**, and **ARCHIVED**.

Distinguish data discovery, download, parsing, validation, calculation, and historical backtest. A successful workflow is not automatically a successful backtest; synthetic tests validate mechanics, not investment performance. Never call an estimate a verified result. Never treat an unverified condition as a pass.

## 5. Known leading-model research result (historical, exploratory)

The archived original ratio-momentum package has now been inspected directly: `xlu-ratio-momentum-results_2026-12-06.zip`, 7,612,267 bytes, SHA-256 `c17ba0ba537facd9bd73d2e6c98dd9fddaf7ffa2669252b10df1ee1e270eba37`, workflow run `47709090615`, artifact `16012188418`. Its `ief_xlp_output/summary.csv` gives the exact active allocation row (strategy `SPY_XLU10m_IEF75_XLP25`) over 5,012 observations from 2007-01-03 through 2026-12-03:

- At the frozen 5 bps per side: ending value **$886,913.76**, CAGR **11.5825%**, max drawdown **-17.3093%**, annualized volatility **12.2825%**, Sharpe rf=0 **0.9552**.
- At 10 bps per side: ending value **$860,662.70**, CAGR **11.4143%**, max drawdown **-17.3093%**.
- At 0 bps per side: ending value **$913,938.02**, CAGR **11.7508%**, max drawdown **-17.3093%**.
- The package's SPY buy-and-hold row is reported at 0 bps: ending value **$749,938.50**, CAGR **10.6465%**, max drawdown **-55.2014%**. This is not a perfectly cost-matched benchmark row; disclose that distinction rather than claiming strict same-cost parity.

This remains a **REPORTED historical exploratory result** using adjusted-close ratio signals and adjusted-open approximation (`adjusted_open = raw_open * adjusted_close / raw_close`), not a fully reconciled explicit-cashflow backtest. The package methodology explicitly says it reconstructs the ratio hypothesis and is not an authenticated exact copy of an earlier claimed 17.3% result. Preserve these caveats. Do not present it as generated by the later explicit-cashflow engine. The model's frozen comparison convention remains 5 bps per side.

## 6. Research process — deliberately narrow

At the start of each session:
1. Read this file, `PROJECT_HANDOFF_PROMPT_2026-12-07.md`, and `DATA_WORKAROUND_REGISTER.md`.
2. Inspect current GitHub branches/workflows and the relevant artifact before running anything.
3. Search the ChatGPT Library for existing files before requesting another upload or downloading a duplicate.
4. Identify exactly which part of frozen Leading Candidate A the user asked about.
5. Change only the requested experimental dimension; keep all other model rules fixed.
6. Use the same dates, next-session execution, benchmark alignment, cost basis, and corporate-action treatment for baseline and challenger.
7. Report a direct comparison to unchanged A; do not add side tests without a clear reason.
8. Update this index, the handoff, the data register, and continuity log after substantive work.

No unsolicited broad test matrix. No repeated rediscovery. No speculative composite indicators. If the user says “continue,” advance the existing requested task rather than opening adjacent research arms.

## 7. Permanent record architecture

- **GitHub fork:** versioned scripts, workflow definitions, source documentation, manifests, and artifact identifiers. Canonical project documents live under `research/`.
- **ChatGPT Library:** persistent copy of the project handoff, continuity log, data/workaround register, raw/shared inputs, and downloadable output artifacts.
- **GitHub Actions artifacts:** reproducible execution outputs when local Parquet tooling or network access is unavailable. Copy important artifacts and manifests into the Library; record run ID, artifact ID, commit SHA, and hashes.

The GitHub fork is the durable version-controlled project record; the Library is the durable research-file archive. Both must be updated each working session. Never rely on chat history or model memory as the only record.

## 8. Current archive decisions

- GDELT/ChatGPT Sentiment Indicator: **ARCHIVED / DO NOT CONTINUE**. It was a news/media sentiment research arm, not a demonstrated leading investor signal. Its scripts, sampled data, and artifacts remain preserved for audit only.
- CNN filter: completed diagnostic, **no adoption**. CNN A matched baseline; B/C delayed reentry and reduced ending wealth without improving max drawdown. Do not resume unless asked.
- Historical breadth/timing work: archive; retain data-quality workarounds, not the indicator research agenda.
- Current active work: only user-directed research applied to the frozen Leading Candidate A.

## 9. Completed challenger — QQQ monthly RSI leadership / SPY Restore Point (2026-12-07)

**Status: CALCULATED exploratory challenger; not adopted.** The frozen Leading Candidate A is unchanged.

- Rule: only during Candidate A risk-on months, hold QQQ when its 14-month Wilder RSI is strictly above SPY's monthly RSI; otherwise restore 100% SPY. Candidate A's 75% IEF / 25% XLP defensive state always overrides the overlay.
- Completed-month signals execute at the next common-session open. The RSI has a two-year pre-start warm-up; Candidate A's 10-month SPY/XLU signal history starts at the portfolio start, preserving its original warm-up and first valid signal on 2007-11-30 (executed 2007-12-03).
- Corrected paired run: workflow 47927686642, artifact 16108861549, artifact SHA-256 74f8b4149e0fd8d219b4404f19042b481cf94e478f82268aa492e81633844ee5, 5,012 identical sessions, 2007-01-03–2026-12-03, 5 bps per traded side.
- Frozen Candidate A paired baseline reproduced exactly: $886,913.76 ending, 11.5825% CAGR, -17.3093% max drawdown, 12.2825% volatility, Sharpe 0.9552.
- QQQ overlay: $1,024,723.30 ending, 12.3947% CAGR, -19.0680% max drawdown, 14.1864% volatility, Sharpe 0.8960. Ending wealth +$137,809.54 (+15.54%) versus A; CAGR +0.8122 pp, but max drawdown 1.7587 pp deeper, volatility +1.9039 pp, Sharpe lower by 0.0592.
- One-way turnover 86 versus 60; allocation changes 43 versus 30. Defensive time and weights are identical to A. QQQ held 41.18% of all sessions, SPY 21.31%, and defensive 37.51%.
- Of 140 valid risk-on month-end observations, QQQ RSI led SPY in 98 months (70%). Seven QQQ-to-SPY Restore Point executions: 2012-11-01, 2014-04-01, 2017-07-03, 2022-02-01, 2023-05-01, 2024-08-01, 2026-08-03.
- Great Recession performance was identical to A (-4.31% portfolio return, -9.92% worst drawdown within the interval) because the base model was defensive from 2007-12-03 through the March 2009 trough.
- In the ten previously used 9%+ S&P declines, QQQ variant peak-to-trough return was better in two, worse in three, and unchanged in five. It was notably worse in 2018 Q4 (-8.05% vs -7.35%) and 2022 (-17.29% vs -13.91%).
- Conclusion: higher growth in this sample, but not improved risk-adjusted performance or drawdown protection. Keep as a challenger; do not alter Candidate A without explicit user authorization.

Full report: research/QQQ_RSI_RESTORE_POINT_REPORT_2026-12-07.md. Specification: research/QQQ_RSI_RESTORE_POINT_TEST_SPEC_2026-12-07.md. The engine uses the existing adjusted-open approximation, not a fully reconciled explicit distribution cashflow ledger.

## 9. Completed challenger — QQQ RSI sizing diagnostic (2026-12-08)

**Status: CALCULATED exploratory challenger; no adoption. Leading Candidate A remains frozen.**

The diagnostic compared the unchanged Candidate A control, 100% QQQ, 50% QQQ / 50% SPY, and 25% QQQ / 75% SPY during exactly the same risk-on months when QQQ's 14-month monthly Wilder RSI was strictly above SPY's. When QQQ did not lead, the portfolio held 100% SPY; Candidate A's defensive 75% IEF / 25% XLP allocation always overrode the overlay. Completed month-end signals executed next common XNYS session open.

- Successful run: [48073029405](https://github.com/kschuyler64-web/sp500-data/actions/runs/48073029405); artifact `16173965560`, name `qqq-rsi-sizing-diagnostic`, 479,083 bytes, SHA-256 `c116d5b11ad01f18412288dd22c02b37d38bdd62709a0c602371d9ca1a303fb2`.
- Script fix commit: `6600442d56bb140f41e6b9bdfa26bfe96a858815`; current script blob SHA `3d48c10e3e737a83e15dff3f7e93d69b2c36eedc`. Initial run `48072566012` failed only during JSON serialization of tuple-keyed methodology metadata; no artifact was created. Fix stringifies the source-count keys.
- All five output-file hashes were independently verified against the artifact manifest. Data checks passed: 5,012 common XNYS sessions, 2007-01-03–2026-12-03, for SPY, XLU, QQQ, IEF, XLP; duplicate date/ticker, null/nonpositive price, missing-session, and extra-session checks passed.
- Candidate A control exactly reproduced established ending value $886,913.76, CAGR 11.5825%, and max DD -17.3093%. Full control stats: volatility 12.2837%, Sharpe rf=0 0.9553, turnover 60, 30 allocation changes.
- 100% QQQ: $1,024,723.30 ending; 12.3947% CAGR; -19.0680% max DD; 14.1878% volatility; Sharpe 0.8961; turnover 86; 43 allocation changes.
- 50% QQQ / 50% SPY: $960,378.61; 12.0293% CAGR; -17.1934% max DD; 13.0086% volatility; Sharpe 0.9399; turnover 73; 43 changes.
- 25% QQQ / 75% SPY: $924,614.77; 11.8160% CAGR; -16.5447% max DD; 12.5833% volatility; Sharpe 0.9522; turnover 66.5; 43 changes.
- Relative to A: 100% QQQ adds $137,809.54 (+15.54%) and +0.8122 pp CAGR, but max DD worsens 1.7587 pp, volatility +1.9041 pp, Sharpe -0.0592. 50% QQQ adds $73,464.85 (+8.28%) and +0.4468 pp CAGR; max DD is only 0.1159 pp shallower, volatility +0.7249 pp, Sharpe -0.0154. 25% QQQ adds $37,701.01 (+4.25%) and +0.2335 pp CAGR; max DD is 0.7646 pp shallower, volatility +0.2996 pp, Sharpe -0.0031.
- 140 valid risk-on month-end observations; QQQ RSI led in 98 (70%). Defensive allocation remained unchanged, 37.51% of sessions. Both partial-size variants beat A in two of 11 reviewed correction windows, lagged in three, and were unchanged in six. They were worse in 2018 Q4 and 2022, but losses were materially less than the 100% QQQ variant.
- Interpretation: 100% QQQ is not a risk-adjusted improvement. 50% QQQ provides more growth but essentially no max-DD improvement. 25% QQQ is the most balanced challenger in this fixed comparison: modest wealth/CAGR gain, 0.76 pp shallower max DD, modestly higher volatility, and nearly unchanged Sharpe. The advantage is small and historical only.
- Accounting caveat: adjusted-open proxy (raw open × adjusted close / raw close), not a fully reconciled explicit distribution cashflow ledger. The final monthly signal export includes a partial December 2026 label although the dataset ends Dec 3; it creates no trade inside the tested window but should be dropped or marked incomplete in future exports.
- Decision: no adoption, no baseline modification, and no further QQQ weight optimization on this sample. Keep 25% QQQ as the strongest challenger from this experiment and 50% as a secondary comparator. Any future promotion requires explicit user authorization and stronger validation, including explicit distribution accounting and out-of-sample or forward paper tracking.

Full report: `research/QQQ_RSI_SIZING_DIAGNOSTIC_REPORT_2026-12-08.md`.


## 10. QQQ issuer distribution ledger retrieval — prepared, not yet executed (2026-12-08)

The preliminary 25% QQQ sizing comparison still uses the adjusted-open proxy and is not distribution-audited. To close this gap, an Invesco issuer-source retrieval has been prepared:

- Official Invesco QQQ product page: https://www.invesco.com/us/en/financial-products/etfs/invesco-qqq-trust-series-1.html. It exposes distribution ex-date, record date, pay date, per-share amount, and tax-character components, with a since-inception selector.
- Invesco public API route documented by the independent Query.Farm connector: resolve QQQ's CUSIP from Invesco `/product/search`, then request `/cache/v1/accounts/en_US/shareclasses/{CUSIP}/distribution?idType=cusip&productType=ETF&loadType=initial`.
- Added retrieval script `research/qqq_invesco_distribution_audit.py` and workflow `.github/workflows/qqq_invesco_distribution_audit.yml`. Commits: `85f0ad756179bc2663c184a140b019850dd016b6`, `29c8c85fb182b924e701fc2bfbc0a4af83d192db`.
- The workflow is manual-dispatch and has NOT been run. No QQQ issuer ledger has yet been retrieved, validated, or accepted. The expected artifact will preserve raw JSON, normalized CSV, and a hash manifest. Inspect the artifact before using it.
- SPY's official State Street distribution reconciliation remains outstanding. Existing SPY Yahoo action data is a fallback/cross-check only until reconciled.

Next authorized work remains narrowly scoped: retrieve and audit QQQ and SPY distributions; construct explicit-cashflow daily inputs for SPY, QQQ, IEF, XLP; reproduce frozen Candidate A; rerun only Candidate A versus the fixed 25% QQQ challenger; update research records. Do not optimize further QQQ weights or alter Candidate A.


### QQQ Invesco distribution workflow failure and correction (2026-12-08)

The first two dispatches (`48075758477`, `48075798753`) both failed at `/product/search` with HTTP 406. The API request used a spoofed Chrome-like User-Agent and omitted the required Invesco Referer. The independently maintained connector confirms that Invesco's edge WAF rejects browser UA strings and may cache 406 responses by URL. Updated the script to use an identifying non-browser User-Agent, `Referer: https://www.invesco.com/`, JSON Accept header, rotate query parameter order on 406, and retry transient 5xx. Fix commit `74acd55b2cf3040c857dcc138a63d234bae6f917`. The fix is untested until the user reruns the workflow. No issuer ledger has been produced.


## 10. Challenger 4 — 10-month absolute trend filter (2026-12-08)

**Status: CALCULATED exploratory challenger; rejected in tested form. Candidate A remains frozen.**

- Rule: at completed month-end, SPY and QQQ separately qualify only when adjusted close > their own 10-month SMA. Neither qualifies -> 75% IEF / 25% XLP; only SPY -> 100% SPY; only QQQ -> 100% QQQ; both -> compare 14-month monthly Wilder RSI and use 50% QQQ / 50% SPY if QQQ leads, otherwise 100% SPY. Next common-session open execution.
- This replaces Candidate A's SPY/XLU gate for Challenger 4; it is not a filter layered on Candidate A. It can reenter equities independently of Candidate A's ratio signal.
- Workflow run `48083613241` succeeded; artifact `16178845638`, ZIP SHA-256 `c367888683616cf0cfa85d26041ba2dbee1fc9f1c316f414d422a9971a23bb14`. Script commit `8fc21bef8ccf0971ef397ae1e1bd1834634adcaa`; workflow commit `71d20c7192fa06c07406f8c34a944d763e59ec40`.
- Same 5,012 XNYS sessions, 2007-01-03–2026-12-03; 5 bps per traded side; $100,000 initial. Candidate A control reproduced exactly within tolerance.
- Results: Candidate A $886,913.76 / 11.5825% CAGR / -17.3093% max DD / 12.2837% vol / 0.9553 Sharpe. Challenger 1 100% QQQ $1,024,723.30 / 12.3947% / -19.0680% / 14.1878% / 0.8961. Challenger 2 25% QQQ $924,614.77 / 11.8160% / -16.5447% / 12.5833% / 0.9522. Challenger 3 50% QQQ $960,378.61 / 12.0293% / -17.1934% / 13.0086% / 0.9399. Challenger 4 $484,391.55 / 8.2445% / -30.7095% / 15.7734% / 0.5823.
- Challenger 4 turnover 97, changes 63; average weights SPY 53.12%, QQQ 29.74%, IEF 12.85%, XLP 4.28% (defensive only 17.14% vs Candidate A 37.51%). It was worse in 6 of 11 reviewed correction windows, better in 2, unchanged in 3; major losses included GFC -23.17%, COVID -27.95%, 2022 -27.80%.
- Decision: reject this precise replacement-gate variant. It was too permissive/late in several declines and materially inferior on wealth, drawdown, volatility, Sharpe, and turnover. Do not infer that a separately layered filter has been tested. No rule changes or promotion.
- Caveat: adjusted-open proxy, not explicit distribution cashflow accounting. Full report: `research/CHALLENGER_4_ABSOLUTE_TREND_FILTER_REPORT_2026-12-08.md`.


## 2026-12-08 — Exit-overlay framework and Theory 1 portfolio test

- User approved the common exit-overlay testing framework: supplemental signals may force defensive allocation only when Candidate A is risk-on; no reentry authority; remain defensive until Candidate A itself has a defensive month; a subsequent Candidate A risk-on month reenters. Use completed period observations, next common XNYS open, 5 bps per traded side, matched baseline, one theory at a time. Framework is for testing only, not a live model change.
- Theory 1 tested: negative one-month SPY/XLU ratio return as an exit-only overlay. Exact Candidate A control reproduced at $886,913.76 on 5,012 sessions, 2007-01-03–2026-12-03.
- Overlay result $370,002.36 ending value; 6.7902% CAGR; -17.1244% max DD; 8.2001% volatility; 0.8435 Sharpe. Control: $886,913.76; 11.5825% CAGR; -17.3093% max DD; 12.2837% volatility; 0.9553 Sharpe. Overlay defensive 4,233 sessions vs 1,880; 13 trigger exits and 100 latched monthly decisions.
- Decision: exclude this one-month exit overlay in current form. Only small max-DD improvement, with severe CAGR/wealth sacrifice. Candidate A remains frozen and unchanged. Event study's earlier provisional retain recommendation is superseded by the actual portfolio test.
- Caveat: adjusted-open proxy accounting, not explicit issuer distribution cashflow accounting. The comparison is internally matched and baseline-reproduced.
- Full report: research/SHORT_TERM_RELATIVE_MOMENTUM_EXIT_OVERLAY_REPORT_2026-12-08.md; script commit 6e08bb7fa2e4f17027019a143d50b7ab260f939e; workflow commit 1de5d8bd7c93debc586304ca28d7194d8f826f9c; run 48103612368; artifact 16188195515.


## 2026-12-08 — Theory 2: market-breadth deterioration (excluded)

- Rebuilt point-in-time breadth from current published canonical releases; prior 2026-12-05 breadth snapshot used older prices SHA 6ef9671e9fed082d9614ffb83fe8696e3b1ce4229b4eeeeeccbba76708a7142e. Current prices SHA 2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d; membership SHA bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa.
- 5,012 XNYS sessions, point-in-time membership, 50d/200d coverage flags pass all dates; minimum coverage 98.80%/98.41%. Volume coverage insufficient for full-period use and excluded.
- Event study: 200d breadth level AUC .671 for exits, unadjusted p .018; <50% threshold 5/14 exits vs 10/124 controls; precision 33.3%, recall 35.7%, FPR 8.1%, Fisher p .00857. 50d level and four-week changes weak; washout/rebound weak. Small sample and multiple tests.
- Portfolio overlay: <50% above 200d at prior month-end, exit-only/latch until Candidate A defensive. Matched control $886,913.76 reproduced within one cent; overlay $416,527.90, CAGR 7.4272%, max DD -17.3093% (same as control), vol 10.1216%, Sharpe .7597, 3,041 defensive sessions. Excluded due severe wealth/CAGR sacrifice without reducing max DD. No threshold sweep or reentry variants.
- Full report research/BREADTH_200D_EXIT_OVERLAY_REPORT_2026-12-08.md; run 48106082874; artifact 16189120206; SHA-256 06d8c94e6759b1b06dbd16338fcc7e4c26b2b0e4d6a1b5057a5c31b7fc77daf9.


## 2026-12-08 — Theory 3: weekly VIX expansion (excluded)

- CBOE VIX history and FRED VIXCLS cross-check: 9,332 overlap observations, exact equality (max abs diff 0.0); no missing VIX on 5,012 XNYS sessions 2007-01-03–2026-12-03. CBOE 34 non-SPY dates after 2005 warmup were excluded using the actual SPY calendar.
- Predeclared primary trigger: weekly VIX 3-week rise >25% and weekly close >=18; exit-only, latch until Candidate A defensive. Diagnostics included weekly VIX close, % above 20-week SMA, acute spike within 8 weeks (>=30 or >=50% above 20-week SMA), and two weekly declines.
- Event study: VIX close AUC .510 p=.455; 3-week change .470 p=.644; % above 20w SMA .590 p=.136. Primary trigger 2/14 exits vs13/124 controls; acute spike 4/14 vs20/124. Not useful.
- Portfolio control $886,913.7566 reproduced; overlay $429,659.47, CAGR 7.5948%, max DD -17.3093% (unchanged), vol 10.2671%, Sharpe .7656, 3,018 defensive sessions. Ending wealth down $457,254 (51.56%). Excluded; no tuning.
- Report research/VIX_EXPANSION_EXIT_OVERLAY_REPORT_2026-12-08.md; run 48108330552; artifact 16189036801; SHA-256 631a0f7cbe9641fe5b88c213b266097fcb4fd21f715bb8f882a17a6ccf1a517a.


## 2026-12-08 — Theory 4: RSP/SPY relative-strength slope (excluded)

- Tested RSP adjusted-close / SPY adjusted-close ratio changes over 20 and 60 XNYS sessions, measured at prior completed month-end M-1 before Candidate A transitions.
- Event study: 20d exit AUC .537 p=.325; 60d exit AUC .516 p=.426. Persistent deterioration (both negative) 8/14 exits vs42/124 continuing-risk-on controls; precision16%, recall57%, FPR34%, Fisher p=.0793. Persistent improvement/stabilization weak.
- Breadth redundancy: rho .344 (20d vs50d breadth), .211 (20d vs200d), .214 (60d vs50d), .287 (60d vs200d), n=260. Moderate overlap; not independent.
- No threshold or allocation rule existed; no portfolio overlay run. Decision: exclude as automatic signal; Candidate A unchanged.
- Report research/RSP_SPY_RELATIVE_STRENGTH_SLOPE_EVENT_STUDY_2026-12-08.md; run 48109432941; artifact 16190955065; SHA-256 c1c322e56a49d57d2eff50ea6d88bdac54f957a8a78cdace7bead726f5f83abe.


## 2026-12-08 — Theory 5: weekly SPY RSI persistence/rollover (excluded)

- 14-week Wilder RSI on weekly SPY adjusted closes; weekly close is actual last SPY session of week; feature date is latest completed weekly observation on/before prior month-end M-1.
- Same 14 exit/124 control and 15 entry/75 control sample. RSI level exit AUC .416 p=.849; RSI 2-week change exit AUC .577 p=.827. Pattern A 0/14 exits vs7/124 controls; Pattern B 2/14 vs24/124 (precision7.7%, recall14.3%, FPR19.35%, p=.787); Pattern C 0/14 vs0/124; reentry cross above40 1/15 vs5/75.
- No compelling result across eight comparisons (Bonferroni .00625). Exclude as automatic signal; no portfolio overlay or threshold tuning. Candidate A unchanged.
- Report research/WEEKLY_SPY_RSI_PERSISTENCE_ROLLOVER_EVENT_STUDY_2026-12-08.md; run 48110235642; artifact 16188533702; SHA-256 565ef147cd176718fc577bd44bc46195c9fda0459638fd4eb12421eb24d59388.


## 2026-12-08 — Theory 6: weekly SPY MACD histogram (excluded)

- Weekly SPY adjusted close; EMA12-EMA26 MACD line, EMA9 signal line, histogram = MACD-signal. 12,26,9 was a prior backtester default/reference, not explicitly adopted by user. Weekly bars use actual last SPY session of week; features at prior completed month-end M-1.
- Event study: histogram level exit AUC .584 p=.154; 2-week change exit AUC .468 p=.655; bearish zero-cross 0/14 exits vs5/124 controls; bullish zero-cross 1/15 entries vs2/75 controls; below-zero state 8/14 exits vs51/124 controls (FPR41.1%, p=.194).
- No evidence to promote; no portfolio overlay or parameter variants. Exclude; Candidate A unchanged.
- Report research/WEEKLY_SPY_MACD_HISTOGRAM_EVENT_STUDY_2026-12-08.md; run 48110827617; artifact 16191420223; SHA-256 512cbeee3a457890bcb053bf1d65e7949a94eeef2e7949be6b0a91afc2131ea9.
- The six-theory sequential research list is complete; do not add further indicator theories without user instruction.


## 10. Latest status update — 2026-12-08

- The QQQ RSI sizing diagnostic compares unchanged Candidate A with 100% QQQ, 50% QQQ/50% SPY, and 25% QQQ/75% SPY during Candidate A risk-on months when QQQ's 14-month monthly Wilder RSI strictly leads SPY; otherwise risk-on allocation is 100% SPY. Candidate A defensive 75% IEF/25% XLP always overrides. Next common XNYS open; 5 bps per traded side; $100,000; 5,012 sessions 2007-01-03–2026-12-03.
- Latest diagnostic: A $886,913.76 / 11.5825% CAGR / -17.3093% max DD; 100% QQQ $1,024,723.30 / 12.3947% / -19.0680%; 50% QQQ $960,378.61 / 12.0293% / -17.1934%; 25% QQQ $924,614.77 / 11.8160% / -16.5447%. See `research/QQQ_RSI_SIZING_DIAGNOSTIC_REPORT_2026-12-08.md` for full metrics and caveats.
- User preference: Challenger 1's additional growth makes its slightly higher drawdown palatable. This is a stated risk/return preference only; no adoption. Candidate A stays frozen and Challenger 1 remains a challenger/preferred higher-growth alternative pending explicit-cashflow and robustness validation.
- All four strategies exceeded the reported SPY B&H ending value $749,938.50 in the sample, but SPY B&H was 0-bps while strategies use 5 bps per traded side. Adjusted-open proxy accounting remains a caveat.
- Six sequential supplemental theories are complete and excluded in tested forms. Challenger 4 absolute trend filter was rejected and is not to be resumed. Do not add new indicator theories without user direction.
- Master handoff refreshed: `research/MASTER_HANDOFF_PROMPT_2026-12-08.md`. Continuity log updated. Permanent source architecture remains GitHub fork + ChatGPT Library; both must be updated and verified each substantive session.



## 2026-12-08 — CNN Extreme Greed 10% BIL overlay (tested and excluded)

The user authorized an independent CNN overlay on all four current candidates. Trigger at CNN score >=75 (Extreme Greed), move 10% of portfolio NAV pro-rata from the candidate's current target allocation to BIL at next XNYS open; re-enter only at CNN score 45–55 inclusive (Neutral), restoring the sleeve pro-rata to the candidate's then-current allocation. Underlying model rules are unchanged.

The test covers 2021-02-01–2026-12-03 only (CNN data overlap), 1,468 XNYS valuation sessions, $100,000 at the first date's close, 5 bps per traded side. Seven exits and seven re-entries occurred; the BIL sleeve was held for 207 return sessions. All four matched base portfolios reproduced their archived daily-equity results to within one cent when rebased to the overlap start.

| Candidate | Base ending | Overlay ending | Change | Base CAGR | Overlay CAGR | Max DD base/overlay |
|---|---:|---:|---:|---:|---:|---:|
| Candidate A | $187,894.42 | $187,014.45 | −$879.97 | 11.4162% | 11.3266% | −15.3812% / −15.3812% |
| Challenger 1 (100% QQQ) | $171,996.10 | $172,124.44 | +$128.34 | 9.7406% | 9.7547% | −19.0680% / −19.0680% |
| Challenger 2 (50% QQQ) | $180,222.76 | $179,849.35 | −$373.41 | 10.6230% | 10.5837% | −17.1934% / −17.1934% |
| Challenger 3 (25% QQQ) | $184,134.36 | $183,507.69 | −$626.67 | 11.0309% | 10.9660% | −16.2496% / −16.2496% |

Volatility declined modestly and Sharpe improved slightly for all four, but maximum drawdown did not improve for any. Three of four lost ending wealth; Challenger 1's $128 gain is negligible. **Decision: exclude this overlay in tested form.** No threshold or persistence optimization. Candidate A remains frozen; Challenger 1 remains a challenger only.

Report: research/CNN_EXTREME_GREED_10PCT_BIL_OVERLAY_FOUR_CANDIDATES_REPORT_2026-12-08.md; run 48116845176; artifact 16193343180; SHA-256 5f946977f841e4f10d0dccb7280fb6ca49b9588a0f56090f934a072fbc83f3fa.

## 10. CNN Fear & Greed 10% BIL overlay — 2011-forward extension


- User directed that the oldest available historical Fear & Greed dataset be selected and used, accepting that the older gauge readings are sufficiently useful for this broad threshold-based overlay. Selected the combined `whit3rabbit/fear-greed-data/fear-greed.csv`, earliest observation 2011-01-03. Its README states that 2011-01-03–2021-01-29 is a frozen archive derived from HackingtheMarkets and OpenStockAlert, while 2021-02-01 onward comes from the direct CNN endpoint. Pre-2021 values are therefore archived/reconstructed readings, not direct CNN endpoint records.
- Extended the same four-candidate 10% BIL overlay diagnostic to 2011-01-03–2026-12-03: 4,004 XNYS valuation sessions / 4,003 return observations; $100,000 initial capital; 5 bps per traded side.
- Used the same thresholds: Extreme Greed >=75 exits; Neutral 45–55 inclusive re-enters. The archived implementation funds a 10%-of-NAV BIL sleeve pro-rata across the current candidate allocation. This is not yet a literal 10% trim of one selected leading holding; preserve this distinction and clarify before any such corrected rerun.
- BIL full-history data path: Yahoo Finance daily OHLC with `auto_adjust=False` (split-adjusted, dividend-excluded OHLC) plus the user's reconciled SSGA distribution ledger `data/research_inputs/BIL_distribution_ledger_reconciled_2007-2026.csv`, which includes share-basis conversion and the 2022-03-01 override. The ledger was committed at `db3bad30a5e58cea868745ade096f1bd68f08da3`.
- Results: Candidate A base $586,742.30 / 11.7594% CAGR / -17.3093% max DD; overlay $568,172.34 / 11.5338% / same max DD. Challenger 1 base $652,724.56 / 12.5103% / -19.0680%; overlay $630,312.63 / 12.2636% / same DD. Challenger 2 base $622,758.03 / 12.1785% / -17.1934%; overlay $602,071.48 / 11.9407% / same DD. Challenger 3 base $605,431.97 / 11.9798% / -16.5447%; overlay $585,761.66 / 11.7477% / same DD.
- The overlay reduced ending wealth by 3.16%–3.43%, reduced CAGR by 0.226–0.247 pp, did not improve max drawdown, modestly reduced volatility, and slightly reduced Sharpe for all four candidates. Thirty exits and thirty re-entries per candidate; BIL sleeve active for 876 sessions (21.88%). Decision: exclude this pro-rata overlay in tested form; no threshold optimization or persistence additions.
- The full-history run's 2021-02 onward matched-base results reproduce the earlier base candidate results. Overlay values differ from the old 2021-only artifact because the BIL price source/accounting was upgraded to split-adjusted Yahoo OHLC plus reconciled SSGA distributions; do not treat the old and new overlay wealth values as identical-input comparisons.
- Report: `research/CNN_EXTREME_GREED_10PCT_BIL_OVERLAY_FOUR_CANDIDATES_2011_FORWARD_REPORT_2026-12-08.md`. Workflow run 48123863215; artifact 16197021982; artifact ZIP SHA-256 `c9014d0e7fdced41f824bb8d51c80791d39f8bb0a1c5bd3c11882339c4de6af3`; expires 2027-03-08. Workflow commit `43c81298edc2a64db58f9c1e66cd1e117ee2420a`; script calculation commit `51e0f4c96701594812446c91ab7caa9c0cd5fba6`; methodology caveat clarification commit `a1aeb8978cae2a8b0f97447a05a82c0446a60393`.
- Input SHA-256s: combined Fear & Greed `ec603e64311dfd57bfc1e9bbe52caa146cd61d7fdeadb59b37ecdf01c3d8e76e`; canonical Parquet `2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`; BIL Yahoo OHLC `1f1103f8ee5ce913cc63ab502a72d434d033eb0c10787ce3983155ac28400746`; reconciled BIL distributions `a630442ac2452eed9a822298f4926b2487d89752714d8a77e7d353109c420d6a`.


## 2026-12-08 — SPY benchmark 5-bps cost correction and drawdown review

**Status: CALCULATED benchmark correction; no strategy changes and no new theory test.** The previously reported SPY buy-and-hold benchmark used zero transaction costs, while the four candidates used 5 bps per traded side. The user requested correction before any further theory work.

- Reproduced the original SPY zero-cost ending value of $749,938.50 from the existing split-adjusted, dividend-excluded SPY OHLC plus Yahoo dividend-action input, using close-to-close total returns. The initial valuation is 2007-01-03 close, matching the candidate curves.
- Applied one 5-bps buy-side cost to the initial $100,000 SPY purchase; no terminal sale cost because the portfolio is marked to market on 2026-12-03. Corrected SPY ending value: **$749,563.53**; CAGR: **10.6437%**; maximum drawdown unchanged at **-55.2014%**.
- Candidate curves remain unchanged: Candidate A $886,913.76 / 11.5825% / -17.3093%; 100% QQQ $1,024,723.30 / 12.3947% / -19.0680%; 50% QQQ $960,378.61 / 12.0293% / -17.1934%; 25% QQQ $924,614.77 / 11.8160% / -16.5447%.
- Initial-entry caveat: the candidate engine starts with 100% SPY already held and does not charge a separate setup purchase on the first valuation. The requested correction applies a 5-bps initial buy fee to SPY buy-and-hold only. Strict initial-entry symmetry would also scale candidate curves by 0.9995 (terminal reductions $443.46 / $512.36 / $480.19 / $462.31 for A / 100% QQQ / 50% QQQ / 25% QQQ); this would not change percentage drawdowns or relative wealth ratios.
- All four candidates still exceed the cost-adjusted SPY ending wealth. The correction is small ($374.97 lower terminal SPY wealth due to the $50 initial fee compounding), and does not alter the overall interpretation.
- Re-reviewed the same 11 frozen peak-to-trough event windows; see `research/SPY_5BPS_COST_CORRECTION_AND_DRAWDOWN_REVIEW_2026-12-08.md`. The Great Recession comparison remains SPY -55.20% versus -4.31% for each candidate. Candidate A's own full-sample max DD occurred in 2011, not during the Great Recession; the 100% and 50% QQQ variants' max DDs occurred in 2022.
- Method caveat: SPY distributions are Yahoo action-field data, not a newly audited issuer-level ledger. Candidate curves retain the existing adjusted-open approximation and exploratory mixed-source accounting.
- Reproducibility script: `research/spy_5bps_cost_correction.py`; script SHA-256 `c1d52b582a21d5cab9bd1e4642eba451944129cec80ae645afd6f13a32652566`. Report SHA-256 `d783a2e183978328aded48cf349a3d9b7ce7b57923a76e087a9901d14e8ca5ba`.
- Report commit `88bae27d06cd240fed3c6fbd9109223099d303b` (latest report clarification commit `076548c23352e2690da8d553628ac75d49dba66b`); script commit `735da83d1bd2d094cfa939e38f369d5e917e295b`.
- Library archive: `/Investment_Research/SPY_5BPS_BENCHMARK_CORRECTION_2026-12-08/`.

**Disposition:** The benchmark cost mismatch is corrected. The four candidate definitions and returns are unchanged. The project remains in the user's holding pattern; do not initiate further theory tests, optimization, or model changes unless explicitly requested.


## 11. Independent audit workstream opened — 2026-12-08

The user authorized an audit limited to **Leading Candidate A with the 100% QQQ-when-leading overlay**, at 5 bps per traded side for every trade. This is not an adoption of the QQQ overlay as the new active baseline; the audit subject is the combined challenger and the unchanged Candidate A control.

See `research/audit/INDEPENDENT_AUDIT_READINESS_REPORT_2026-12-08.md` for the frozen combined rules, phase 1 findings, audit defects, and acceptance gates. Phase 1 issuer distribution reconciliation is preserved under `research/audit/`. The prior QQQ run is exploratory only: it uses an adjusted-open proxy, omits the initial purchase fee, and lacks position-level cashflow/trade ledgers. No audited performance conclusion is available yet.


## 11.1. Audit Phase 1B — data snapshot and distribution findings (2026-12-08)

The five-ETF canonical input snapshot has been captured and calendar-validated. Source Parquet SHA-256 is `2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`; extracted CSV SHA-256 is `96b28d03acfbf0f5044a2de74bc938965b7825c0c15f8dce345c8a8984585bd9`; GitHub Actions artifact `16199848517`. All five ETFs have 5,012/5,012 XNYS sessions in the portfolio window.

Distribution reconciliation is documented in `research/audit/phase1b_manifest.json` and the associated CSVs. Material unresolved items: QQQ's 2011-12-27 $0.049 Yahoo-only event and apparent 2010-06-25 duplicate; IEF's missing Yahoo 2026-12-01 distribution; SPY and XLP amount conflicts. XLU's 2025-12-05 2-for-1 split requires a 0.5 factor on pre-split issuer distribution amounts. The audit remains in progress; no strategy rerun or model adoption has occurred.


## 2026-12-08 — Audit accounting policy and synthetic primitive tests

- Added `research/audit/EXPLICIT_CASHFLOW_ACCOUNTING_POLICY.md`. It specifies actual-price execution reconstruction from split-adjusted source OHLC, 5-bps costs on every buy/sell including initial entry, ex-date receivables based on prior-close shares, payable-date cash receipt and reinvestment at close into the current target allocation with a 5-bps purchase cost, fractional shares, and daily NAV reconciliation.
- Important split correction: canonical source OHLC is split-adjusted. For actual as-traded XLU execution prices, multiply pre-2025-12-05 OHLC by 2; double actual XLU share count on the 2-for-1 split date. Keep split-adjusted signal series and reconstructed as-traded execution series separate.
- The frozen signal convention remains unchanged: Candidate A's 10-month ratio lookback begins in-sample at Jan 2007; first valid signal 2007-11-30, executed 2007-12-03. Original two-year RSI warm-up is preserved; full-history RSI is diagnostic only.
- Added `research/audit/audit_accounting_core.py` and `test_audit_accounting_core.py`. Eight synthetic primitive tests passed in GitHub Actions run `48133494584` (commit `44a9182662d2452f5e63a51a17f8545eec9c6965`). These tests validate isolated primitives, not the full daily historical engine.
- QQQ 2010-06-25 $0.089 and 2011-12-27 $0.049 are independently corroborated by Yahoo, Finabase, DRIPCalc, and StocksPriceHistory; treat them as distinct provisional distributions, not duplicates. Added a 83-event provisional reconciled QQQ ledger (81 Invesco API rows + 2 secondary-corroborated rows), SHA-256 `667a6e393ee8ddf5ffe77d52e5507d6acddab0851cf91cbfff241c7b64f2502e`. Direct issuer/SEC confirmation remains open.
- Including these two provisional events reduces the QQQ daily total-return vs Yahoo adjusted-close maximum mismatch from 19.63 bps to 14.55 bps, now on 2020-09-21 because the Invesco $0.38824 event is missing from Yahoo's action field.
- The full explicit-cashflow daily engine and its end-to-end tests remain to be built. Do not report audited portfolio performance yet.


## 11.2. Phase 2A — Rule A preliminary explicit-cashflow audit (2026-12-08)

The user approved Rule A: rebalance only when the discrete allocation state changes among 100% SPY, 100% QQQ, and defensive 75% IEF / 25% XLP. Same-state month-end signals do not trigger trades; existing holdings drift naturally. Distribution cash is settled at the close on/after payable date and reinvested into current state target weights with 5 bps cost, without resetting existing holdings.

Successful workflow `48135891025`, artifact `16202026866`. Signal comparison passed across 239 completed months with zero base-signal or QQQ-lead decision mismatches and no partial December signal. NAV bridge max residual approximately $2e-10; zero rows over $1e-6; fee ledger reconciles; terminal receivables zero.

Preliminary results (2007-01-03–2026-12-03, 5,012 sessions, $100k initial, 5 bps/side):
- Candidate A control: $857,791.36 ending, 11.3956% CAGR, -17.3169% max DD, 12.2568% vol, 0.9462 Sharpe, 30 state changes, $10,822.22 fees.
- Candidate A + 100% QQQ overlay: $993,160.75 ending, 12.2182% CAGR, -19.2323% max DD, 14.1697% vol, 0.8883 Sharpe, 43 state changes, $19,461.81 fees.

Overlay ends 15.78% higher than control, but with deeper drawdown, higher volatility, and lower Sharpe. This is not a final audit-passed result or a model adoption. Remaining work: direct issuer/SEC confirmation or formal qualification of QQQ special events, independent ledger reconstruction, end-to-end payable-date/state-transition timing test, final audit sign-off. Archive: `/Investment_Research/Independent_Audit_2026-12-08/Phase_2A_RuleA/`.


## 2026-12-08 — Independent audit Phase 2: explicit-cashflow engine and preliminary results

### Scope and constraints
- Audit only frozen Leading Candidate A with the 100% QQQ-when-leading overlay, plus unchanged Candidate A as the paired control.
- All trades use 5 bps per side, including initial purchase and payable-date dividend reinvestment purchases. No higher-cost sensitivity tests.
- Do not develop alternate models, add indicators, optimize parameters, or change the frozen testing protocol.
- The QQQ overlay remains an audit subject/preferred challenger; no formal strategy adoption decision is made by this audit entry.

### Frozen model rules
- Candidate A monthly SPY/XLU total-return ratio versus 10 completed months earlier; ratio strictly higher = risk-on; otherwise 75% IEF / 25% XLP.
- In risk-on state, 14-month monthly Wilder RSI: QQQ strictly greater than SPY = 100% QQQ; otherwise 100% SPY.
- Signals use completed month-end data and execute at next XNYS open.
- In-sample base lookback begins January 2007; first valid signal 2007-11-30, first execution 2007-12-03.
- Original two-year RSI warm-up preserved; full-history RSI only a diagnostic.
- Trade only on allocation state changes. Do not rebalance price drift when the target state is unchanged.

### Data and accounting foundation
- Pinned source Parquet SHA-256: `2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d`.
- Pinned extracted five-ETF CSV SHA-256: `96b28d03acfbf0f5044a2de74bc938965b7825c0c15f8dce345c8a8984585bd9`; 35,199 rows, all 5,012 XNYS portfolio sessions present for every ETF.
- Normalized five-ETF distribution ledger: `research/audit/official_distributions_normalized.csv`, SHA-256 `5dd44cf016568388f7e28a2475975a7f01f6c39ebc800ca46484795be6e3cb50`.
- QQQ provisional distribution ledger: 91 rows total, 83 in portfolio period, 8 in the two-year RSI warm-up; SHA-256 `22c1f2933c8f6e6a61181ddff6ca274a8ba666da0ccd7d19e84a35d99d578828`.
- Source OHLC is split-adjusted. Reconstruct XLU pre-2025-12-05 as-traded OHLC by multiplying by 2; double share count on the 2-for-1 split date. Keep signal and execution price bases separate.
- Position-level ledger: initial 100% SPY at 2007-01-03 open; 5-bps initial fee; prior-close share distribution entitlement; payable-date cash; reinvest at close into current target allocation with 5-bps purchase fee; fractional shares; cash/receivables earn zero interest.
- Full policy: `research/audit/EXPLICIT_CASHFLOW_ACCOUNTING_POLICY.md`.

### Signal reproduction results
- 239 overlapping completed months, Jan 2007–Nov 2026.
- Candidate A base-signal mismatches versus archived exploratory signal export: 0.
- QQQ-lead decision mismatches: 0.
- Maximum RSI numeric difference: SPY 0.00094 points; QQQ 0.16884 points.
- No partial December 2026 signal emitted.
- The initial prototype that rebalanced every month despite unchanged state was rejected. The accepted engine is transition-only, matching the archived implementation and the Rule A state-transition integration test.

### Preliminary transition-only engine results
| Measure | Candidate A control | Candidate A + 100% QQQ overlay |
|---|---:|---:|
| Ending value | $857,791.36 | $993,160.75 |
| CAGR | 11.3956% | 12.2182% |
| Maximum drawdown | -17.3169% | -19.2323% |
| Annualized volatility | 12.0385% | 13.7574% |
| Sharpe, zero risk-free | 0.9462 | 0.8883 |
| Total fees | $10,822.22 | $19,461.81 |
| Allocation state changes | 30 | 43 |
| Average QQQ weight | 0.00% | 41.15% |

- Overlay terminal wealth is $135,369.39 higher (+15.78%) and CAGR is 0.823 percentage points higher, but maximum drawdown is 1.915 percentage points deeper and Sharpe is lower.
- Candidate A maximum DD: 2011-04-29 to 2011-08-08; recovery 2012-08-06.
- QQQ overlay maximum DD: 2021-12-27 to 2022-10-20; recovery 2023-12-08.
- The 11 frozen event-window returns are in `event_window_returns.csv`.

### Audit status
- Daily NAV bridge max absolute residual < $3e-10; zero rows exceed $1e-6.
- Eight synthetic accounting primitive tests and one Rule A state-transition integration test pass locally.
- Full GitHub Actions audit workflow now pins the source Parquet hash, extracts the data, fetches the archived signal reference, runs the engine, and verifies signal decisions, no partial month, initial cost, state-transition-only trading, 22 event-window rows, and NAV bridge residuals.
- The preliminary results are not final audit sign-off. Outstanding: successful reproduction of the latest exact run in GitHub Actions, official/SEC confirmation or explicit exception approval for the two provisional QQQ special distributions, a genuinely independent second implementation, fuller end-to-end synthetic tests, and external independent review.
- Do not report the model as independently audited or validated for live investment use.


### 2026-12-08 audit update — full GitHub reproduction passed

- Full workflow run `48136196527` succeeded; artifact `16203205115`; ZIP SHA-256 `e61491a11c07c67984e6c92ab81c92911d142352133dd1f525c267bd7513ee88`.
- GitHub Actions independently downloaded the pinned Parquet source, verified its expected SHA-256, extracted all five ETFs, downloaded the archived original signal reference, ran the explicit-cashflow engine, and passed all acceptance checks.
- Local and GitHub outputs match byte-for-byte for daily portfolio ledger, distribution entitlement ledger, event-window returns, monthly signal ledger, summary JSON, and trade/event ledger. The signal reproduction JSON differs only in the literal local-vs-workflow reference path; all numerical results are identical.
- Workflow checks passed: Rule A state-transition integration, 239 completed months, zero base and QQQ-lead signal mismatches, no partial December signal, $49.975 initial fee, 30/43 transition-only allocation changes, 22 fixed event-window rows, and daily NAV bridge residual under $1e-6.
- Remaining audit gates are now only: official/SEC confirmation or explicit exception approval for QQQ 2010-06-25 and 2011-12-27 special distributions; a genuinely independent second implementation; fuller end-to-end synthetic tests; and external independent review.


## Final validated artifact pointer (2026-12-08 19:00 UTC)

The final run after adding strategy identifiers to every distribution-entitlement record is GitHub Actions run `48136823980`, artifact `16201103769`, ZIP SHA-256 `c0d9b28900f83052723226d985121a5dcdd04f05bea1b7b93aebc77d7e134eed`. Two Rule A integration tests passed in that workflow. This final artifact supersedes earlier Phase 2A ZIPs and includes the strategy-tagged distribution-entitlement ledger. The summary statistics are unchanged.


### 2026-12-08 — official-only QQQ input correction and full audit workflow passed

- Two QQQ secondary-only claims (2010-06-25 $0.089 and 2011-12-27 $0.049) are now **excluded** from audited signal and cashflow inputs. Neither has a verified Invesco issuer record, record date, or payable date; quarterly totals and issuer-aligned history do not support them as additional distributions. They are preserved in `research/audit/QQQ_secondary_unverified_distribution_exceptions.csv`.
- Current QQQ input uses 89 Invesco issuer events total: 81 in the portfolio period, 6 in the two-year RSI warm-up, and 2 before the warm-up. The normalized five-ETF distribution file has 611 records.
- Official-only local run and GitHub Actions run match byte-for-byte for daily portfolio ledger, trade ledger, distribution entitlement ledger, monthly signal ledger, event-window returns, and summary JSON. Signal-check JSON differs only in the literal local/workflow reference-file path.
- Successful workflow: `48138021515`; artifact `16201888057`; ZIP SHA-256 `f778188c644b1011ae37798ce0e443dd4f7b269dab8b28a3fc0f0f1a0a47dd4b`.
- All workflow tests passed: 8 synthetic accounting primitive tests, 2 Rule A integration tests, pinned source hash, 239 completed-month signal reproduction with zero discrete mismatches, no partial month, 5-bps initial/trade/reinvestment fee checks, transition-only rebalancing, 22 event-window rows, and daily NAV bridge.
- Official-only results: Candidate A control $857,791.36 ending value, 11.3956% CAGR, -17.3169% max drawdown; QQQ overlay $991,100.52, 12.2065% CAGR, -19.2323% max drawdown. The overlay's ending value is 15.54% higher, but max drawdown is 1.915 percentage points deeper and Sharpe is lower.
- Current audit manifest: `research/audit/audit_run_2026-12-08_official_only_manifest.json`. The earlier provisional-input run manifest is marked superseded.
- Remaining gates: genuinely independent second implementation; expanded end-to-end synthetic coverage; external independent review. Do not describe the work as third-party audited.


## 11.3. Final official-only Rule A audit status (2026-12-08)

The user-approved Rule A convention is frozen: rebalance only when the discrete model state changes among 100% SPY, 100% QQQ, and 75% IEF / 25% XLP. Same-state month-end signals do not trade; holdings drift. Distribution cash is settled and reinvested at payable-date close, without resetting existing holdings. All trades, including initial purchase and distribution reinvestment, cost 5 bps per side.

Final workflow `48138440255`; artifact `16203620629`; ZIP SHA-256 `5caf45b9083d2dfd40cf87e06dd54b7fed7192bd3e61e8fe4af49713548ac1ef`. Eight accounting primitive tests and two Rule A integration tests passed. Independent ledger reconstruction passed all 14 checks. A second independent full-period engine reproduced the daily portfolio paths within numerical precision, with zero state mismatches.

Official-only final results: Candidate A control ends at $857,791.36 (11.3956% CAGR, -17.3169% max DD); Candidate A + 100% QQQ ends at $991,100.52 (12.2065% CAGR, -19.2323% max DD). The overlay has greater terminal wealth but deeper drawdown, higher volatility, and lower Sharpe. This is not a model adoption decision.

Two secondary-only QQQ claims from 2010-06-25 and 2011-12-27 are excluded from audited signal and cashflow inputs and retained in the exception register. The 2020-09-21 Invesco issuer event is included. The final normalized QQQ input has 87 rows: 81 in the portfolio period and 6 in the RSI warm-up.

An intermediate trade ledger's row-level fee allocation was malformed; the final engine fix uses the execution-date scalar and validates each trade's fee as 5 bps of its notional. The final artifact and all independent comparison files are archived at `/Investment_Research/Independent_Audit_2026-12-08/Phase_2B_Final_OfficialOnly/`.

Remaining work is final source-exception review and audit sign-off. Do not change the model rules, introduce other strategies or indicators, or treat this audit as authorization to replace the active Candidate A baseline.


### 2026-12-08 — independent second implementation passed

- Added `research/audit/independent_second_implementation.py`, a separately coded signal and position/cashflow engine. It does not import the primary engine; it uses an independent monthly signal path and bisection-based transaction-cost solver.
- Local reconciliation: 239 monthly signals, zero base/QQQ decision or missingness mismatches; 10,024 daily portfolio rows; maximum daily NAV difference $0.0000000091; 1,883 trade rows with zero missing/extra keys; 1,114 distribution entitlement rows with zero missing/extra keys; zero payable-date/payment-session mismatches; 22 event-window rows with zero missing/extra keys.
- Trade-notional max difference $0.0000000087; fee max difference $0.0000000000024; distribution cash amount max difference $0.000000000011; peak-to-trough event return difference < 5e-16.
- Full two-engine GitHub Actions workflow succeeded: run `48139757056`, artifact `16203302133`, ZIP SHA-256 `12f0cc3962b2d4a40070195ef3e01e19e1465812ad9892ac968562b4f052df0f`.
- Workflow ran 8 synthetic accounting primitive tests, 2 Rule A end-to-end integration tests, primary explicit-cashflow engine, independent second engine, and full signal/trade/distribution/NAV/event reconciliation. All passed.
- Current audit report: `research/audit/INDEPENDENT_AUDIT_READINESS_REPORT_2026-12-08.md`. Current run manifest: `research/audit/audit_run_2026-12-08_official_only_manifest.json`.
- Remaining gates: broaden synthetic edge-case coverage; prepare evidence package for external independent reviewer. This is not yet a third-party audit opinion.


## 11.4. Membership provenance audit status (2026-12-15)

Post-2019 membership history is under an independent S&P DJI primary-source reconciliation. The archived Wikipedia change table contains 155 rows (2019-01-18 through 2026-06-30). Two effective-date errors are confirmed and isolated in corrected membership version v2: Brighthouse Financial (BHF) should remain through 2019-04-02 and be removed effective 2019-04-03; Fluor (FLR) should remain through 2019-06-03 and be removed effective 2019-06-04. See `research/MEMBERSHIP_FULL_LEDGER_AUDIT_ADDENDUM_2026-12-15.md` and `research/MEMBERSHIP_OFFICIAL_DATE_FIXES_V2_2019_MANIFEST.json`.

The corrected v2 membership files are separate from the original release and stored in `/Investment_Research/`. The corrected true-high/low breadth series is stored as `/Investment_Research/sp500_true_new_high_low_corrected_membership_v2_2019.csv`. The matched-input rebuild showed output differences only on the two corrected dates; this is a data-quality correction, not a strategy performance test. The other 153 archived event rows and post-June-2026 manual events remain to be reconciled. Do not treat post-2019 membership as fully certified, and do not alter any strategy model based on this data audit.


## 11.5. SW/WRK price lineage and breadth lookback status (2026-12-15)

The WRK-to-SW membership handoff is recorded as 2024-07-08, but the SW Yahoo price series begins in 2008 despite SEC/company disclosures that SW NYSE ordinary shares first traded July 8, 2024. The selected SW and WRK histories differ substantially, and the true-high/low builder's 251-row window spans 473 SPY sessions for SW at its first membership date. The merger consideration was one SW share plus $5 cash per WRK share; any historical chain must account for the cash component and be supported by the S&P index survivor treatment. See `research/MEMBERSHIP_SW_WRK_PRICE_LINEAGE_AUDIT_2026-12-15.md`. The true-high/low series and incremental validation are provisional until this lineage and common-session lookback issue are resolved. No model or allocation rules changed.


## 11.6. True-high/low source-selection and 251-session audit (2026-12-15)

A separate data audit found the true-high/low builder can select stale historical price sources by maximum row count. HWM's chosen Kaggle splice ends 2016-10-31 despite a current Yahoo history through 2026-12-14, and it is the one false-eligible current member in the corrected 251-session coverage audit. SW's pre-listing Yahoo history also causes a 251-observation lookback spanning 473 SPY sessions at its first membership date. The prior diagnostic that flagged AEE/FE/MCO was superseded because it failed to reproduce the builder's positive-OHLC filter. See `research/true_new_high_low/TRUE_HIGH_LOW_SOURCE_SELECTION_AUDIT_2026-12-15.md`. The true-high/low series and prior incremental predictive diagnostic remain provisional until source selection is recency-aware and the lookback uses a common trading-session calendar. No strategy rules changed.


## 12. User-authorized broader theory-screening scope (2026-12-15)

The user has explicitly broadened the research scope beyond the prior narrow indicator agenda. Continue testing independently defined technical, macroeconomic, credit/financial-conditions, and sentiment theories against the frozen client-ready Candidates A and B. The priority is to determine whether a theory shows meaningful incremental model value before spending substantial time on secondary data discrepancies. Use the existing pinned data and transparent proxy inputs for preliminary screens where reasonable; label limitations. If a challenger appears materially promising, then deepen source provenance, vintage, corporate-action, and accounting validation before any adoption discussion.

The current client-ready model identities are:
- Candidate A: SPY/XLU 10-month monthly relative strength; positive state 100% SPY, non-positive state 75% IEF / 25% XLP.
- Candidate B: Candidate A plus 100% QQQ during risk-on months when 14-month monthly Wilder RSI(QQQ) is strictly above RSI(SPY).
- Both models include the separate frozen 4% rebound / 1% buffered reversal early-entry sleeve: 50% SPY plus 50% of exact saved pre-entry holdings; 20-session realized volatility must be lower than its value three sessions earlier; stop if raw SPY close falls below 99% of the actual raw entry-session open; restore saved holdings at next eligible open; rearm only after a fresh lower close. The temporary sleeve is not a change to monthly allocation rules. Use 5 bps per traded side.

The first new macro theory, NFCI < 0 as an early-entry-only gate, was screened on 2026-12-15 and excluded in that form. It marginally reduced volatility and raised Sharpe but reduced ending wealth and did not improve maximum drawdown. See research/NFCI_EARLY_ENTRY_GATE_SCREEN_REPORT_2026-12-15.md and the continuity/data workaround records. Do not tune the NFCI threshold. A distinct credit-specific index component may be evaluated as a new hypothesis, not a parameter sweep of this rejected rule.

Prior negative results remain in force for their exact tested definitions: 200-day breadth exit, weekly VIX expansion exit, short-term one-month SPY/XLU momentum exit, and 10-month absolute trend replacement gate. Do not rerun them unchanged. Sentiment tests already completed on older strategy variants are not automatically equivalent to the current client-ready A/B plus 4%/1% mechanism; any sentiment retest must state the specific incremental question and preserve the current model rules.

Research discipline: one clearly defined theory per run; no threshold sweeps unless the user explicitly asks; compare A and B to matched controls; same dates, costs, and execution; preserve all rejected findings; no changes to frozen models without explicit user approval. The user has asked to defer deep data audits until a theory first appears promising, but do not conceal known limitations or claim a preliminary screen is audited.


### Additional macro screen (2026-12-15)

The Chicago Fed NFCI Credit Subindex below-zero early-entry gate was tested as a separate challenger and rejected. It reduced Candidate A/B ending wealth by roughly 15.5%, lowered CAGR by about 0.94 percentage points, and did not materially improve maximum drawdown. Do not use or tune this rule. See research/NFCI_CREDIT_SUBINDEX_EARLY_ENTRY_GATE_SCREEN_REPORT_2026-12-15.md. The next research arm is a separate technical confirmation filter for the existing 4%/1% early-entry mechanism, followed by a sentiment hypothesis if a defensible historical dataset and publication-timing convention are available.


### Technical early-entry screen (2026-12-15)

The weekly SPY MACD histogram > 0 early-entry gate was screened and rejected. It materially reduced ending wealth and CAGR, worsened maximum drawdown (particularly for Candidate B), and lowered Sharpe. Do not adopt or parameter-tune this rule. See research/WEEKLY_MACD_EARLY_ENTRY_GATE_SCREEN_REPORT_2026-12-15.md. Next test a sentiment-based reentry confirmation using the CNN Fear & Greed overlap period from 2021-02-01, with a one-session lag and clearly stated historical data provenance.


### CNN Fear & Greed early-entry screen (2026-12-15)

The CNN Fear & Greed >25 (outside Extreme Fear) prior-session early-entry gate was screened on current client-ready Candidates A and B over the CNN-era overlap beginning 2021-02-01 and rejected. It reduced CAGR and worsened maximum drawdown for both candidates; do not adopt or tune. See research/CNN_FEAR_GREED_EARLY_ENTRY_GATE_SCREEN_REPORT_2026-12-15.md. This is distinct from the user's previously proposed Extreme Greed 10% trim / Neutral re-entry overlay. The older four-candidate archive test trimmed 10% of total portfolio NAV pro-rata, not literally 10% of the currently held leading position; that exact interpretation remains a separate potential test on current A/B.


### Literal CNN Extreme Greed leading-position trim overlay (2026-12-15)

The user's 10% Extreme Greed trim / Neutral re-entry proposal was tested on current client-ready A/B, including the 4%/1% early-entry state machine. The literal test trimmed 10% of a fully invested risk-on leader only (SPY for A; SPY or QQQ for B), held it in BIL until CNN Fear & Greed returned to 45-55 inclusive, then reinvested into the model's then-current base allocation. It did not trigger in defensive or mixed early-entry states. It reduced ending wealth by 3.06% for A and 3.35% for B, lowered CAGR, and did not improve maximum drawdown. Reject this overlay as tested; no BIL allocation is added to the base candidates. See research/CNN_EXTREME_GREED_10PCT_LEADING_POSITION_OVERLAY_CLIENT_READY_AB_REPORT_2026-12-15.md.


### DGS10 13-week rising-yield defensive BIL substitution (2026-12-15)

A predeclared macro challenger was tested: when the base model is risk-off, replace the 75% IEF sleeve with 75% BIL if DGS10 is above its value 65 XNYS sessions earlier; otherwise retain 75% IEF. The 25% XLP sleeve and all risk-on/4%/1% rules remain unchanged. The full substitution improved both candidates materially during the 2021-2026 overlap and improved the selected 2022 correction, but lowered full-sample CAGR by about 0.40 percentage points; Candidate A's full max drawdown was unchanged, while B's improved. 2011-2020 performance weakened. This is a promising regime-dependent challenger, not an adopted rule. Next fixed robustness check: substitute half of the IEF sleeve (37.5% IEF /37.5% BIL /25% XLP) under the same signal. See research/DGS10_13W_TREND_DEFENSIVE_BIL_SUBSTITUTION_SCREEN_2026-12-15.md.


### Half IEF-to-BIL substitution under rising 10-year yields — promising, pending audit (2026-12-15)

The fixed half-substitution challenger uses 37.5% IEF /37.5% BIL /25% XLP in the defensive state when DGS10 is above its value 65 XNYS sessions earlier at month-end; otherwise it keeps 75% IEF /25% XLP. Risk-on and 4%/1% early-entry rules remain unchanged. This improved both candidates' 2021-2026 overlap CAGR, drawdown, and Sharpe, and improved Candidate B's full-sample maximum drawdown, but reduced full-sample CAGR by about 0.19pp and slightly lowered full-sample Sharpe. It is the strongest current challenger but is not adopted. Next action is targeted BIL OHLC/distribution and DGS10 release-time/vintage validation, followed by explicit-cashflow rerun. See research/DGS10_13W_TREND_HALF_IEF_BIL_DEFENSIVE_SUBSTITUTION_SCREEN_2026-12-15.md.


### CNN Extreme Fear entry assist — promising, not adopted (2026-12-15)

A challenger allows prior-session CNN Fear & Greed <=25 to substitute for the declining 20-session realized-volatility gate after the mandatory 4% rebound. The 1% buffered reversal and saved-allocation rules remain unchanged. It improved full-sample CAGR by about 0.235pp for A and 0.236pp for B and improved Sharpe, but Candidate B max drawdown worsened slightly and the selected 2022 correction became materially worse for both candidates. Keep as a promising return-enhancement challenger only. Next test is a 2x2 ablation with the half IEF-to-BIL rising-yield defensive substitution. See research/CNN_FEAR_GREED_EXTREME_FEAR_ENTRY_ASSIST_SCREEN_REPORT_2026-12-15.md.


### BIL input validation (2026-12-15)

Official SSGA NAV history and historical distribution workbooks were compared with Yahoo BIL OHLC and the repository distribution ledger. The 2:1 NAV share-basis adjustment before 2017-11-30 and 1:1 thereafter is confirmed; all ledger split factors match. Yahoo market prices and SSGA NAV total returns are closely aligned over the full history (cumulative difference about 0.089%). The 234-date distribution ledger matches the official workbook except for one flagged 2022-03-01 $0.022 override, corroborated by public dividend sources but not by the SSGA workbook row. Keep this exception flagged. The half IEF-to-BIL challenger now has sufficiently strong source validation to proceed to the combined A/B ablation and then explicit-cashflow rerun; it is still not adopted. See research/BIL_OFFICIAL_SSGA_NAV_DISTRIBUTION_AND_DGS10_TIMING_AUDIT_2026-12-15.md.


### DGS10 release-aware timing correction (2026-12-15)

The first rising-yield BIL screens used a next-calendar-day shortcut that was too early. H.15 releases at 4:15 p.m. ET on the next Federal business day; a DGS10 observation becomes usable at the close of the next XNYS session after release. Use the corrected release calendar with special closures 2018-12-05 and 2025-01-09. The authoritative half-substitution result is research/DGS10_H15_RELEASE_AWARE_HALF_IEF_BIL_SCREEN_2026-12-15.md (run 49564885833). Latest raw DGS10 is 4.88% for Dec11, released Dec14 after close and usable Dec15 close; latest usable at Dec14 close was 4.93% for Dec10, with 65-session change +0.10pp. Earlier one-calendar-day DGS10 screens are superseded. The current model remains risk-on, so no current allocation changes.


## 2026-12-15 — current research frontier after corrected 2x2 ablation

### Frozen client-ready candidates
Candidate A remains the SPY/XLU 10-month monthly relative-strength model with the frozen 4% rebound / 1% buffered reversal early-entry mechanism. Candidate B adds the 14-month monthly Wilder RSI(QQQ) > RSI(SPY) risk-on leadership overlay. Neither candidate has been changed or approved for live use.

### Promising challengers, not adopted
1. CNN Extreme Fear entry assist: after the mandatory 4% SPY rebound, a previous-XNYS-session CNN Fear & Greed score <=25 may substitute for the 20-session realized-volatility-declining confirmation. Normal volatility confirmation remains sufficient. The 1% buffered reversal, saved allocation restore, and fresh-lower-close rearm are unchanged. Active only from 2021-02-01; exact prior-session observation required.
2. DGS10 half-IEF-to-BIL defensive substitution: at completed month-end risk-off signal, if latest available DGS10 is above its value 65 XNYS sessions earlier, use 37.5% IEF /37.5% BIL /25% XLP; otherwise retain 75% IEF /25% XLP.
3. Their combined 2x2 challenger has been screened with corrected H.15 release timing. It modestly improves full-sample ending wealth/CAGR versus control and materially improves Candidate B max drawdown, especially in the 2021+ overlap. It is a promising Candidate B risk-reduction variant but not a clear universal winner: full-sample CAGR benefit is small, it does not improve Candidate A max DD, and it does not dominate fear-assist-only on CAGR or Sharpe.

Corrected 2x2 report: research/COMBINED_CNN_EXTREME_FEAR_DGS10_HALF_BIL_2X2_ABLATION_REPORT_2026-12-15.md. Valid run 49565263891; artifact 16892198801; code commit 76df0b6658ea56047bbb1c6504d432e648fc13fa. Do not use superseded combined run 49564789551; it used the premature DGS10 one-calendar-day availability mapping.

### DGS10 point-in-time availability rule
H.15 is published at 4:15 p.m. ET on the next Federal business day after the observation, after the 4:00 p.m. ET equity close. The observation is first usable by a close-based XNYS signal at the close of the next XNYS session after the H.15 release date. Standard Federal holidays plus special Board closures on 2018-12-05 and 2025-01-09 are included. Do not use obs_date+1 calendar day. Current FRED history is not a full ALFRED vintage reconstruction.

### BIL input validation
BIL Yahoo OHLC has exact XNYS session coverage 2007-05-30 to 2026-12-14 and passes an independent SSGA NAV/share-basis comparison. The 1-for-2 reverse split effective 2017-11-30 requires pre-split NAV/distribution amounts to be doubled to Yahoo current-share basis. The 234-row BIL distribution ledger matches official SSGA dates and raw amounts; one 2022-03-01 $0.022 override is flagged because SSGA workbook shows zero while independent public dividend sources corroborate it. See research/BIL_OFFICIAL_SSGA_NAV_DISTRIBUTION_LINEAGE_AUDIT_2026-12-15.md.

### Next mandatory research step
Build a **versioned explicit-cashflow 2x2 engine** for the exact frozen client-ready A/B and the four variants. Preserve exact signals and state transitions; do not alter monthly rules or the 4%/1% mechanism. For BIL, use split-adjusted current-share-basis OHLC for market fills, accrue distribution receivables to holders at ex-date, and pay receivables on the official SSGA payable date. Derive BIL record/payable dates from the official SSGA historical distributions workbook; apply the 2022-03-01 override only as a separately flagged sensitivity. Apply 5 bps per traded side. Compare COMBINED Candidate B against FEAR_ASSIST_ONLY Candidate B and CONTROL Candidate B, with the same data, cashflows, dates, and costs. Do not change the base candidates or promote the challenger until the explicit-cashflow audit is complete and the user approves.


### CNN sentiment source update (2026-12-15)

Use CNN's official graphdata endpoint `https://production.dataviz.cnn.io/index/fearandgreed/graphdata/2021-02-01` for future runs. Save raw JSON and SHA-256, retain latest timestamp per date, and map observations to the next XNYS session with exact prior-session matching. The third-party archive matched 1,473/1,474 common daily scores; one threshold-crossing mismatch was 2026-12-11 (archive 24.457 vs official 27.8). On 2026-12-14 the model was MONTHLY_RISK_ON, so this mismatch did not affect the 2x2 result through that date. The official endpoint is revisable and not a point-in-time vintage archive. See research/CNN_FEAR_GREED_OFFICIAL_API_VALIDATION_2026-12-15.md.


## 2026-12-16 — RF2 recovery-failure screen completed; all variants rejected

- Corrected run 49885346558 succeeded (commit e0a23b91468ae35a64cb99784803c377b0f4a542); artifact 17041181629, ZIP digest sha256:639c06442e008ee0968648591913ac056515dcc6f6905d468120956b888f088b. The earlier run 49884652637 is invalid and withdrawn because its state machine omitted the EARLY_ENTRY_PENDING transition.
- Matched data: 4,916 XNYS sessions, 2007-06-01–2026-12-14; exact price SHA 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba; rebuilt point-in-time 50-day breadth SHA 89a26e08c49b3b916f218492a9488f5171716708ea018d583939faf98116736a; minimum coverage 98.8048%. Explicit cashflow engine and 5 bps per traded side; accounting residuals <5e-10.
- Corrected baseline reproduced: A $923,979.51 / 12.0538% CAGR / -17.3169% MaxDD / Sharpe 0.9731; B $1,064,336.46 / 12.8678% / -19.2416% / 0.9123.
- RF2-A/B/C all materially reduced ending wealth and CAGR. A variants had no MaxDD improvement at all; B RF2-A/C improved MaxDD by 2.25/2.58 pp but sacrificed 17.63%/14.29% ending value and about 1.11/0.89 pp CAGR; B RF2-B improved MaxDD only 0.14 pp. All six variants reduced Sharpe.
- Decision: reject all three tested RF2 definitions; do not tune them on the same sample or change A/B. Full report: research/RF2_RECOVERY_FAILURE_RESULTS_2026-12-16.md. Preserve artifact and event-level ledgers.

## 2026-12-16 — next hypothesis intake: multi-domain correction-risk conditions

- User supplied Gemini's list of possible pre-correction conditions: breadth divergence, RSI/MACD momentum divergence, defensive-sector rotation, moving-average breakdowns/volume; extreme bullish sentiment/low cash, suppressed VIX, margin debt/leverage, stretched valuations; tightening financial conditions/real yields, widening credit spreads, yield-curve inversion/bear steepening, leading economic indicators and earnings revisions.
- Treat these as hypotheses, not as conditions that “almost always” precede corrections. Distinguish vulnerability/valuation or macro-cycle signals from actionable near-term timing signals. The most useful next tests should measure incremental value beyond frozen Candidates A/B, use point-in-time availability, chronological holdout, and require portfolio benefit—not just in-sample association or event correlation.
- Avoid repeating already rejected versions: NFCI and NFCI Credit early-entry gates; BAA10Y spread and VIX/VIX3M screens; earnings-revision/NERI arm (user closed it); cross-asset risk-appetite composite; and the three RF2 variants. Keep A/B frozen.


## 2026-12-16 — cross-asset risk-appetite leadership screen

- Completed workflow run 49871347098; artifact 17034930522; ZIP SHA-256 30f3daf637184cc83fc2760e1db9a1522ae0d91f7b0f7dc9d81eb4c2aecb1f03. Results report: research/CROSS_ASSET_RISK_APPETITE_SCREEN_RESULTS_2026-12-16.md.
- Feature: equal-weight mean of 63-session IWM/SPY, RSP/SPY and XLI/XLP relative momentum. Compared PRICE_ONLY, CROSS_ASSET_ONLY and PRICE_PLUS_CROSS_ASSET against next-20-session >=5% and next-60-session >=8% SPY drawdown targets.
- Combined model improved full daily holdout AUC by 0.0140 and 0.0249 respectively, but Brier improvement was marginal, Brier skill remained negative versus constant-rate baseline, and top-decile event rate/recall did not improve. Month-end 60-session diagnostic deteriorated; 2023-2026 AUC reversed the 2019-2022 advantage for the 60-session target.
- Decision: NOT PROMOTED. Do not tune this holdout or change Candidate A/B. Preserve script, spec, report and artifact.
- Next distinct technical test: preregistered SPY downside-volume distribution-day screen; predictive-only, not a portfolio rule. Script, spec and workflow are in research/spy_downside_volume_distribution_screen.py, research/spy_downside_volume_distribution_screen_spec_2026-12-16.md and .github/workflows/spy-downside-volume-distribution-screen.yml. Workflow file is active, but no run was returned for the app-authored commit; do not claim results until an actual Actions run and artifact are inspected.


## 2026-12-16 research update — downside-volume distribution-day screen

The SPY downside-volume distribution-day incremental screen completed using the verified audited A/B price panel. Full report: `research/SPY_DOWNSIDE_VOLUME_DISTRIBUTION_SCREEN_RESULTS_2026-12-16.md`. Decision: NOT PROMOTED. Adding SPY downside-volume features to the price-only warning baseline worsened both Brier score and AUC for the 5%/20-session and 8%/60-session targets on the full chronological holdout. Subperiod stability was poor; month-end diagnostics did not provide consistent support. Volume-only showed some concentration in its top-decile alerts for the deeper drawdown target, but weaker AUC than price-only and no incremental improvement to the existing baseline. Close this definition; no portfolio overlay, no allocation changes, and no changes to frozen Leading Candidate A or B. SPY volume is not a substitute for constituent-level market breadth/volume.


## 2026-12-16 — New yield-curve challenger pending

A distinct predictive screen is registered for Treasury curve inversion and re-steepening. Primary series: DGS10-DGS3MO (10Y-3M); confirmatory: DGS10-DGS2 (10Y-2Y). This is not a repeat of the DGS10 13-week yield-direction/BIL substitution work or the BAA10Y corporate-credit screen. Fixed feature definitions and methodology are in `research/TREASURY_YIELD_CURVE_SCREEN_SPEC_2026-12-16.md`; script is `research/treasury_yield_curve_incremental_screen.py`. Current FRED history is not a full PIT vintage reconstruction; data are conservatively aligned to the second XNYS session after observation date. Workflow attempts 49908508599 and 49908529491 failed at the checksum gate; the pin was corrected in commit 441a41dfcf341f94c9981f5cdfe2edec07970c9c to 13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba. Run 49908818745 then passed input verification and downloaded all FRED inputs, but failed before analysis due to a manifest dictionary syntax error. Script corrected in commit cda0b14ed3887b84492edc41e94eff2237239394. Latest run 49909156807 is in progress; no results until its successful artifact is inspected.




## 2026-12-16 — Treasury yield-curve screen completed and reviewed

- Successful run 49909156807; artifact ID 17048533772; artifact ZIP SHA-256 `368d988127259dbcb1e9aaf954d76b153d48b1b6178b9144c344c842a81ac2de`.
- Report: `research/TREASURY_YIELD_CURVE_SCREEN_RESULTS_2026-12-16.md` (commit f3e033eedbdfcc0f808ee72d804124d52f02ccdf).
- Primary 10Y-3M model not promoted: adding the curve feature bundle worsened Brier and AUC for both the 5%/20-session and 8%/60-session targets.
- 10Y-2Y combined model showed a promising improvement for 8%/60 sessions: full-holdout Brier 0.14782 -> 0.14376, AUC 0.62055 -> 0.65369, top-decile event rate 24.23% -> 32.47%; improvements also appeared in 2019-2022, 2023+, and month-end diagnostics. Short-horizon evidence was mixed.
- Critical audit: 10Y-2Y inversion, recent-inversion, and steepening flags were all zero throughout the 2008-2018 training sample; their fitted coefficients were zero. Thus the promising 10Y-2Y result is from continuous spread level/change features, not learned inversion/re-steepening effects. The actual inversion hypothesis remains unvalidated.
- Disposition: no portfolio overlay, no promotion, and no Candidate A/B changes. Retain continuous 10Y-2Y as exploratory follow-up; a valid inversion test needs training data containing prior inversion episodes (e.g. pre-2007 price history).




## 2026-12-16 — Extended-history yield-curve inversion follow-up registered

- The completed 2007-start screen showed 10Y-2Y inversion/recent-inversion/steepening flags were all zero in its 2008-2018 training sample. Therefore the 10Y-2Y 60-session improvement came from continuous spread level/change features, not learned inversion effects.
- Registered a narrowly scoped follow-up that extends SPY adjusted-close history to its 1993 inception, preserving the same 10Y-3M/10Y-2Y feature definitions, 2018-09-28 training cutoff, 2019+ holdout, targets, price features, and logistic model. This is a training-coverage correction, not a threshold sweep.
- Script: `research/treasury_yield_curve_extended_history_screen.py`; spec: `research/TREASURY_YIELD_CURVE_EXTENDED_HISTORY_SPEC_2026-12-16.md`; workflow: `.github/workflows/treasury-yield-curve-extended-history-screen.yml`.
- Yahoo SPY adjusted-close data are downloaded and hashed per run; FRED DGS10/DGS3MO/DGS2 use the same conservative two-XNYS-session availability lag. Yahoo adjusted history is retrospectively adjusted and not a PIT raw-price feed; this is disclosed.
- Workflow run 49909820651 is in progress. No extended-history results yet. Candidates A/B remain frozen.




## 2026-12-16 — Extended-history yield-curve follow-up completed

- Successful run 49909820651; artifact ID 17049174763; artifact ZIP SHA-256 `343beb4359820cdc7a2e72929371306fb5ce4f99e9a0e5b7f0865cdecdbbb0c2`.
- Report: `research/TREASURY_YIELD_CURVE_EXTENDED_HISTORY_RESULTS_2026-12-16.md` (commit 666f8492b1f52bccf662e9482511f6a8f9a00ec2).
- Extended Yahoo SPY adjusted-close history from 1993-01-29; train 1994-01-26–2018-09-28 (6,214 observations), holdout 2019-01-02–2026-09-22 (1,941 observations). Input SHA-256 `b5f0aba038d7cb5f37b5b84af722672b4c696cf0b8ccdfcde2304a9567c97f74`.
- The extended training sample now contains 10Y-3M and 10Y-2Y inversion/recent-inversion/steepening observations, so the binary features are learnable.
- Result: NOT PROMOTED. 10Y-3M combined model worsens both targets. 10Y-2Y combined model has some full-holdout improvement, especially 8%/60 sessions, but reverses materially in 2023+ and is mixed at month-end. No stable incremental warning value.
- Close this yield-curve definition; no portfolio overlay, no allocation changes, no tuning on the same holdout. Leading Candidates A/B remain frozen.




## 2026-12-17 — U.S. LEI / OECD CLI data gate

- Completed a data-readiness review before attempting a model. OECD U.S. amplitude-adjusted CLI (FRED `USALOLITOAASTSAM`) has monthly observations from 1955, but ALFRED release/vintage history begins 2018-07-17. Current historical values are not a full point-in-time history.
- OECD publishes CLIs monthly; observation reference periods lag publication. A simple month-end lag cannot repair revised-history look-ahead.
- The Conference Board says its LEI press releases show only the latest six months and recommends the full BCI electronic dataset because historical revisions are common and irregular. It identifies the official online BCI files as the source of full history; we have not established a free, full point-in-time vintage archive. No paid data access is authorized.
- Decision: LEI is DATA-BLOCKED — NOT TESTED, not rejected. Do not backtest current revised OECD values as if they were known in earlier periods or splice press releases into a synthetic full history. If a legitimate vintage archive becomes available, audit it before preregistering a test.
- Assessment: `research/LEI_DATA_AVAILABILITY_ASSESSMENT_2026-12-17.md` (commit 8bc4c9d2adbfef83c1bd138bc8d374fd7f3d925a).
- Frozen Candidates A/B unchanged; no allocation or signal changes.


## 2026-12-17 — FINRA margin-debt leverage data gate

- Investigated the untested Gemini hypothesis that elevated investor leverage / margin debt may precede or amplify corrections.
- FINRA's official Margin Statistics page confirms month-end reporting under Rule 4521(d), typical publication in the third week of the following month, historical downloadable data from January 1997, and a warning that monthly variations may partly reflect firms changing calculation methods.
- FINRA explicitly says it does not provide the data outside its webpage and data feeds are unavailable. The downloadable historical spreadsheet is not a preserved point-in-time vintage archive; no authoritative full historical vintage/revision log was established.
- A publication lag alone does not solve missing historical vintages. Do not backtest current historical values as if they were contemporaneously known, and do not treat third-party redistributed current histories as vintage archives.
- Decision: **DATA-BLOCKED — NOT TESTED**, not rejected. A prospective archive can be captured from now forward, but it cannot validate a long historical strategy.
- Assessment: `research/FINRA_MARGIN_DEBT_DATA_AVAILABILITY_ASSESSMENT_2026-12-17.md` (commit 83a8ec832fbe45fbbc50b852eca005dc10f4979c).
- Frozen Candidates A/B unchanged; no model or allocation change.


## 2026-12-17 — CFTC TFF S&P 500 positioning screen registered

- Investigated CFTC Commitments of Traders as the next distinct leverage/positioning hypothesis after FINRA margin debt proved data-blocked.
- Official CFTC TFF Futures Only view confirms E-mini S&P 500 futures (contract code 13874A) and fields for open interest, Asset Manager positions, and Leveraged Money positions. Use the Futures Only filtered view (dataset gpe5-46if), not TFF_All, which combines futures-only and futures/options records.
- TFF was introduced in July 2010. CFTC's 2006–2010 historical TFF extension uses later trader classifications (backcasting), so the test excludes all report dates before 2010-07-22.
- CFTC states old weekly reports were generally Tuesday-position / Friday 3:30 p.m. ET publications, but no complete historical release-date list is retained. A fixed report-date + 7 calendar day knowledge lag, followed by next XNYS open, is preregistered. This is deliberately conservative and will not be shortened after results are seen.
- Important current regime change: CFTC began semiweekly publication on 2026-12-16 (Monday positions published Wednesday; Wednesday positions published Friday). Exclude report dates on/after 2026-12-14 from the historical weekly test; any future monitoring needs separate semiweekly timing logic.
- TFF categories are imperfect proxies: Leveraged Money typically includes hedge funds/CTAs/CPOs and other money managers; Asset Manager includes institutional investors. Classification is by predominant business purpose, not necessarily the intent of each futures position. CFTC also notes that classifications can change.
- Fixed four-feature specification: Leveraged Money net position / OI; Asset Manager net position / OI; and four-report changes in each. Compare only against the previously fixed price-only predictor, using existing 5%/20-session and 8%/60-session targets, chronological train through 2018-09-28 and holdout from 2019-01-02. No thresholds or feature sweeps.
- Assessment: `research/CFTC_TFF_POSITIONING_DATA_READINESS_2026-12-17.md` (commit 3caf42aa33e907b9302d8e2be639cec90fc89826).
- Preregistered spec: `research/CFTC_TFF_POSITIONING_SCREEN_SPEC_2026-12-17.md` (commit bb93b68bb04ae5fefc879bfedaf80d956722e1b9).
- Status: registered, not executed. Next step is raw data retrieval and validation; stop if the contract/report-date series, fields, or weekly completeness do not pass. Frozen Leading Candidates A/B unchanged.


## 2026-12-17 — CFTC TFF S&P 500 positioning screen completed: NOT PROMOTED

- Retrieved official CFTC TFF Futures Only dataset gpe5-46if for E-MINI S&P 500 contract 13874A. The resolved API fields were report_date_as_yyyy_mm_dd, contract_market_name, cftc_contract_market_code, open_interest_all, asset_mgr_positions_long/short, and lev_money_positions_long/short.
- Raw retrieval/validation run 50148082367 succeeded; artifact 17160476882; ZIP SHA-256 5aa2e0a6bf1171efa9a19e70f4271da9f98eb8faf1dd96c5b3ec7db794f0b67a. Retrieved 855 records / 855 unique dates from 2010-07-27 through 2026-12-08. No duplicate dates, identity mismatches, missing required values, nonpositive OI, or negative positions.
- Six report-date intervals were 8 calendar days; none exceeded 14 days: 2012-12-31→2013-01-08, 2017-07-03→2017-07-11, 2018-12-31→2019-01-08, 2020-12-21→2020-12-29, 2023-07-03→2023-07-11, and 2025-11-10→2025-11-18. No synthetic weekly observations were added. Daily as-of panel carries forward only the latest published report; maximum report age was 14 calendar days.
- Raw JSON SHA-256 cc0ac39ecc9bdb05be85e557ece02e05b26c83f19a81a63e032eafcd9166c1bf; normalized CSV SHA-256 16e345c42c7dc74f33e9cf97bf04ba784ad7ab00e4674bb5604891e7005715a0.
- Availability remained exactly as preregistered: report date + 7 calendar days, then next XNYS session on or after that date. First report 2010-07-27; first available session 2010-08-03. Weekly sample ends 2026-12-08 and excludes the semiweekly reporting regime.
- Incremental screen uses exactly four features: Leveraged Money net/OI; Asset Manager net/OI; four-report absolute change in each. No spreads, alternate horizons, thresholds, or category sweeps.
- Exact prior audited SPY input was reused (CSV SHA-256 7d3e87cdf7b94478e58737252c63c81740bed7a8792df8cd5a1f4a174c0537f6). Matched training sample 2010-08-31–2018-09-28 (2,035 observations); holdout 2019-01-02–2026-09-18 (1,939 observations). Price-only and price-plus-COT models use identical dates and rows, StandardScaler fitted on training only, L2 logistic regression C=1.0, and fixed top-decile alert budget.
- Full holdout 5%/20-session event: price-only Brier 0.1486, AUC 0.5309, top-decile precision 26.29%, recall 16.89%, FPR 8.74%; price+COT Brier 0.1578, AUC 0.5267, precision 13.40%, recall 8.61%, FPR 10.26%.
- Full holdout 8%/60-session event: price-only Brier 0.1530, AUC 0.5500, precision 22.68%, recall 13.06%, FPR 9.36%; price+COT Brier 0.1853, AUC 0.4131, precision 9.28%, recall 5.34%, FPR 10.99%.
- Brier worsened in every reported month-end and subperiod comparison. In the top predicted-risk decile, price+COT mean predicted probabilities were 57.0% vs 13.4% observed for the 5% event, and 58.3% vs 9.3% observed for the 8% event; the COT augmentation substantially worsened upper-tail overconfidence.
- Final reproducibility workflow run 50148674114 succeeded; artifact 17161150180; ZIP SHA-256 832e19686e9ebe29e972bca6ad3627ca53696399d941d09a19875a35f1b1dcb7. It includes raw CFTC JSON, metadata, normalized CSV, validation summary, per-report features, daily aligned panel, predictions, metrics, subperiod/month-end diagnostics, and calibration deciles.
- Result report: research/CFTC_TFF_POSITIONING_SCREEN_RESULTS_2026-12-17.md (commit 9ac64584d86202884865815f1348b047d5769620).
- Reproducible scripts/workflows: research/cftc_tff_retrieve_validate.py; research/cftc_tff_incremental_screen.py; .github/workflows/cftc-tff-retrieve-validate.yml; .github/workflows/cftc-tff-incremental-screen.yml.
- Decision: **NOT PROMOTED; close this feature definition.** No portfolio backtest is authorized or warranted. Do not tune variants against this holdout. Leading Candidates A and B remain frozen and unchanged.


## 2026-12-17 — AAII weekly sentiment incremental screen completed: NOT PROMOTED

- AAII historical XLS was successfully retrieved without credentials or paid membership from https://www.aaii.com/files/surveys/sentiment.xls. Workbook SHA-256 e96051b03a7d8b1b46eef6b01b18cfffdd61062c0ed098524025a09c28fff02c.
- Workbook audit: run 50149403433, artifact 17161440415, ZIP SHA-256 3272451bb3e8ca6b8c876ec66ab366b3139d189a87f6bbb0e93dcf335aa023fd. The SENTIMENT sheet has 2,057 dated rows across 1987-06-26 to 2026-12-17; main test uses 1,041 online-era weekly reports from 2007-01-04 to 2026-12-17. No missing sentiment percentages in the main sample.
- AAII's survey moved from mailed random sample to online member voting around 2000. Main test excludes pre-2000. AAII says survey results are published Thursday mornings; feature availability is conservatively delayed to the next XNYS session strictly after reported date.
- One 14-day gap, 2021-01-07 to 2021-01-21, corresponds to the AAII-documented software error preventing tabulation of the survey period ending 2021-01-13. No synthetic weekly observation was inserted; the last actually published value remains the as-of reading until the next report.
- Four fixed features: bullish share, bearish share, four-report change in bullish share, four-report change in bearish share. Workbook full-history averages, standard deviations, and other derived fields were ignored.
- Exact audited SPY panel reused (CSV SHA-256 7d3e87cdf7b94478e58737252c63c81740bed7a8792df8cd5a1f4a174c0537f6). Matched training sample 2008-01-02–2018-09-28 (2,706 observations); holdout 2019-01-02–2026-09-18 (1,939 observations).
- Full holdout 5%/20-session event: price-only Brier 0.13240, AUC 0.65755, top-decile precision 28.35%, recall 18.21%, FPR 8.49%; price+AAII Brier 0.13817, AUC 0.58151, precision 25.26%, recall 16.23%, FPR 8.86%.
- Full holdout 8%/60-session event: price-only Brier 0.14782, AUC 0.62055, precision 24.23%, recall 13.95%, FPR 9.18%; price+AAII Brier 0.14760, AUC 0.61723, precision 25.26%, recall 14.54%, FPR 9.05%.
- The tiny 8% target Brier improvement (0.00022) is offset by lower AUC and lack of stability: month-end and 2023+ diagnostics worsen; only 2019-2022 is modestly better. The 5% target deteriorates across all diagnostics.
- Final screen run 50150219844 succeeded; artifact 17160642387; ZIP SHA-256 55bbd7585c615fdc2d6e96204a783931f316d9de18e0db636989453a37359232.
- Reports: research/AAII_SENTIMENT_DATA_READINESS_2026-12-17.md (commit 6dd526190f6c43746c810d6b2afc2ebe7de32758); research/AAII_SENTIMENT_INCREMENTAL_SCREEN_RESULTS_2026-12-17.md (commit 44f7b260a8a1bef7cd8a789f03e354e268962b62).
- Reproducible scripts/workflows: research/aaii_historical_data_access_probe.py; research/aaii_historical_sentiment_audit.py; research/aaii_sentiment_incremental_screen.py; .github/workflows/aaii-historical-data-access-probe.yml; .github/workflows/aaii-historical-sentiment-audit.yml; .github/workflows/aaii-sentiment-incremental-screen.yml.
- Decision: **NOT PROMOTED / close this feature definition.** Do not sweep alternative AAII feature sets or run a portfolio backtest. Leading Candidates A and B remain frozen.


## 2026-12-17 — CBOE index put/call ratio screen completed: NOT PROMOTED

- Data gate passed. Official CBOE legacy indexpc.csv covered 2006-11-01 through 2019-10-04 (3,253 rows); official dated daily JSON covered 2019-10-07 through 2026-12-15 (1,808/1,808 expected XNYS sessions successful). Combined series has 5,061 XNYS sessions, no missing dates, no extra dates, no duplicates, and no zero/invalid ratios. Ratio range 0.35–3.50.
- Legacy CSV SHA-256 d619345a5ad883c5180ade2e04fd152b463991325bb2001851038b1ce5baa805; normalized combined CSV SHA-256 239179f6660c92c4a8674c6e70efb9334594dbb8020302538bf9d387e3953819; raw daily JSONL SHA-256 c3ea9f51efcabd0da0ac04d00569d47f1130f054883dfc56755e781b8f880219.
- Final data audit run 50151749354; artifact 17160698146; ZIP SHA-256 bd0a28d87c56cbe6b01234bc83ffae79425d68a69fc3fc8a6ae88140f91e261d. The artifact contains the legacy CSV, normalized combined series, validation summary, and 1,808 raw JSON responses.
- CBOE legacy source notes a volume-methodology break on 2012-06-01 (cleared OCC volume through 2012-05-31, preliminary reported volume thereafter). Pre-2012-06-01 data excluded from model. The 2019-10 source transition has no overlapping business day for reconciliation; CBOE data are exchange-specific and CBOE disclaims guaranteed accuracy.
- Frozen challenger used only CBOE INDEX PUT/CALL RATIO: five-session trailing mean and five-session absolute change. Availability is next XNYS session open after trade date.
- Matched training sample 2012-06-11–2018-09-28 (1,587 observations); holdout 2019-01-02–2026-09-18 (1,939 observations). Price-only and price-plus-CBOE use identical rows; StandardScaler fit on training only; L2 logistic regression C=1.0; top-decile alert budget fixed.
- Full holdout 5%/20-session event: price-only Brier 0.13964, AUC 0.49622, top-decile precision 16.49%, recall 10.60%, FPR 9.90%; price+CBOE Brier 0.14024, AUC 0.49780, precision 19.07%, recall 12.25%, FPR 9.59%.
- Full holdout 8%/60-session event: price-only Brier 0.15466, AUC 0.50105, precision 22.68%, recall 13.06%, FPR 9.36%; price+CBOE Brier 0.15707, AUC 0.44997, precision 9.28%, recall 5.34%, FPR 10.99%.
- The 5% target's top-decile precision/recall rose modestly but Brier worsened and AUC was essentially flat; the 8% target deteriorated materially. Month-end and subperiod results are not robust.
- Final screen run 50152848164; artifact 17162556737; ZIP SHA-256 3c4c64f97523e3838cb9f92c61fe9f853dba51039c31e3be0789bdbe2cdabadd.
- Reports: research/CBOE_INDEX_PUT_CALL_DATA_READINESS_2026-12-17.md (commit c46c4c1282db68776827f104038109c57ef447bd); research/CBOE_INDEX_PUT_CALL_SCREEN_RESULTS_2026-12-17.md (commit ddf2052a71f581b52f24c390ead229502c5f0e33); preregistration research/CBOE_INDEX_PUT_CALL_SCREEN_SPEC_2026-12-17.md.
- Scripts/workflows: research/cboe_index_put_call_retrieve_audit.py; research/cboe_index_put_call_incremental_screen.py; .github/workflows/cboe-index-put-call-audit.yml; .github/workflows/cboe-index-put-call-incremental-screen.yml.
- Decision: **NOT PROMOTED / close this feature definition.** Do not tune alternate ratios, windows, or thresholds; no portfolio backtest. Leading Candidates A and B remain frozen.


## 2026-12-17 — NAAIM Exposure Index: DATA-BLOCKED / NOT TESTED

- NAAIM is a relevant professional-manager equity exposure survey, with weekly Wednesday reports on a -200% to +200% scale.
- NAAIM's official page now provides only three-month-delayed public data; current values and more than 20 years of history are subscription-only for non-members. The FAQ confirms non-member subscriptions and API access are paid. Current NAAIM members retain complimentary access.
- The public embedded table exposes only a limited delayed recent history (approximately 2.5 years), insufficient for the frozen training/holdout test. The chart iframe did not expose a downloadable full-history dataset.
- No paid subscription or third-party paid API was used. Do not infer missing history from charts or third-party snippets.
- Assessment: research/NAAIM_EXPOSURE_INDEX_DATA_AVAILABILITY_2026-12-17.md (commit 1f23d9e6a5).
- Official sources: https://naaim.org/programs/naaim-exposure-index/ and https://naaim.org/programs/naaim-exposure-index/faqs/.
- Status: **DATA-BLOCKED / NOT TESTED**. Reassess only if a lawful full-history export is supplied or paid access is explicitly authorized. Leading Candidates A and B remain frozen.


## 2026-12-17 — CBOE SKEW Index screen completed: NOT PROMOTED

- Official CBOE SKEW history file downloaded and audited. 9,292 rows, 1990-01-02–2026-12-16; normalized source SHA-256 a918b97b1786f7416c23351a71b98fa424d2ae30f4d127265e9b8a32d5cd059e; original source SHA-256 1ec2fb82681a3281fc7bc18ab97e47ffadfa43f1b25940d7e482ffde65e10746.
- Post-2007 series: 5,016 rows, 2007-01-03–2026-12-16. Five isolated missing XNYS sessions: 2011-02-09, 2017-09-14, 2018-12-03, 2019-07-05, 2024-11-29. Raw source left unchanged; daily as-of panel carries the last published close for one session only and marks stale. One 13-calendar-day gap in 2000 is before the model sample. Audit status PASS_WITH_REVIEW.
- Audit run 50154198949; artifact 17161958111; ZIP SHA-256 43ac28247284e813f4caa264f4d4f6ed0c85f613b1ca6e2c2b4c6ad67c150154.
- Frozen features: 5-session mean of latest available SKEW close and 5-session absolute change. Daily close available next XNYS session open.
- Matched training 2008-01-02–2018-09-28 (2,706 observations); holdout 2019-01-02–2026-09-18 (1,939 observations). Same price-only baseline, same dates, same targets; StandardScaler training only; L2 logistic C=1; fixed top-decile alert budget.
- Full holdout 5%/20-session: price-only Brier 0.13240, AUC 0.65755, precision 28.35%, recall 18.21%, FPR 8.49%; price+SKEW Brier 0.13245, AUC 0.64103, precision 27.84%, recall 17.88%, FPR 8.55%.
- Full holdout 8%/60-session: price-only Brier 0.14782, AUC 0.62055, precision 24.23%, recall 13.95%, FPR 9.18%; price+SKEW Brier 0.15392, AUC 0.54512, precision 18.56%, recall 10.68%, FPR 9.86%.
- Both targets and all subperiod/month-end diagnostics worsened; 8% target materially worsened. No portfolio backtest.
- Important methodology caveat: CBOE's 2025 consultation results stated that SKEW methodology modification was appropriate and further work would follow. Its Oct 5, 2026 second consultation proposed a new method and restatement from 2013-01-22. No final implementation/effective-date notice was found in official sources checked as of 2026-12-17. Future restatement may create a structural break. Official docs: https://cdn.cboe.com/resources/release_notes/2025/Consultation-Results-Regarding-Proposed-Changes-to-the-Cboe-SKEW-Index-SKEW-.pdf and https://cdn.cboe.com/resources/release_notes/2026/Consultation-Regarding-Proposed-Changes-to-the-Cboe-SKEW-Index-Part-2.pdf.
- Screen run 50154712844; artifact 17162529230; ZIP SHA-256 eac5760212f63491a4b14d497fe447036495ef882997cf86e9429fd6a2bccfa6.
- Reports: research/CBOE_SKEW_DATA_READINESS_2026-12-17.md (commit 2a6d36dcf83f39a3b4d2e99535ce065ba9d79d74); research/CBOE_SKEW_SCREEN_RESULTS_2026-12-17.md (commit 5f7b41787d8244fd85e710994e4780cee2a89f7c); preregistration research/CBOE_SKEW_SCREEN_SPEC_2026-12-17.md.
- Scripts/workflows: research/cboe_skew_retrieve_audit.py; research/cboe_skew_incremental_screen.py; .github/workflows/cboe-skew-audit.yml; .github/workflows/cboe-skew-incremental-screen.yml.
- Decision: **NOT PROMOTED / close this feature definition.** No thresholds or feature sweeps, no portfolio backtest. Leading Candidates A and B remain frozen.


## 2026-12-17 — CBOE VVIX incremental screen completed: NOT PROMOTED

- Official CBOE VVIX history file: 5,169 rows, 2006-03-06–2026-12-16. Original source SHA-256 7ad47959e57548c4f1241c16b8c954df3da35dbf2b5aada061626e86f359d011; normalized CSV SHA-256 5c39fca761cf4f525247b91f388e82d66714b100c5a1d16c1fb69195348bb67a.
- Post-2007: 5,019 rows, 2007-01-03–2026-12-16. Two isolated missing XNYS sessions: 2010-11-11 and 2013-05-13. Raw source unchanged; last published close carried forward for one session only in as-of panel, with stale flag. Audit status PASS_WITH_REVIEW.
- Data audit run 50155429680; artifact 17161559328; ZIP SHA-256 e405c821403486017c27187816db399101f2ce282073940af3ba15d1930a35b4.
- Frozen features: five-session mean of latest available VVIX close and five-session absolute change. Daily close available next XNYS session open.
- Matched training 2008-01-02–2018-09-28 (2,706 observations); holdout 2019-01-02–2026-09-18 (1,939 observations). Same price-only baseline, same rows/targets; StandardScaler training only; L2 logistic C=1; fixed top-decile alert budget.
- Full holdout 5%/20-session: price-only Brier 0.13240, AUC 0.65755, precision 28.35%, recall 18.21%, FPR 8.49%; price+VVIX Brier 0.13274, AUC 0.65934, precision 26.29%, recall 16.89%, FPR 8.74%.
- Full holdout 8%/60-session: price-only Brier 0.14782, AUC 0.62055, precision 24.23%, recall 13.95%, FPR 9.18%; price+VVIX Brier 0.14875, AUC 0.59705, precision 19.59%, recall 11.28%, FPR 9.74%.
- 5% target shows a negligible AUC lift offset by worse Brier and top-decile precision/recall; 8% target deteriorates on every principal metric. Subperiod diagnostics are not robust.
- Screen run 50155677780; artifact 17164105195; ZIP SHA-256 0301188ca1c85ad4567378e8a5a7b378c889b4b6452f62583883b5c30778501e.
- Reports: research/CBOE_VVIX_DATA_READINESS_2026-12-17.md (commit 39d62d9567720f7210d80de9094788bcba120b6d); research/CBOE_VVIX_SCREEN_RESULTS_2026-12-17.md (commit 17bbdb8dcbfe4d0e0844318f569b0519d4f665d0); preregistration research/CBOE_VVIX_SCREEN_SPEC_2026-12-17.md.
- Scripts/workflows: research/cboe_vvix_retrieve_audit.py; research/cboe_vvix_incremental_screen.py; .github/workflows/cboe-vvix-audit.yml; .github/workflows/cboe-vvix-incremental-screen.yml.
- Decision: **NOT PROMOTED / close this feature definition.** No alternative windows or VVIX/VIX ratios tested; no portfolio backtest. Leading Candidates A and B remain frozen.


## 2026-12-17 — VIX-implied minus realized-variance screen completed: NOT PROMOTED

- Official CBOE VIX history retrieved: 9,339 rows, 1990-01-02–2026-12-16; source SHA-256 402538483cd50855371517550f0af31fdc036a1ee2659d251b4fbe5bc20ece35. The file contains 34 non-XNYS dates (mostly U.S. market holidays); these were preserved in raw history but excluded from the SPY-aligned panel.
- Post-2007 CBOE history has 5,021 XNYS sessions, 2007-01-03–2026-12-16, with no missing XNYS dates. XNYS-only model CSV SHA-256 60a26903e3a6a8a523d1323c05df862f041c0dba1d413ca35c1d7084edb3ac65.
- Data audit run 50156795416; artifact 17163648041; ZIP SHA-256 d9537de3f5a66bb085f9430f58de888a0c5db77bfee0313cafdf686854551633.
- FRED VIXCLS cross-check was attempted but timed out at the public FRED host; no FRED values used. CBOE remains the primary source.
- Frozen features: VIX-implied annualized variance (VIX/100)^2 minus 21-session annualized SPY realized variance (rolling sample variance of adjusted-close log returns * 252); five-session mean and five-session absolute change. Both features shifted to next XNYS session.
- Matched training 2008-01-02–2018-09-28 (2,706 observations); holdout 2019-01-02–2026-09-18 (1,939 observations). Same price-only baseline and rows; StandardScaler training only; L2 logistic C=1; fixed top-decile alert budget.
- Full holdout 5%/20-session: price-only Brier 0.13240, AUC 0.65755, precision 28.35%, recall 18.21%, FPR 8.49%; price+VRP Brier 0.13183, AUC 0.65802, precision 26.29%, recall 16.89%, FPR 8.74%.
- Full holdout 8%/60-session: price-only Brier 0.14782, AUC 0.62055, precision 24.23%, recall 13.95%, FPR 9.18%; price+VRP Brier 0.15338, AUC 0.63913, precision 19.59%, recall 11.28%, FPR 9.74%.
- The 5% target shows negligible Brier/AUC improvement offset by worse top-decile performance. The 8% target's AUC improves but Brier and top-decile metrics worsen materially. Not robust; no portfolio backtest.
- Screen run 50157056846; artifact 17164720612; ZIP SHA-256 4653fc1c1a00c0eff4bcf09dba0ed231f0274dec259769e43e5f1d6ce54b108e.
- Reports: research/CBOE_VIX_VRP_DATA_READINESS_2026-12-17.md (commit 8abbdd7e5ad7a24e3398b41d336335c5448346f8); research/CBOE_VIX_VRP_SCREEN_RESULTS_2026-12-17.md (commit d3cb9b77a4875f6f1ad460e6a8dddc32deeb62d2); preregistration research/CBOE_VIX_REALIZED_VARIANCE_SCREEN_SPEC_2026-12-17.md.
- Scripts/workflows: research/cboe_vix_retrieve_audit.py; research/cboe_vix_fred_crosscheck.py; research/cboe_vix_vrp_incremental_screen.py; .github/workflows/cboe-vix-audit.yml; .github/workflows/cboe-vix-fred-crosscheck.yml; .github/workflows/cboe-vix-vrp-incremental-screen.yml.
- Decision: **NOT PROMOTED / close this feature definition.** Do not tune alternative realized-volatility windows or VRP thresholds; no portfolio backtest. Leading Candidates A and B remain frozen.


## 2026-12-17 — NYSE advance/decline and new-high/new-low breadth: DATA-BLOCKED

- A daily NYSE breadth challenger (A/D line, new-high/new-low measures) was considered because it directly addresses breadth divergence.
- Free Unicorn archive states historical data are available only through 2020-02-10 and that updates stopped because upstream data sources ceased providing the data or accepting server-side requests. Its own documentation warns that vendors disagree on advancing/declining definitions, issue universes, and unchanged thresholds; 52-week highs/lows began only 2005-11-27; volume history has a scale break from 2002-06-21.
- McClellan Financial and Pinnacle Data provide historical breadth archives only as paid products. No paid data authorized.
- A partial pre-2020 test would not cover the required 2023+ holdout and cannot be repaired with current snapshots. No model test run.
- Assessment: research/NYSE_BREADTH_DATA_AVAILABILITY_2026-12-17.md (commit 1d74a0).
- Status: **DATA-BLOCKED / NOT TESTED**. Reopen only with a complete consistent historical export or explicit paid-data authorization. Leading Candidates A and B remain frozen.


## 2026-12-17 — NY Fed ACM 10-year term premium screen completed: NOT PROMOTED

- Official NY Fed ACM workbook downloaded. Workbook SHA-256 726f633a54664b4aa4e46961420ff209c69d4a0cadda68fa174ac735cb3f6464; normalized ACM Daily CSV SHA-256 61d03722eebd5af018d681c207ef8022e63b951f57d36906864da93410182b27. 16,341 daily rows, 1961-06-14–2026-12-16; ACMTP10 range -1.6658 to +5.2802 percentage points.
- Post-2007: 4,994 source rows, 2007-01-02–2026-12-16. Treasury-data calendar differs from XNYS: 38 XNYS sessions have no same-day ACM observation and 11 ACM source dates fall outside XNYS. Preserve all source rows; map each source observation to the next XNYS open; if multiple source dates map to one XNYS session, use the latest source date; carry forward last estimate on XNYS sessions with no new observation, stale flag retained. Max as-of age four calendar days.
- Data audit run 50158018132; artifact 17164563426; ZIP SHA-256 ec210d2ac4cab430e850e91ee5a75317cc1354406ee9299f6b40de741e6eb1db.
- Frozen features: five-session mean of latest available ACMTP10 and 21-session change. Training 2008-01-02–2018-09-28 (2,706 obs); holdout 2019-01-02–2026-09-18 (1,939 obs). Matched price-only comparator; StandardScaler training only; L2 logistic C=1; fixed top-decile alert budget.
- Full holdout 5%/20-session: price-only Brier 0.13240, AUC 0.65755, precision 28.35%, recall 18.21%, FPR 8.49%; price+ACM Brier 0.13607, AUC 0.56868, precision 32.47%, recall 20.86%, FPR 8.00%. Top-decile alert set improved but overall AUC/Brier deteriorated sharply.
- Full holdout 8%/60-session: price-only Brier 0.14782, AUC 0.62055, precision 24.23%, recall 13.95%, FPR 9.18%; price+ACM Brier 0.14863, AUC 0.59356, precision 24.74%, recall 14.24%, FPR 9.11%. Negligible top-decile improvement with worse overall metrics.
- Stability diagnostics inconsistent; 5% AUC worsens in month-end, 2019-2022 and 2023+; 8% 2023+ AUC improves but month-end and 2019-2022 worsen. No portfolio test.
- Critical caveat: ACMTP10 is a model estimate and the workbook is a current historical snapshot, not a point-in-time vintage archive. The NY Fed says these are not official estimates of the Bank, its President, the Federal Reserve System, or the FOMC.
- Screen run 50158387648; artifact 17163054859; ZIP SHA-256 cfd32441d51a6428186502548e76824134eb883efeb0c1fcc7c8d341ca85182e.
- Reports: research/ACM_TERM_PREMIUM_DATA_READINESS_2026-12-17.md (commit d657d5e46bf884f65c1f65b71327ddb43d0b48ef); research/ACM_TERM_PREMIUM_SCREEN_RESULTS_2026-12-17.md (commit 26dcf206b3c756729c9b64876a712136d0e07163); preregistration research/ACM_TERM_PREMIUM_SCREEN_SPEC_2026-12-17.md.
- Scripts/workflows: research/acm_term_premium_retrieve_audit.py; research/acm_term_premium_incremental_screen.py; .github/workflows/acm-term-premium-audit.yml; .github/workflows/acm-term-premium-incremental-screen.yml.
- Decision: **NOT PROMOTED / close this feature definition.** No maturity or threshold sweeps; no portfolio backtest. Leading Candidates A and B remain frozen.


## 2026-12-17 — CBOE SKEW incremental screen completed: NOT PROMOTED

- Official CBOE SKEW history retrieved: 9,292 observations, 1990-01-02 through 2026-12-16; normalized CSV SHA-256 a918b97b1786f7416c23351a71b98fa424d2ae30f4d127265e9b8a32d5cd059e.
- Five isolated post-2007 single-session omissions (2011-02-09, 2017-09-14, 2018-12-03, 2019-07-05, 2024-11-29) are carried forward for one session only in the as-of panel with stale flags. Raw source unchanged. A 13-day gap in 2000 precedes model sample.
- CBOE closes available next XNYS session open. Source is current snapshot; no historical vintage archive.
- Frozen features: five-session trailing mean of available SKEW and five-session absolute change. No alternate windows or thresholds.
- Matched train 2008-01-02–2018-09-28 (2,706 rows); holdout 2019-01-02–2026-09-18 (1,939 rows). Same fixed price-only features, matched rows, scaler fit on train only, L2 logistic C=1.0, top-decile alert budget.
- 5%/20-session target: price-only Brier/AUC 0.13240/0.65755; price+SKEW 0.13245/0.64103. Precision/recall fall from 28.35%/18.21% to 27.84%/17.88%.
- 8%/60-session target: price-only Brier/AUC 0.14782/0.62055; price+SKEW 0.15392/0.54512. Precision/recall fall from 24.23%/13.95% to 18.56%/10.68%.
- Both targets worsen on Brier and AUC in all reported month-end, 2019-2022 and 2023+ stability samples.
- Report: research/CBOE_SKEW_SCREEN_RESULTS_2026-12-17.md (commit 3c9711543ac1597909076b33661dcaaf70750b76); preregistration research/CBOE_SKEW_SCREEN_SPEC_2026-12-17.md.
- Audit run 50154198949; artifact 17161958111. Screen run 50154712844; artifact 17162529230; ZIP SHA-256 eac5760212f63491a4b14d497fe447036495ef882997cf86e9429fd6a2bccfa6.
- Scripts/workflows: research/cboe_skew_retrieve_audit.py; research/cboe_skew_incremental_screen.py; .github/workflows/cboe-skew-audit.yml; .github/workflows/cboe-skew-incremental-screen.yml.
- Decision: **NOT PROMOTED / close feature definition**. No portfolio backtest; do not tune against holdout. Leading Candidates A and B unchanged.


## 2026-12-18 — Independent CFTC TFF source re-audit

- A separate retrieval of official TFF Futures Only dataset gpe5-46if independently confirmed the canonical screen input: 855 E-mini S&P 500 reports, 2010-07-27 through 2026-12-08; 855 unique dates; no null required position values, nonpositive OI, negative position counts, contract identity mismatches, or gaps longer than 8 calendar days.
- Independent audit run 50317691461; artifact 17235971045; ZIP SHA-256 17a03b1a5eede7897ac5a4c018100e41b34dc99919410a565e741e42adcea82b.
- This was a source-integrity cross-check only. It did not rerun or alter the already completed CFTC predictive screen. The original model input hash remains 16e345c42c7dc74f33e9cf97bf04ba784ad7ab00e4674bb5604891e7005715a0.
- Updated result report: research/CFTC_TFF_POSITIONING_SCREEN_RESULTS_2026-12-17.md (commit a66a88ebbddcc1c906d78aa75e3cb02a0586b985).


## 2026-12-18 — CBOE Equity put/call exploratory screen completed: NOT PROMOTED

- Official CBOE legacy Equity Volume and Put/Call Ratio CSV plus the existing audited daily-options JSON archive form a continuous 5,061-XNYS-session series, 2006-11-01–2026-12-15. No duplicate, missing or extra XNYS dates. Combined equity ratio CSV SHA-256 95dd869cf3fcddcecc3746a35cf63d5f298a5ac82a84e719d8b37c051ace3b70.
- The CBOE legacy source documents an equity-volume definition change effective 2012-06-11; all pre-break data excluded. Daily ratios are available at the next XNYS session open. Legacy and current API sources have no overlap date; CBOE disclaims guaranteed accuracy.
- Important disclosure: exploratory pilot, not preregistered before initial calculation. No feature/threshold tuning was performed; results are not confirmatory.
- Features: five-session mean of CBOE EQUITY PUT/CALL RATIO and five-session absolute change. Same price-only comparator, matched rows, scaler/training-only, L2 logistic C=1.0 and fixed top-decile alert budget.
- Training 2012-06-19–2018-09-28 (1,581 rows); holdout 2019-01-02–2026-09-18 (1,939 rows).
- 5%/20-session target: price-only Brier/AUC 0.13949/0.49893; price+equity-PCR 0.13884/0.50329. Full holdout top-decile precision/recall improve 16.49%/10.60% to 21.13%/13.58%, but absolute AUC remains near random; month-end and 2023+ stability diagnostics worsen.
- 8%/60-session target: price-only Brier/AUC 0.15453/0.50184; price+equity-PCR 0.16392/0.40943. Precision/recall fall 22.68%/13.06% to 6.19%/3.56%, FPR rises 9.36% to 11.36%.
- Decision: **NOT PROMOTED / close this exploratory feature definition**. No portfolio backtest; no tuning against holdout; Leading Candidates A and B unchanged.
- Spec: research/CBOE_EQUITY_PUT_CALL_EXPLORATORY_SPEC_2026-12-18.md; data readiness: research/CBOE_EQUITY_PUT_CALL_DATA_READINESS_2026-12-18.md; results: research/CBOE_EQUITY_PUT_CALL_SCREEN_RESULTS_2026-12-18.md.
- Audit run 50318501328; artifact 17234334805; ZIP SHA-256 bb232c391e6d4b0b3083280697622ca52b761242460c07afd1784eabdc6af5eb. Screen run 50318569586; artifact 17235866927; ZIP SHA-256 4c673fb6d272d4df1eb8a46de1835bf417d6b1009a05f6a5f63661e4b4cd0b4a.
- Scripts/workflows: research/cboe_equity_put_call_retrieve_audit.py; research/cboe_equity_put_call_incremental_screen.py; .github/workflows/cboe-equity-put-call-audit.yml; .github/workflows/cboe-equity-put-call-incremental-screen.yml.


## 2026-12-18 — Consolidated challenger research synthesis

- Created research/CHALLENGER_RESEARCH_SYNTHESIS_2026-12-18.md (commit 82acc35009fa58cb823145855979859f03ed3970) to consolidate the recent completed predictive-warning screens and selected portfolio-variant results.
- No new indicator or overlay has demonstrated robust incremental value sufficient to justify a portfolio test against Leading Candidate A. The synthesis separates predictive-screen metrics from actual portfolio performance and records the main failure modes.
- Completed negative/mixed challengers include AAII, CFTC TFF, CBOE index/equity put-call, CBOE SKEW, VVIX, VIX-implied minus realized variance, ACM term premium, cross-asset risk appetite, SPY downside-volume distribution, Treasury yield curve, and RF2 recovery-failure variants.
- Data-blocked without a complete free point-in-time history: NYSE breadth, NAAIM full history, FINRA margin-debt vintages, LEI/OECD CLI vintages, and broad point-in-time earnings revisions.
- No rejected feature is to be tuned on its existing holdout. Leading Candidates A and B remain frozen and unchanged.
