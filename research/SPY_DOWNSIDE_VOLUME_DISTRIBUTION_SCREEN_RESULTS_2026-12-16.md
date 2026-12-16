# SPY Downside-Volume Distribution-Day Incremental Screen — Results (2026-12-16)

## Decision

**NOT PROMOTED.** The predeclared volume features do not improve the price-only warning model consistently out of sample. In the full holdout, PRICE_PLUS_VOLUME has worse Brier score and lower AUC than PRICE_ONLY for both event horizons. The volume-only model has some useful calibration/selection characteristics, especially for the deeper 60-session event, but its ranking ability is weaker and it does not establish incremental value over price.

No changes to Leading Candidate A or B. This is a predictive screen, not a portfolio backtest.

## Run and data provenance

- Successful GitHub Actions run: [49907738026](https://github.com/kschuyler64-web/sp500-data/actions/runs/49907738026)
- Artifact: `spy-downside-volume-distribution-screen-49907738026`
- Artifact SHA-256: `6be6f160b23d56e541b57dce44d60c05f85d7e7a4b46a117baffa7d1639c89a9`
- Source: exact audited price panel from the December 15 client-ready A/B explicit-cashflow artifact.
- Verified source SHA-256: `13a423db743ec878d99a7babddee7dab3267ad151bfb83b836822fe12eee81ba`
- Raw SPY adjusted-close and volume panel SHA-256: `7d3e87cdf7b94478e58737252c63c81740bed7a8792df8cd5a1f4a174c0537f6`
- Training: 2008-01-02 through 2018-09-28, 2,706 observations.
- Holdout: 2019-01-02 through 2026-09-18, 1,939 observations.
- Price source: Yahoo fields in the pinned audited Parquet panel.
- The successful run passed source download/checksum, analysis, and artifact-upload steps.

## Predeclared feature definition

A distribution day is a session when SPY adjusted-close return is at or below -0.20% and raw SPY volume exceeds the prior session's volume. The feature is known after the close.

Volume features:
- Count of distribution days over 20 sessions.
- Count over 63 sessions.
- Share of 20-session volume occurring on distribution days.

Price-only baseline features:
- 20-session SPY momentum.
- 20-session annualized volatility.
- Distance from 252-session high.
- Gap versus 50-session simple moving average.

Models:
- PRICE_ONLY
- VOLUME_ONLY
- PRICE_PLUS_VOLUME

Targets:
- At least 5% decline over the next 20 sessions.
- At least 8% decline over the next 60 sessions.

The model was trained chronologically before 2018-10-01, with forward labels beginning on the next session, standardized features, L2 logistic regression (C=1), and a fixed top-decile alert budget. Month-end and subperiod diagnostics use the same fitted models.

## Full holdout metrics

| Model | Target | Brier | Brier skill vs constant | AUC | Top-decile event rate | Top-decile recall |
|---|---|---:|---:|---:|---:|---:|
| PRICE_ONLY | 5% / 20 sessions | 0.13240 | -0.0069 | **0.65755** | 28.35% | 18.21% |
| VOLUME_ONLY | 5% / 20 sessions | 0.13003 | +0.0111 | 0.58530 | 30.41% | 19.54% |
| PRICE_PLUS_VOLUME | 5% / 20 sessions | 0.13708 | -0.0425 | 0.60095 | 22.16% | 14.24% |
| PRICE_ONLY | 8% / 60 sessions | 0.14782 | -0.0294 | **0.62055** | 24.23% | 13.95% |
| VOLUME_ONLY | 8% / 60 sessions | 0.13901 | +0.0319 | 0.60612 | **38.14%** | **21.96%** |
| PRICE_PLUS_VOLUME | 8% / 60 sessions | 0.15042 | -0.0475 | 0.60991 | 21.65% | 12.46% |

Lower Brier is better; higher AUC, top-decile event rate, and recall are better.

### Interpretation

1. **Adding volume to price is counterproductive in the full holdout.** For both horizons, PRICE_PLUS_VOLUME has lower AUC and worse Brier than PRICE_ONLY.
2. **Volume alone is not a stronger ranking model.** It has lower AUC than PRICE_ONLY for both targets. Its Brier score is better than the constant-rate benchmark, but that does not establish incremental benefit.
3. **Volume-only is interesting as a deeper-risk concentration diagnostic.** For the 8%/60-session target, its top-decile event rate is 38.14% and recall 21.96%, better than the other models' top-decile figures. But it is a standalone volume model, not evidence that volume improves the frozen price model; it also has lower AUC than price-only.
4. The combined model's top-decile event rate and recall are worse than price-only for both horizons.

## Chronological subperiod stability

| Period | Target | PRICE_ONLY AUC / Brier | PRICE_PLUS_VOLUME AUC / Brier | VOLUME_ONLY AUC / Brier |
|---|---|---:|---:|---:|
| 2019–2022 | 5% / 20 | 0.6382 / 0.1641 | 0.6189 / 0.1700 | 0.6268 / 0.1574 |
| 2023–2026 | 5% / 20 | 0.6299 / 0.0980 | 0.5159 / 0.1014 | 0.5437 / 0.1004 |
| 2019–2022 | 8% / 60 | 0.5999 / 0.1775 | 0.6273 / 0.1786 | 0.6199 / 0.1599 |
| 2023–2026 | 8% / 60 | 0.6135 / 0.1157 | 0.5453 / 0.1199 | 0.5902 / 0.1164 |

The combined model has a modest AUC advantage for the deeper event in 2019–2022, but it has worse Brier there and the advantage reverses materially in 2023–2026. For the 5%/20-session event, combined-model AUC deteriorates, particularly in 2023–2026. This is not stable incremental value.

## Month-end diagnostic

93 month-end observations, 17 events for each target.

| Target | Model | Brier | AUC |
|---|---|---:|---:|
| 5% / 20 | PRICE_ONLY | 0.15548 | 0.63158 |
| 5% / 20 | PRICE_PLUS_VOLUME | 0.15996 | 0.64241 |
| 5% / 20 | VOLUME_ONLY | 0.14820 | 0.59520 |
| 8% / 60 | PRICE_ONLY | 0.14941 | **0.68421** |
| 8% / 60 | PRICE_PLUS_VOLUME | 0.15434 | 0.60759 |
| 8% / 60 | VOLUME_ONLY | 0.14073 | 0.65557 |

The small month-end sample does not rescue the combined model: its Brier is worse for both targets, and the 60-session AUC is substantially lower.

## Limitations

- SPY volume is a single-ETF activity proxy, not full-market up/down volume breadth or constituent-level distribution-day breadth.
- The adjusted-close history can be revised; raw volume comes from the pinned Parquet snapshot.
- This is a predictive screen, not a portfolio simulation. It does not measure realized allocation changes, whipsaws, CAGR, drawdown, or 5-basis-point portfolio trading costs.
- A fixed top-decile alert budget is a diagnostic comparison, not a proposed live signal threshold.

## Final disposition

**Close this definition as NOT PROMOTED.** Do not add these features to Leading Candidate A or B. Do not run a portfolio overlay on this same definition absent a genuinely new, predeclared hypothesis (for example, actual constituent-level breadth/volume data rather than SPY ETF volume). Keep the tested definition and negative result in the research repository to prevent rediscovery.
