# Short-Term SPY/XLU Relative-Momentum Exit-Only Overlay — 2026-12-08

**Status: TESTED — RECOMMEND EXCLUDE THIS VERSION.** Leading Candidate A is unchanged.

## Question
Does a negative one-month SPY/XLU ratio return, used only as an exit overlay, improve the frozen Leading Candidate A?

## Frozen comparison
- Control: completed month-end SPY adjusted-close / XLU adjusted-close ratio versus 10 completed months earlier; strictly positive = 100% SPY, otherwise 75% IEF / 25% XLP.
- Overlay: a negative one-month ratio return at a completed month-end exits to 75% IEF / 25% XLP at the next common XNYS session open, but only when Candidate A is risk-on.
- Reentry: overlay has no reentry authority. Stay defensive while Candidate A remains risk-on. Candidate A's own defensive month clears the latch; a later Candidate A risk-on signal reenters.
- Period 2007-01-03–2026-12-03; 5,012 common XNYS sessions; $100,000 initial capital; 5 bps per traded side.
- Five-ticker calendar SPY, XLU, QQQ, IEF, XLP retained to match the previous Candidate A diagnostic; QQQ is calendar-only.
- Execution basis: adjusted-open proxy (raw open × adjusted close / raw close), matching prior Candidate A calculation. This is not explicit issuer-distribution cashflow accounting.

## Results

| Metric | Candidate A | Candidate A + exit overlay |
|---|---:|---:|
| Ending value | $886,913.76 | $370,002.36 |
| CAGR | 11.58% | 6.79% |
| Maximum drawdown | -17.31% | -17.12% |
| Annualized volatility | 12.28% | 8.20% |
| Sharpe, rf=0 | 0.955 | 0.844 |
| One-way turnover | 60 | 54 |
| Allocation changes | 30 | 27 |
| Defensive sessions | 1,880 | 4,233 |
| Average SPY weight | 62.49% | 15.54% |

The control reproduced the prior $886,913.76 result to within one cent. The overlay reduced maximum drawdown by only 0.18 percentage points and reduced volatility, but cut ending wealth by $516,911 (58.28% relative to control) and CAGR by 4.79 percentage points.

## Trigger/latch behavior
- 13 short-term exit triggers fired while Candidate A was risk-on.
- 100 monthly decisions remained latched defensive while Candidate A continued to signal risk-on.
- Particularly long delays before Candidate A itself turned defensive: June 2012 trigger to June 2014 (24 months); July 2020 to March 2022 (20 months); March 2023 to September 2024 (18 months); October 2017 to October 2018 (12 months).
- This captures the principal flaw: a single negative month can keep the portfolio defensive for many months, even as relative momentum improves, because the overlay cannot reenter.

## Selected correction windows
The overlay improved peak-to-trough return in 6 of 11 reviewed windows, worsened 1, and was effectively unchanged in 4. Examples: 2015 correction -11.86% to -0.76%; 2018 volatility shock -10.10% to -3.07%; 2018 Q4 -7.35% to -0.22%; 2022 bear market -13.91% to -13.99%; 2026 correction 2 -11.46% to +5.04%. Event-level wins did not translate into better full-sample compounding.

## Decision
**Exclude this one-month exit-only overlay in its current form.** Do not change Candidate A. Do not optimize alternative thresholds or reentry rules under this theory. The standardized exit-overlay testing framework remains in effect for the next theory, subject to the user's direction.

## Reproducibility
- Script: `research/short_term_relative_momentum_exit_overlay.py`
- Script commit: `6e08bb7fa2e4f17027019a143d50b7ab260f939e`
- Workflow: `.github/workflows/short-term-relative-momentum-exit-overlay.yml`
- Workflow commit: `1de5d8bd7c93debc586304ca28d7194d8f826f9c`
- Successful run: `48103612368`
- Artifact: `16188195515`; ZIP SHA-256 `30022de26c91ffe773aaf1eed9afa71f82be8cc8d12c7042aaf32fe0b8e3bb3e`; 238,784 bytes; expires 2027-03-08.
- Output files: summary, daily equity, monthly decisions, event windows, methodology, and output hashes.
- Full report and artifact ZIP are also preserved in ChatGPT Library under `/Investment_Research/`.
