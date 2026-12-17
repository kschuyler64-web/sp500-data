# AAII Investor Sentiment Historical Data Readiness — 2026-12-17

## Decision

**DATA GATE PASSED WITH CAVEATS.** The AAII historical workbook is retrievable without account credentials or paid membership from the direct download URL linked on AAII's historical results page. The workbook parses successfully and contains a long weekly series. A fixed one-XNYS-session lag after the reported date is used for the predictive screen to avoid assuming an exact intraday publication timestamp.

## Official source and access

- Historical results page: https://www.aaii.com/sentimentsurvey/sent_results
- Direct workbook: https://www.aaii.com/files/surveys/sentiment.xls
- The public page links to “Download Complete Historical Data.”
- A no-login request returned HTTP 200, Excel content type, and a valid XLS BIFF signature.
- Workbook SHA-256: e96051b03a7d8b1b46eef6b01b18cfffdd61062c0ed098524025a09c28fff02c.
- Workbook audit workflow run 50149403433; artifact 17161440415; ZIP SHA-256 3272451bb3e8ca6b8c876ec66ab366b3139d189a87f6bbb0e93dcf335aa023fd.
- No credentials, user cookies, or paid membership were used.

## Workbook structure and coverage

- Workbook sheets: SENTIMENT, CHART, Terms of Service.
- SENTIMENT sheet: 2,271 rows × 14 columns; the primary data table contains 2,057 dated observations from 1987-06-26 through 2026-12-17.
- The three-way sentiment percentages are Bullish, Neutral, and Bearish. The workbook also contains derived columns (eight-week moving average, bull-bear spread, full-history averages/standard deviations, and S&P 500 weekly prices). These derived fields are not used in the model.
- Main predictive sample uses the online-voting era and the available SPY panel: 1,041 weekly reports from 2007-01-04 through 2026-12-17.
- In the main sample, 1,035 dates are Thursdays, four are Wednesdays, and two are Fridays. These are reported-date labels, not precise intraday timestamps.
- The main sample has no missing bullish, neutral, or bearish values. Each row's three percentages sum to approximately 100% within 0.3 percentage points, allowing for published rounding.
- Main-sample calendar gaps: six 6-day intervals, 1,027 7-day intervals, six 8-day intervals, and one 14-day interval. No gap exceeds 14 days.

## Methodology and timing caveats

- AAII describes the survey as a weekly poll asking whether the market will be higher, lower, or about the same over the next six months.
- The survey began in 1987 as a mailed poll to a random sample of AAII members and moved online in early 2000, with member voting from Thursday 12:01 a.m. through Wednesday 11:59 p.m. ET and results published Thursdays. The main test excludes the pre-2000 mail-based regime.
- The reported date is treated as the publication-date label. Feature availability is set to the **next XNYS session strictly after the reported date**. This is deliberately conservative because historical intraday release timestamps are not archived in the workbook.
- One 14-day gap occurs between 2021-01-07 and 2021-01-21. AAII's Jan. 14, 2021 notice confirms that the survey period ending Jan. 13 could not be tabulated because of a software error; the next published results were Jan. 21. The missing week is not synthesized. The latest actually published survey is carried forward until the next available release.
- The workbook is a current historical snapshot, not a formal point-in-time vintage archive. Survey results are not the same kind of revised macroeconomic series, but a complete historical revision log was not established.

## Model feature specification

Four fixed features:
1. Bullish respondent share.
2. Bearish respondent share.
3. Four-report absolute change in bullish share.
4. Four-report absolute change in bearish share.

Neutral is omitted as redundant with bullish and bearish shares. Workbook averages, standard deviations, and moving-average columns are ignored to avoid any possibility of full-history look-ahead.

## Reproducibility

- Access probe: research/aaii_historical_data_access_probe.py; run 50149157497; artifact 17160955652; ZIP SHA-256 7ce4ef95cc5398b764b61aec762cececed348ce0a7df2a121c7acb32bdab63a3.
- Workbook audit: research/aaii_historical_sentiment_audit.py; workflow .github/workflows/aaii-historical-sentiment-audit.yml.
- Predictive screen: research/aaii_sentiment_incremental_screen.py; workflow .github/workflows/aaii-sentiment-incremental-screen.yml.
- Final AAII workbook audit: run 50149403433; artifact 17161440415.
