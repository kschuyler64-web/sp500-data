# Challenger Research Synthesis — 2026-12-18

## Executive conclusion

Across the latest completed challenger screens, **no new indicator or overlay has demonstrated robust incremental value sufficient to justify a portfolio test against frozen Leading Candidate A**. The repeated pattern is small, mixed improvements in one metric or one horizon, offset by weaker calibration, weaker top-decile capture, or deterioration in later-period diagnostics.

Leading Candidates A and B remain frozen. No signal has been promoted, no allocation rule has changed, and no candidate has been modified.

This synthesis consolidates predictive-warning screens and selected portfolio-variant research. It does not claim that the warning models themselves represent Candidate A or establish portfolio CAGR/drawdown improvements.

## Completed challenger screens

| Challenger | Full-holdout conclusion | Main reason not promoted |
|---|---|---|
| AAII weekly sentiment | NOT PROMOTED | 5% target worsened materially; 8% Brier improvement negligible and unstable |
| CFTC TFF E-mini positioning | NOT PROMOTED | Both targets worsened; 8% AUC fell sharply and top-decile precision/recall collapsed |
| CBOE index put/call | NOT PROMOTED | Small 5% top-decile lift offset by worse Brier and little AUC gain; 8% target worsened |
| CBOE equity put/call | NOT PROMOTED; exploratory | 5% target showed a small full-holdout lift but near-random AUC and unstable subperiods; 8% target materially worsened |
| CBOE SKEW | NOT PROMOTED | 5% target flat-to-worse; 8% target materially worse across all stability samples |
| CBOE VVIX | NOT PROMOTED | Negligible 5% AUC lift offset by worse Brier/top-decile capture; 8% target worsened |
| VIX-implied less realized variance | NOT PROMOTED | Small metric gains inconsistent; 8% Brier and top-decile capture worsened despite some AUC lift |
| NY Fed ACM 10-year term premium | NOT PROMOTED | Some top-decile concentration gains, but overall Brier/AUC worsened and point-in-time vintage history unavailable |
| Cross-asset risk-appetite composite | MIXED / NOT PROMOTED | Small AUC/Brier gains did not improve top-decile capture consistently; later-period reversal |
| SPY downside-volume distribution | NOT PROMOTED | Adding volume to price worsened full-holdout Brier/AUC for both horizons |
| Treasury curve inversion/re-steepening | NOT PROMOTED | 10Y-2Y had some full-sample value but was regime-dependent; 10Y-3M worsened results |
| RF2 recovery-failure variants | REJECTED | Candidate A drawdown unchanged while returns/Sharpe deteriorated; Candidate B drawdown gains came with substantial compounding loss |

### Selected quantitative anchors

- **CFTC TFF:** For the 8% / 60-session target, price-only Brier/AUC were 0.1530 / 0.5500; price-plus-TFF were 0.1853 / 0.4131. Top-decile precision fell from 22.68% to 9.28%.
- **CBOE SKEW:** For the 8% target, AUC fell from 0.6206 to 0.5451 and Brier rose from 0.1478 to 0.1539.
- **CBOE equity put/call (exploratory):** For the 5% target, Brier moved 0.13949 to 0.13884 and AUC 0.49893 to 0.50329, still near random; month-end and 2023+ diagnostics worsened. For the 8% target, AUC fell to 0.40943 and top-decile precision to 6.19%.
- **SPY downside volume:** The price-plus-volume model was worse than price-only for both event horizons; volume-only's stronger concentration in some deeper-risk deciles did not establish incremental benefit over price.
- **RF2 portfolio variants:** No tested RF2 variant improved Candidate A's maximum drawdown; the tested variants reduced ending wealth and Sharpe. Candidate B had some shallower drawdowns, but with substantial ending-wealth/CAGR/Sharpe penalties.

## Data-blocked hypotheses

These were not tested because the required history or point-in-time integrity was unavailable from a free, reproducible source:

- NYSE advance/decline and new-high/new-low breadth history: public archive incomplete and stopped before the full holdout; consistent alternatives are paid.
- NAAIM Exposure Index: public table is delayed and short; full history/API access is subscription-only.
- FINRA margin debt: current historical monthly series accessible, but a complete point-in-time vintage/revision archive was not established.
- LEI / OECD CLI: current history exists, but full historical point-in-time vintage history is not available for the required sample.
- Broad point-in-time earnings revisions: no complete free historical source identified.

Do not use partial samples or current revised series as substitutes for point-in-time historical data without an explicit new methodology decision.

## Research process conclusions

1. **Do not tune rejected definitions on their existing holdouts.** Alternative windows, thresholds, subseries, or feature bundles would turn the holdout into a development set.
2. **Do not run portfolio tests for weak predictive results.** The precondition for a portfolio test—robust incremental warning value—has not been met by these challengers.
3. **Keep the distinction between predictive screens and portfolio results.** AUC/Brier/top-decile metrics do not establish improved CAGR, drawdown, Sharpe, or buy-and-hold outperformance.
4. **Keep Candidate A and B unchanged.** No new indicator should be added to either candidate on the evidence summarized here.
5. **Prefer new independent evidence over more feature combinations.** The next useful research branch requires either a materially distinct, point-in-time data source or a new hypothesis with a clear mechanism and independent validation path. If neither is available, pausing indicator expansion is more defensible than mining the same holdout.

## Source reports

The individual reports, data audits, scripts, and run artifacts remain the authoritative detailed record:
- AAII_SENTIMENT_INCREMENTAL_SCREEN_RESULTS_2026-12-17.md
- CFTC_TFF_POSITIONING_SCREEN_RESULTS_2026-12-17.md
- CBOE_INDEX_PUT_CALL_SCREEN_RESULTS_2026-12-17.md
- CBOE_EQUITY_PUT_CALL_SCREEN_RESULTS_2026-12-18.md
- CBOE_SKEW_SCREEN_RESULTS_2026-12-17.md
- CBOE_VVIX_SCREEN_RESULTS_2026-12-17.md
- CBOE_VIX_VRP_SCREEN_RESULTS_2026-12-17.md
- ACM_TERM_PREMIUM_SCREEN_RESULTS_2026-12-17.md
- CROSS_ASSET_RISK_APPETITE_SCREEN_RESULTS_2026-12-16.md
- SPY_DOWNSIDE_VOLUME_DISTRIBUTION_SCREEN_RESULTS_2026-12-16.md
- TREASURY_YIELD_CURVE_EXTENDED_HISTORY_RESULTS_2026-12-16.md
- RF2_RECOVERY_FAILURE_RESULTS_2026-12-16.md
