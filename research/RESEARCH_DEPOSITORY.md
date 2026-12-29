# Research Depository — Active Leading Candidate A

**Current canonical status:** 2026-12-07. This file supersedes the older SPY/XLU/BIL rotation depository as the active project index. The older depository is preserved in the ChatGPT Library as `RESEARCH_DEPOSITORY_ARCHIVE_2026-12-06.md`.

## Read these first

1. `PROJECT_SOURCE_OF_TRUTH.md` — active objective, exact frozen Leading Candidate A, exclusions, process rules.
2. `PROJECT_HANDOFF_PROMPT_2026-12-07.md` — self-contained new-chat handoff.
3. `DATA_WORKAROUND_REGISTER.md` — known data sources, successful workarounds, solved inconsistencies, and artifact identifiers.
4. `CONTINUITY_LOG.md` — dated changes and next-step pointer.
5. `BACKTEST_PROTOCOL.md` — current comparison and execution requirements.
6. `MODEL_REGISTRY_AND_PRESERVATION_RULE.md` — active model and archived naming distinctions.

## Active model

At completed month-end, calculate SPY adjusted close / XLU adjusted close and compare with the ratio 10 completed months earlier. If higher, allocate 100% SPY. If equal or lower, allocate 75% IEF / 25% XLP. Execute at the next common trading-session open. Use 5 bps per traded side and $100,000 standard starting capital for comparable tests.

The original objective remains measured risk reduction, restoration of risk when warranted, trading-cost awareness, and potential outperformance versus buy-and-hold. All user-directed research must be applied to unchanged Leading Candidate A. No unrequested indicators or broad side-test matrices.

## Archived work

GDELT/ChatGPT Sentiment Indicator is ARCHIVED at the user's instruction because it was lagging rather than leading. Do not continue it or poll its workflows. CNN Fear & Greed is a completed diagnostic with no adoption. Older staged timing, SPY/BIL, SPY/IEF, SPY/XLU/BIL A-E, breadth, Tides/Cabot, VIX, and rate-regime work are preserved as historical research, not current baselines.

## Permanent repository structure

The GitHub fork `https://github.com/kschuyler64-web/sp500-data` stores versioned model specifications, scripts, manifests, workflows, and artifact identifiers. The ChatGPT Library stores canonical project docs and raw/shared inputs/output packages. Update both at every substantive session. Do not rely on chat history or model memory as the sole record.

## Core evidence rule

Separate reported results from reproduced calculations and verified input data. Do not claim a workflow run is a completed backtest unless the artifact proves it. Preserve raw data, hashes, corporate-action exceptions, code commit, execution schedule, costs, and benchmark alignment. Preserve old work; mark it ARCHIVED or SUPERSEDED rather than deleting it.


## 2026-12-08 indicator investigation — first theory

- **Theory 1: short-term SPY/XLU relative-momentum deterioration.** Initial event study completed; provisionally retain as a candidate exit-warning feature only, not as a standalone allocation or reentry signal. No overlay backtest and no model change.
- Report: `research/SHORT_TERM_RELATIVE_MOMENTUM_EVENT_STUDY_2026-12-08.md`.
- Reproducible script: `research/short_term_relative_momentum_event_study.py`.
- Event data: `research/short_term_relative_momentum_events_2026-12-08.csv`; metrics: `research/short_term_relative_momentum_metrics_2026-12-08.csv`.
- User must decide whether to retain this theory before Theory 2 begins. See latest continuity log entry.


## 2026-12-08 Theory 1 — short-term relative-momentum exit overlay (final initial portfolio test)

- **Status: EXCLUDED in the tested form.** The initial event study suggested provisional exit-warning value, but the subsequent matched historical portfolio test showed substantial opportunity cost under the agreed no-reentry latch rule.
- Test: negative one-month SPY/XLU adjusted-close ratio return at completed month-end exits risk-on Candidate A to 75% IEF / 25% XLP at next common XNYS open. Remain defensive until Candidate A itself signals defensive; later Candidate A risk-on signal reenters. Overlay cannot reenter.
- Matched sample 2007-01-03–2026-12-03, 5,012 sessions, $100k start, 5 bps/traded side. Control reproduced exactly: $886,913.76. Overlay: $370,002.36; CAGR 6.79% vs 11.58%; max DD -17.12% vs -17.31%; vol 8.20% vs 12.28%; Sharpe 0.844 vs 0.955. Overlay fired 13 times, latched for 100 monthly decisions, defensive sessions 4,233 vs 1,880.
- Decision: no strategy change; exclude this trigger/latch implementation. No parameter variants or reentry tests authorized.
- Report: research/SHORT_TERM_RELATIVE_MOMENTUM_EXIT_OVERLAY_REPORT_2026-12-08.md. Script: research/short_term_relative_momentum_exit_overlay.py. Run 48103612368; artifact 16188195515; SHA-256 30022de26c91ffe773aaf1eed9afa71f82be8cc8d12c7042aaf32fe0b8e3bb3e.
- Full artifact and report are stored in Library under /Investment_Research/.
- Next candidate: Theory 2, market-breadth deterioration, only after user confirms proceeding.


## 2026-12-08 Theory 2 — point-in-time 200-day breadth exit overlay

- **Status: EXCLUDED in tested form.** Candidate A unchanged. Theory 1 is also archived as excluded; neither is active.
- Rebuilt point-in-time breadth from current canonical releases (not the older Dec 5 snapshot): prices SHA-256 2804dfd6cc14ff0c2f0213882b25a6a03237cdc7b51c188daffafbae9cf1c01d; membership SHA-256 bcf51260bc24cba1be9fe436ee86f10867587bdb69ce251f3060d63db64354aa; output breadth SHA-256 fb451988f0b1784f2ff5f1741d31c02903ec600b8fe2f8cd930fda7af5930d1e.
- Quality: 5,012 sessions 2007-01-03–2026-12-03; point-in-time membership; min 50d coverage 98.80%, 200d 98.41%; both flags pass all test sessions. Volume coverage passes only 84.14%; volume signals excluded.
- Event study: 14 exit events/124 controls; 200d breadth level AUC 0.671, p=.018. Below 50% above 200d before 5/14 exits vs 10/124 controls; precision 33.3%, recall 35.7%, FPR 8.1%, unadjusted Fisher p=.00857. Four-week changes and 50d level weak; washout/rebound weak. Multiple-comparison caveat.
- Portfolio overlay: prior completed month-end % above 200d <50%, exit-only, latch until Candidate A defensive, next XNYS open, 5 bps/side, $100k. Baseline $886,913.76; overlay $416,527.90. CAGR 11.58% vs 7.43%; max DD identical -17.31%; volatility 12.28% vs 10.12%; Sharpe .955 vs .760; defensive sessions 1,880 vs 3,041. Overlay reduced wealth by $470,385.86 (53.04%) with no max-DD benefit. Exclude; no threshold sweeps or reentry variants.
- Report: research/BREADTH_200D_EXIT_OVERLAY_REPORT_2026-12-08.md. Script: research/breadth_200d_exit_overlay.py. Workflow run 48106082874; artifact 16189120206; ZIP SHA-256 06d8c94e6759b1b06dbd16338fcc7e4c26b2b0e4d6a1b5057a5c31b7fc77daf9.
- Next theory: volatility expansion. Use predeclared 3-week weekly VIX increase >25% only if weekly VIX close >=18; diagnostics include 20-week SMA expansion and acute spike (>=30 within prior 8 weeks or >=50% above 20-week SMA). Cross-check CBOE with FRED VIXCLS.


## 2026-12-08 Theory 3 — weekly VIX expansion exit overlay

- **Status: EXCLUDED in tested form.** Candidate A unchanged.
- CBOE VIX daily primary and FRED VIXCLS secondary matched exactly over 9,332 observations (max absolute difference 0.0); no missing CBOE VIX on 5,012 XNYS sessions 2007-01-03–2026-12-03. 34 CBOE dates after warmup not present in SPY session calendar were excluded from weekly bars.
- Primary trigger: weekly VIX 3-week change >25% with weekly close >=18. Exit-only; latch until Candidate A defensive.
- Event study: VIX close AUC .510, p=.455; 3-week change AUC .470, p=.644; percent above 20w SMA AUC .590, p=.136. Primary trigger before 2/14 exits vs13/124 controls, precision13.3%, recall14.3%, FPR10.5%, p=.467. Acute spike 4/14 vs20/124 controls, p=.207. No compelling signal.
- Portfolio: control $886,913.76; overlay $429,659.47; CAGR 11.58% vs7.59%; max DD identical -17.31%; vol 12.28% vs10.27%; Sharpe .955 vs.766; 3,018 defensive sessions vs1,880. Reduced ending wealth $457,254 (51.56%) with no max-DD benefit. Exclude; no tuning.
- Report: research/VIX_EXPANSION_EXIT_OVERLAY_REPORT_2026-12-08.md. Script: research/volatility_expansion_exit_overlay.py. Successful run 48108330552; artifact 16189036801; SHA-256 631a0f7cbe9641fe5b88c213b266097fcb4fd21f715bb8f882a17a6ccf1a517a.
- Next: relative-strength slope via RSP/SPY adjusted-close ratio, 20- and 60-session changes; event study only, compare with breadth descriptively. No preexisting threshold/trading rule; don't invent one.


## 2026-12-08 Theory 4 — RSP/SPY relative-strength slope event study

- **Status: EXCLUDED as an automatic exit/reentry signal.** Candidate A unchanged; no portfolio overlay run.
- Definition: RSP adjusted-close / SPY adjusted-close ratio; 20- and 60-XNYS-session percentage changes; features at prior completed month-end before each Candidate A transition.
- 14 exits/124 controls, 15 entries/75 controls. 20d exit AUC .537 p=.325; 60d exit AUC .516 p=.426. Persistent deterioration 8/14 exits vs42/124 controls (precision16%, recall57%, FPR34%, Fisher p=.0793). Persistent improvement and stabilization were weak. Seven comparisons; none meet Bonferroni .00714.
- Moderate overlap with breadth: 20d ratio vs50d breadth rho .344; 60d vs200d rho .287. Not clearly independent.
- Report: research/RSP_SPY_RELATIVE_STRENGTH_SLOPE_EVENT_STUDY_2026-12-08.md. Script: research/relative_strength_slope_event_study.py. Run 48109432941; artifact 16190955065; SHA-256 c1c322e56a49d57d2eff50ea6d88bdac54f957a8a78cdace7bead726f5f83abe.
- Next: weekly SPY 14-period RSI persistence/rollover. Previously discussed exploratory patterns: >65 for 3 weeks then 2 consecutive declines; reaches65 then falls >=10 points from preceding 8-week high; >60 for 3 weeks then crosses below50. Reentry diagnostic: crosses above40 from below and rising. Event study first; no threshold mining.


## 2026-12-08 Theory 5 — weekly SPY RSI persistence/rollover event study

- **Status: EXCLUDED as an automatic exit/reentry signal.** Candidate A unchanged; no portfolio overlay.
- 14-week Wilder RSI on weekly SPY adjusted close, actual last SPY session of week; features measured at prior completed month-end M-1.
- Same event sample 14 exits/124 controls, 15 entries/75 controls. RSI level exit AUC .416/p=.849; RSI 2-week change exit AUC .577/p=.827. Pattern A 0/14 exits vs7/124 controls; Pattern B 2/14 vs24/124 controls (precision7.7%, recall14.3%, FPR19.35%, p=.787); Pattern C 0/14 vs0/124; reentry cross above40 1/15 vs5/75. None useful.
- Eight comparisons; no result meets Bonferroni .00625. Exclude; no threshold tuning. Older daily RSI+A/D arm not part of this test.
- Report research/WEEKLY_SPY_RSI_PERSISTENCE_ROLLOVER_EVENT_STUDY_2026-12-08.md. Script research/weekly_rsi_persistence_rollover_event_study.py. Run 48110235642; artifact 16188533702; SHA-256 565ef147cd176718fc577bd44bc46195c9fda0459638fd4eb12421eb24d59388.
- Next: weekly SPY MACD histogram zero-cross study; use actual last SPY session of week; histogram = MACD line minus signal line; bearish cross >=0 to <0, bullish <=0 to >0. 12,26,9 was a prior backtester default, not a user-approved rule; label clearly.


## 2026-12-08 Theory 6 — weekly SPY MACD histogram event study

- **Status: EXCLUDED as an automatic exit/reentry signal.** Candidate A unchanged; no portfolio overlay.
- Weekly SPY adjusted close; EMA12-EMA26 MACD line, EMA9 signal line, histogram line-signal. 12,26,9 is prior backtester default/reference, not explicit user-approved rule. Weekly bars use actual last SPY session of week; features at prior completed month-end M-1.
- Same 14 exits/124 controls, 15 entries/75 controls. Histogram level exit AUC .584 p=.154; histogram 2-week change exit AUC .468 p=.655. Bearish zero-cross before 0/14 exits vs5/124 controls; bullish zero-cross before 1/15 entries vs2/75 controls. Histogram below zero 8/14 exits vs51/124 controls, but FPR41.1%, p=.194.
- Eight comparisons; no result meets Bonferroni .00625. Exclude; no parameter or threshold variants.
- Report research/WEEKLY_SPY_MACD_HISTOGRAM_EVENT_STUDY_2026-12-08.md. Script research/weekly_macd_histogram_event_study.py. Run 48110827617; artifact 16191420223; SHA-256 512cbeee3a457890bcb053bf1d65e7949a94eeef2e7949be6b0a91afc2131ea9.
- The currently pre-agreed six-theory sequence is complete. Wait for user direction before adding more theories.



## 2026-12-08 — CNN Extreme Greed 10% BIL overlay test

- Report: research/CNN_EXTREME_GREED_10PCT_BIL_OVERLAY_FOUR_CANDIDATES_REPORT_2026-12-08.md.
- Script: research/cnn_extreme_greed_bil_overlay_four_candidates.py.
- Workflow: .github/workflows/cnn-extreme-greed-bil-overlay.yml.
- Inputs: CNN Fear & Greed daily CSV; canonical SPY/XLU/QQQ/IEF/XLP Parquet; preserved BIL daily OHLC slice and official SSGA distribution slice in data/research_inputs/.
- Run 48116845176; artifact 16193343180; ZIP SHA-256 5f946977f841e4f10d0dccb7280fb6ca49b9588a0f56090f934a072fbc83f3fa.
- Status: completed; overlay excluded. Details and hashes in the report and DATA_WORKAROUND_REGISTER.md.




## 2026-12-16 — Treasury yield-curve screen completed and reviewed

- Successful run 49909156807; artifact ID 17048533772; artifact ZIP SHA-256 `368d988127259dbcb1e9aaf954d76b153d48b1b6178b9144c344c842a81ac2de`.
- Report: `research/TREASURY_YIELD_CURVE_SCREEN_RESULTS_2026-12-16.md` (commit f3e033eedbdfcc0f808ee72d804124d52f02ccdf).
- Primary 10Y-3M model not promoted: adding the curve feature bundle worsened Brier and AUC for both the 5%/20-session and 8%/60-session targets.
- 10Y-2Y combined model showed a promising improvement for 8%/60 sessions: full-holdout Brier 0.14782 -> 0.14376, AUC 0.62055 -> 0.65369, top-decile event rate 24.23% -> 32.47%; improvements also appeared in 2019-2022, 2023+, and month-end diagnostics. Short-horizon evidence was mixed.
- Critical audit: 10Y-2Y inversion, recent-inversion, and steepening flags were all zero throughout the 2008-2018 training sample; their fitted coefficients were zero. Thus the promising 10Y-2Y result is from continuous spread level/change features, not learned inversion/re-steepening effects. The actual inversion hypothesis remains unvalidated.
- Disposition: no portfolio overlay, no promotion, and no Candidate A/B changes. Retain continuous 10Y-2Y as exploratory follow-up; a valid inversion test needs training data containing prior inversion episodes (e.g. pre-2007 price history).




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

## 2026-12-29 — Event-centered money-flow screen for Settled Candidates A/B

- Created research/money_flow_event_study/ and workflow .github/workflows/settled-ab-event-centered-money-flow.yml; the extraction and matched-control workflow completed successfully (run 52566553181; artifact 18163189685).
- Canonicalized 132 unique signals: 36 early-entry triggers, 27 reversals, 21 monthly defensive transitions, 22 monthly risk-on transitions, 9 monthly overrides, 9 QQQ leadership entries, and 8 QQQ leadership exits. Common A/B SPY events counted once; Candidate B QQQ events retained separately.
- Extracted D-20 through D-1 trajectories and D-20/D-10/D-5/D-3/D-1/D snapshots using OHLCV and point-in-time membership. Daily panel covers 8,072 dates from 1990-01-02 through 2026-12-28; SPY history begins 1995-01-03. Median represented constituent count is 479, with no imputation.
- Matched 5 non-event controls per event (660 control observations), excluding ±20 sessions around all signal dates; matching uses five-year block and SPY 200-day trend regime where possible, then nearest 20-session realized volatility and return.
- Preliminary isolated screens: early-entry events show strongest separation in 5-session change of constituent 10-day net-volume share (AUC 0.890), SPY MFI(14) change (0.829), CMF(20) change (0.817), and OBV slope change (0.804). Reversal exits have weak separation overall (best constituent up/down-volume ratio change AUC 0.698); monthly defensive events are near chance (best 0.546), monthly risk-on modest (best 0.620). QQQ leadership switches show promising relative QQQ/SPY CMF/MFI separation (AUC ~0.84), but only 8–9 events and potential overlap with Candidate B's existing RSI leadership rule.
- Fixed-threshold pair screen: constituent net-volume share + SPY MFI confirms 55.6% of early-entry events versus 32.2% matched controls; net-volume + CMF confirms 55.6% versus 33.9%. No pair improves reversal-exit or monthly-defensive confirmation rates. QQQ-relative CMF + MFI confirms 88.9%/87.5% of QQQ leadership entries/exits versus 37.8%/35.0% controls, still exploratory and not yet shown incremental to RSI.
- Implementation correction: normalized 20-session A/D-line slope equals CMF(20) under the current formula and is not an independent feature. Next pass will test genuine A/D divergence instead.
- Preliminary results are in research/money_flow_event_study/PRELIMINARY_EVENT_CENTERED_MONEY_FLOW_SCREEN_2026-12-29.md. No portfolio-level benefit has been demonstrated; no candidate rule or allocation changed.
- Next: expand breadth to all advancing/declining volume and count variants; test genuine OBV/A-D divergence; improve event-state matching to isolate incremental value beyond Candidate A's rebound/volatility and reversal conditions; condition QQQ flow tests on Candidate B's existing monthly RSI spread; then decide whether a narrow portfolio challenger is warranted.

## 2026-12-29 — Corrected D-1 money-flow screen and persistence study

- **Timing audit correction:** the first matched-control/AUC/pair script selected D rather than D-1. Those first metrics were invalidated and the preliminary file now points to the corrected report. Event trajectory extraction D-20..D-1 was correctly anchored.
- Corrected workflow completed successfully: run 52569809873; artifact 18165282040. All event predictors now use strictly prior session D-1.
- Corrected canonical event set: 132 event-type observations across 121 distinct signal dates; 36 early-entry triggers, 27 reversals, 21 monthly defensive, 22 monthly risk-on, 9 monthly overrides (coincident with 9 monthly risk-on dates), 9 QQQ leadership entries, 8 QQQ leadership exits.
- State-matched controls: early entry 36/180, reversal 27/135, monthly defensive 21/81, monthly risk-on 20/84 (2 events lacked enough eligible controls), QQQ entry 9/35, QQQ exit 8/34. Entry controls are same defensive/armed state and same volatility-gate status, matched by rebound/volatility/return. Exit controls are active early-entry days matched by drawdown from actual fill, entry age, volatility, and return. Monthly controls match prior regime and ratio momentum; QQQ controls additionally match prior RSI leadership state and RSI spread.
- Corrected isolated AUC screen: early-entry top breadth features are 5-day up-volume share (0.832), net-advancer share (0.826), up/down-volume ratio (0.819), and net-volume share (0.819). Reversal exits remain weak (best SPY CMF 0.682). Monthly defensive remains weak (best 0.608); monthly risk-on has moderate relative-flow signals (QQQ-minus-SPY MFI 5-day change 0.722). QQQ leadership entries/exits show strong relative-flow separation (CMF/MFI AUCs about 0.86–0.97), but only 8–9 events.
- Fixed D-1 pair screen: early-entry net-volume share + SPY CMF confirmed 52.8% of events vs 21.7% controls; net-volume + MFI 41.7% vs 16.1%. Reversal and monthly-defensive pairs were less common than controls. QQQ-relative CMF + MFI confirmed 88.9%/87.5% of QQQ entries/exits vs 30.6%/16.7% controls.
- Refined three-session persistence, active at D-1: early-entry up/down-volume 5-day percentile 72.2% vs 22.2% controls; up-volume share 63.9% vs 16.7%; net-volume share 63.9% vs 22.2%. QQQ leadership entry QQQ-relative CMF 100% vs 35%; QQQ leadership exit QQQ-relative MFI 100% vs 26.7%, CMF 87.5% vs 30.8%. Early-entry net-volume+MFI and net-volume+CMF pairs remain active at D-1 in 22.2% of events vs 10.0%/10.6% controls. Reversal and monthly-defensive pair persistence does not improve.
- Genuine 20/60-day OBV/A-D and constituent cumulative-flow divergences were tested; rare and not robust. A/D slope duplicate of CMF was excluded. TRIN historical series was not present in the repository and was not allowed to delay this study.
- Corrected full results are in research/money_flow_event_study/CORRECTED_EVENT_CENTERED_MONEY_FLOW_RESULTS_2026-12-29.md. No portfolio-level CAGR/Sharpe/drawdown benefit has been established; no Settled Candidate A/B rule or allocation changed.
- Next: run narrow portfolio challengers only for (a) constituent breadth + SPY CMF/MFI around Candidate A early entries, and (b) QQQ-relative CMF/MFI timing around Candidate B RSI leadership switches. Do not add money-flow exit vetoes or monthly defensive overlays without new evidence. Use frozen next-session execution and 5 bps per traded side; retain holdout/chronological validation.

## 2026-12-29 — S&P 500 constituent TRIN proxy and 60-session sensitivity

- Added an S&P 500 constituent TRIN proxy, calculated as (advancers / decliners) divided by (advancing volume / declining volume), with 5/10-session smoothing, changes, and trailing ranks. This is not NYSE-wide TRIN; it is derived from the existing point-in-time S&P 500 member OHLCV dataset.
- Corrected state-matched isolated results for TRIN: early-entry TRIN(10) AUC 0.718; reversal-exit TRIN(5-day change over 5 sessions) AUC 0.676 (56% event threshold hits vs 7% controls); monthly risk-on TRIN(5) AUC 0.688; QQQ leadership exit TRIN(5) AUC 0.906 and TRIN(5) 5-session change AUC 0.875 (n=8).
- Three-session persistence active at D-1: reversal TRIN(5) change5 40.7% of exits vs 11.1% controls, median latest-run lead five sessions. QQQ leadership exit TRIN(5) change5 87.5% vs 14.2% controls (n=8). Monthly defensive TRIN did not distinguish events from controls.
- TRIN level + SPY CMF pairs: early entry 30.6% vs 10.0%; monthly risk-on 40.0% vs 19.0%; reversal exit 18.5% vs 29.6% (no improvement). TRIN is a breadth composite of already-tested components, so treat it as a compact composite, not an independent data source.
- 60-session strict-control sensitivity retained 29/36 early entries (102 controls), 12/27 reversals (17 controls), and 7/8 QQQ exits (16 controls). First persistent conditions often began 45–60 sessions before the event, suggesting persistent backdrop rather than precise fresh trigger; use 20-session state-matched D-1 tests as primary.
- The latest rerun adds TRIN-change5 confirmation pairs with SPY CMF/MFI and QQQ-relative CMF/MFI, and extends TRIN-change lead-time analysis to 60 sessions. Await that run before finalizing these combinations.
- Corrected report updated at research/money_flow_event_study/CORRECTED_EVENT_CENTERED_MONEY_FLOW_RESULTS_2026-12-29.md. No Settled Candidate A/B rule or live allocation changed.


## 2026-12-29 — Event-centered money-flow testing and portfolio challengers completed

Completed the event-centered money-flow investigation requested for Settled Candidates A and B. No settled rules or allocations were changed.

- Final event ledger: 338 model-labelled rows, 121 distinct signal dates. Includes 36 shared early-entry executions, 27 reversals, 21 monthly defensive transitions, 22 monthly risk-on transitions, 10 Candidate B direct QQQ entries at monthly risk-on, 8 QQQ leadership entries and 7 QQQ leadership exits. Nine monthly override diagnostic records are retained.
- Final data snapshot: 6,190,187 OHLCV rows, 1,050 tickers, 1,806 point-in-time membership intervals, 8,072 constituent-breadth dates, median 479 constituent rows/date, 100% valid-return coverage among observed member rows.
- Tested 148 isolated feature variants, 78 state-matched confirmation-pair comparisons, 57 persistence/lead-time pair tests and 57 60-session pair tests. Features covered constituent volume breadth and cumulative net-volume flow, SPY CMF/MFI/OBV/A-D, QQQ-relative flow, 20/60-session divergences, ranks/changes, and the constituent-based TRIN proxy.
- Event-forward diagnostics found positive conditional spreads for some signals, notably A early-entry up/down volume, A reversal TRIN change, A monthly risk-on TRIN10/up-down+OBV, and B direct QQQ-entry TRIN/net-volume/relative-flow signals. These are event-study findings, not portfolio improvements.
- Full-period portfolio challengers were run from 2007-01-03 through 2026-12-28 (5,028 sessions), using adjusted open/close prices and 5 bps per traded side. Tested early-entry flow delay, TRIN early exit with and without TRIN re-entry, early monthly SPY/QQQ entries using TRIN, net-volume, OBV, and QQQ-relative CMF/MFI, plus limited combinations.
- No overlay delivered robust improvement in CAGR, Sharpe and drawdown together. Small CAGR gains came with lower Sharpe, worse drawdown or materially higher turnover; most challengers reduced CAGR. The TRIN early-exit and re-entry variants were particularly poor at portfolio level.
- Stop condition met: do not continue searching thresholds or combinations within this same money-flow indicator family. Reopen only for a genuinely new independent indicator/data source or materially different hypothesis.

Final report: research/money_flow_event_study/MONEY_FLOW_PORTFOLIO_CHALLENGER_RESULTS_2026-12-29.md  
Portfolio challenger script: research/money_flow_event_study/run_portfolio_challengers.py  
Final successful workflow: https://github.com/kschuyler64-web/sp500-data/actions/runs/52577815202  
Artifact ID: 18169277808 (full event data, feature panels, test outputs and daily challenger allocations; retained by GitHub for 90 days).

Baseline challenger-engine results are close to, but do not replace, the December 10 reported settled-candidate figures. The control register remains authoritative. All portfolio comparisons above are within the same recovered data/state engine.


Permanent result tables added:
- research/money_flow_event_study/MONEY_FLOW_PORTFOLIO_CHALLENGER_METRICS_2026-12-29.csv
- research/money_flow_event_study/MONEY_FLOW_FORWARD_RETURN_SUMMARY_20D_2026-12-29.csv
