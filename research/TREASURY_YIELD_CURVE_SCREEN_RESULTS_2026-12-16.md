# Treasury Yield-Curve Inversion / Re-Steepening Screen — Results (2026-12-16)

## Executive decision

**The primary 10Y-3M inversion/re-steepening model is NOT PROMOTED.** Adding its features to the price-only baseline worsened both Brier score and AUC for both drawdown horizons.

The 10Y-2Y combined model produced a materially better result for the deeper 8%/60-session drawdown target. Its improvement held across the two chronological subperiods and the month-end diagnostic. However, the 10Y-2Y inversion/re-steepening binary features were all zero throughout the training window, so the model could not learn those conditions. Its nonzero coefficients came from the continuous spread level and changes. Therefore, this is evidence for a potentially useful **continuous 10Y-2Y slope feature bundle**, not evidence that inversion or post-inversion steepening itself is predictive.

**Disposition:** no signal promoted and no portfolio test yet. Retain the continuous 10Y-2Y result as a distinct follow-up candidate, but close the claim that this run validated inversion/re-steepening. Leading Candidates A and B remain frozen.

## Run and provenance

- Successful workflow run: [49909156807](https://github.com/kschuyler64-web/sp500-data/actions/runs/49909156807)
- Artifact: `treasury-yield-curve-screen-49909156807`
- Artifact ID: `17048533772`
- Artifact ZIP SHA-256: `368d988127259dbcb1e9aaf954d76b153d48b1b6178b9144c344c842a81ac2de`
- Script: `research/treasury_yield_curve_incremental_screen.py`
- Specification: `research/TREASURY_YIELD_CURVE_SCREEN_SPEC_2026-12-16.md`
- Correct audited price input SHA-256: `13a423db743ec878d99a3babddee7dab3267ad151bfb83b836822fe12eee81ba`
- FRED input hashes:
  - DGS10: `aaf505975c8ba649ff8e11c4e59daf6b17fa67c28157502ed67732059925f3a8`
  - DGS3MO: `4d46cbebfcfc74ddb1ab0e5c4b43d667f5e9317f99aafb8b5ec837649343c933`
  - DGS2: `961aa0dfe3e477401b3c415a4dae4f9cdc4838fe4fb0b08e4fde7e12d107f8ca`
- Input coverage:
  - DGS10: 16,223 non-null observations, 1962-01-02 to 2026-12-15.
  - DGS3MO: 11,321 non-null observations, 1981-09-01 to 2026-12-15.
  - DGS2: 12,631 non-null observations, 1976-06-01 to 2026-12-15.
- SPY panel: 5,012 sessions, 2007-01-03 to 2026-12-14.
- Training: 2,706 observations, 2008-01-02 to 2018-09-28.
- Holdout: 1,939 observations, 2019-01-02 to 2026-09-18.

## Method

Same price-only baseline and forward labels as the prior predictive screens:
- Price features: 20-session momentum, 20-session annualized volatility, distance from 252-session high, and gap versus 50-session SMA.
- Target 1: minimum SPY adjusted close during next 20 sessions at least 5% below signal close.
- Target 2: minimum SPY adjusted close during next 60 sessions at least 8% below signal close.
- StandardScaler fit on training only; L2 logistic regression C=1.0.
- Fixed top-decile alert budget; not a live trading threshold.
- Month-end and 2019-2022 / 2023+ diagnostics use the same fitted model; no refitting or threshold selection in those subsets.

Curve definitions:
- Primary: DGS10 minus DGS3MO (10Y-3M).
- Confirmatory: DGS10 minus DGS2 (10Y-2Y).
- Each daily FRED observation is made available only on the second XNYS session strictly after its observation date, consistent with the conservative FRED/H.15 after-close convention used in the prior credit screen.
- For each curve: level, 20- and 63-observation change, current inversion, any inversion in prior 126 observations, and positive 20-observation steepening following a recent inversion.

## Full holdout results

| Model | Target | Brier | Brier skill vs constant | AUC | Top-decile event rate | Top-decile recall |
|---|---|---:|---:|---:|---:|---:|
| PRICE_ONLY | 5% / 20 sessions | 0.13240 | -0.0069 | **0.65755** | 28.35% | 18.21% |
| 10Y3M_ONLY | 5% / 20 sessions | 0.17815 | -0.3548 | 0.55053 | 20.10% | 12.91% |
| PRICE_PLUS_10Y3M | 5% / 20 sessions | 0.18505 | -0.4073 | 0.58476 | 18.04% | 11.59% |
| 10Y2Y_ONLY | 5% / 20 sessions | 0.13397 | -0.0188 | 0.52801 | 20.10% | 12.91% |
| PRICE_PLUS_10Y2Y | 5% / 20 sessions | **0.13130** | +0.0015 | 0.65776 | **34.54%** | **22.19%** |
| PRICE_ONLY | 8% / 60 sessions | 0.14782 | -0.0294 | 0.62055 | 24.23% | 13.95% |
| 10Y3M_ONLY | 8% / 60 sessions | 0.15633 | -0.0887 | 0.58414 | 37.11% | 21.36% |
| PRICE_PLUS_10Y3M | 8% / 60 sessions | 0.15091 | -0.0509 | 0.60811 | 22.16% | 12.76% |
| 10Y2Y_ONLY | 8% / 60 sessions | 0.14304 | +0.0038 | 0.60505 | 25.26% | 14.54% |
| PRICE_PLUS_10Y2Y | 8% / 60 sessions | **0.14376** | -0.0012 | **0.65369** | **32.47%** | **18.69%** |

Lower Brier is better; higher AUC, top-decile event rate, and recall are better.

### 10Y-3M primary result

The primary 10Y-3M model failed the incremental-value test:
- For 5%/20 sessions, adding the curve features worsened Brier from 0.13240 to 0.18505 and reduced AUC from 0.65755 to 0.58476.
- For 8%/60 sessions, Brier worsened from 0.14782 to 0.15091 and AUC fell from 0.62055 to 0.60811.
- Top-decile event rate and recall were lower than price-only for both targets.

This is a clear negative result for the tested 10Y-3M feature bundle.

### 10Y-2Y confirmatory result

For 5%/20 sessions, the full-holdout Brier and AUC improvements are extremely small; month-end and later-subperiod diagnostics are not consistent. Do not treat this as useful incremental value for the shorter horizon.

For 8%/60 sessions, the combined model showed a more meaningful improvement:
- Brier improved by 0.00406 (0.14782 to 0.14376).
- AUC improved by 0.03314 (0.62055 to 0.65369).
- Top-decile event rate improved by 8.25 percentage points (24.23% to 32.47%).
- Top-decile recall improved by 4.74 percentage points (13.95% to 18.69%).

The combined model's Brier skill versus the constant-rate benchmark remains slightly negative (-0.0012), so absolute probability accuracy is not yet strong. The incremental comparison against price-only is nevertheless worth preserving as a follow-up result.

## Stability diagnostics

### 8% / 60-session target — PRICE_ONLY vs PRICE_PLUS_10Y2Y

| Sample | Price-only Brier | Price + 10Y2Y Brier | Price-only AUC | Price + 10Y2Y AUC |
|---|---:|---:|---:|---:|
| Full holdout | 0.14782 | **0.14376** | 0.62055 | **0.65369** |
| Month-end (93 observations, 17 events) | 0.14941 | **0.14582** | 0.68421 | **0.70666** |
| 2019–2022 | 0.17747 | **0.17039** | 0.59989 | **0.65586** |
| 2023+ | 0.11571 | **0.11493** | 0.61347 | **0.63260** |

The 10Y-2Y combined model's deeper-drawdown improvement is present in both chronological subperiods and the month-end diagnostic. Month-end event count is small (17), so that result is supportive but not definitive.

### 5% / 20-session target — PRICE_ONLY vs PRICE_PLUS_10Y2Y

| Sample | Price-only Brier | Price + 10Y2Y Brier | Price-only AUC | Price + 10Y2Y AUC |
|---|---:|---:|---:|---:|
| Full holdout | 0.13240 | **0.13130** | 0.65755 | 0.65776 |
| Month-end | **0.15548** | 0.15674 | **0.63158** | 0.62307 |
| 2019–2022 | 0.16413 | **0.16086** | 0.63817 | **0.68994** |
| 2023+ | **0.09805** | 0.09929 | **0.62994** | 0.55370 |

The short-horizon result is mixed and does not pass the stability test.

## Critical interpretation: inversion features were not learnable in the 10Y-2Y training sample

A post-run audit of the aligned feature file found:
- In the 2008-01-02 to 2018-09-28 training window, the 10Y-2Y current-inversion flag was zero on all 2,706 observations.
- The 10Y-2Y recent-inversion and steepening-after-inversion flags were also zero on all 2,706 observations.
- Their fitted logistic coefficients are therefore zero. The holdout 10Y-2Y model did not learn the predictive effect of an inversion or re-steepening event.
- In contrast, the 10Y-3M recent-inversion and steepening flags varied during training, but its combined model did not improve the baseline.

Consequently, the apparent 10Y-2Y benefit for 8%/60 sessions comes from the continuous 10Y-2Y spread level and 20-/63-observation changes—not from learned inversion/re-steepening effects. This is a different and narrower finding than the original hypothesis.

## Data limitations

- Current FRED downloads are not full point-in-time ALFRED vintage reconstructions. Treasury daily yields are generally not revised, but occasional recording errors can be corrected.
- The second-XNYS-session lag is conservative and avoids relying on same-day availability.
- T10Y3M and T10Y2Y are related, not independent indicators.
- Daily forward labels overlap, so adjacent observations are dependent; reported metrics are screening diagnostics rather than independent-trial significance tests.
- This is a predictive screen, not a portfolio backtest. It does not establish realized portfolio return, drawdown improvement, whipsaw cost, or 5-bps net performance.

## Final disposition and next research boundary

1. Close the 10Y-3M inversion/re-steepening feature bundle as **NOT PROMOTED**.
2. Do not claim that the 10Y-2Y inversion/re-steepening flags were validated; they were constant during training and could not be learned.
3. Retain the 10Y-2Y continuous spread-level/change result for the 8%/60-session target as a **promising but exploratory challenger**, not a live signal.
4. Do not run a portfolio overlay or change Candidates A/B based on this screen alone.
5. A legitimate next test of actual 10Y-2Y inversion/re-steepening requires a training sample containing historical inversion episodes (for example, pre-2007 price history) so those flags can be learned and evaluated. Alternatively, the continuous 10Y-2Y spread feature would need its own separately preregistered test and operational threshold. Do not tune on this same holdout.

