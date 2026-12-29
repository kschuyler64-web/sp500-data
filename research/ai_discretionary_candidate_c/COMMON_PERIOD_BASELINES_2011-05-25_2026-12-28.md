# Common-Period Baseline for Point-in-Time Financial-Stress Research

**Prepared:** 2026-12-29  
**Common comparison period:** 2011-05-25 to 2026-12-28  
**Sessions:** 3,921  
**Initial capital:** $100,000  
**Source:** Existing archived event-centered money-flow portfolio challenger daily-return artifact, re-based at the start of the ALFRED NFCI vintage-availability period.  
**Purpose:** Establish a fair same-period reference for future point-in-time credit/stress challengers. Not a replacement for the December 10 settled-candidate reported results.

## Results

| Variant | Ending value | CAGR | Max drawdown | Ann. volatility | Sharpe (rf=0) |
|---|---:|---:|---:|---:|---:|
| Settled Candidate A baseline reconstruction | $685,870 | 13.17% | -17.07% | 12.33% | 1.066 |
| Settled Candidate B baseline reconstruction | $775,478 | 14.07% | -19.01% | 14.58% | 0.976 |
| Buy-and-hold SPY | $737,166 | 13.70% | -33.70% | 17.20% | 0.833 |
| Buy-and-hold QQQ | $1,372,931 | 18.34% | -35.12% | 21.12% | 0.903 |

## Interpretation

- Candidate A has the strongest Sharpe and lowest drawdown in this common period.
- Candidate B has higher CAGR than A and SPY, but lower Sharpe and a somewhat deeper drawdown than A.
- Buy-and-hold QQQ has the highest ending value and CAGR, but substantially larger drawdown and volatility.
- These figures give future point-in-time credit/stress challengers a consistent same-window comparison. They do not establish that any credit feature will improve either candidate.

## Method and caveats

1. Daily returns were taken from the existing archived common-data portfolio challenger output. The output uses the project's established daily return engine and 5 bps per traded side for allocation changes.
2. The sample is rebased to $100,000 at the 2011-05-25 segment start and compounded through 2026-12-28.
3. The first segment day's return includes the previous-close-to-current-open overnight component using the inherited allocation from the preceding session. This is a continuous-path segment rebasing, not a fresh strategy initialization on 2011-05-25.
4. The figures are same-engine challenger baseline reconstructions, not exact reproductions of the December 10, 2026 historical reported figures in the controlling register.
5. Candidate A/B rule definitions remain unchanged.
6. The point-in-time financial-stress sample begins only when the relevant ALFRED vintage history exists. For NFCI this is 2011-05-25; KCFSI begins earlier, 2010-11-08. Using the NFCI common start for both avoids comparing different periods.

## Next use

Every future ALFRED-based credit/stress overlay should be compared against these same-period A/B baselines, using identical daily dates, execution timing, holdings, and 5 bps per-side costs. Report the number of events actually covered by each indicator and never extrapolate the point-in-time overlay to 2007–2011 without separately labelled non-point-in-time evidence.
