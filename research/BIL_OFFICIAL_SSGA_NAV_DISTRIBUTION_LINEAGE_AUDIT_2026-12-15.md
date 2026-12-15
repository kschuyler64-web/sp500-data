# BIL Official SSGA NAV and Distribution Lineage Audit — 2026-12-15

**Status: BIL price/distribution inputs substantially validated for preliminary use.** This audit does not approve the DGS10/BIL strategy overlay or alter Candidate A/B.

## Scope

Compare Yahoo split-adjusted, dividend-excluded BIL OHLC against official State Street NAV history and the official SSGA distribution workbook. Reconcile the repository's BIL distribution ledger to the issuer workbook.

## Findings

### Price and NAV coverage

- Official SSGA NAV history: **4,921 rows**, 2007-05-30 through 2026-12-14.
- Yahoo BIL OHLC: **4,918 rows**, same date range.
- All 4,918 Yahoo dates are present in official NAV. The three NAV-only dates are 2012-10-29, 2012-10-30, and 2014-04-18; these are not Yahoo/XNYS trading sessions in the BIL execution calendar.
- Yahoo BIL OHLC exactly covers all **4,918 XNYS sessions** from 2007-05-30 through 2026-12-14; no missing or extra sessions.

### Reverse split and NAV share basis

- The 1-for-2 reverse split is effective **2017-11-30**.
- Before the split, Yahoo prices are approximately twice the unadjusted SSGA NAV; median ratio = **2.000077**.
- From the split date onward, median Yahoo close / SSGA NAV = **1.000066**.
- The reconciled distribution ledger's split-factor assignments match the official workbook for all distribution dates.
- Therefore, multiply pre-2017-11-30 NAV and distribution amounts by two to compare on Yahoo's current-share basis. Do not apply the split factor twice.

### Premium / discount to official NAV

After putting NAV on the Yahoo share basis, across 4,918 sessions:
- Mean premium: **+0.0090%**; median: **+0.0059%**.
- 5th to 95th percentile: **−0.0209% to +0.0562%**.
- 99th percentile: **+0.1081%**.
- Maximum premium: **+0.6491%** on 2008-09-29.
- Maximum discount: **−0.2738%** on 2008-12-29.
- Eight observations exceeded 25 bps absolute premium/discount; one exceeded 50 bps. The largest deviations occurred during the 2008 market disruption.

These observations support using Yahoo OHLC as the market execution-price source and SSGA NAV as the independent valuation reference. NAV is not itself an executable market price.

### Official distribution reconciliation

- Official SSGA workbook: **234 BIL distribution rows**.
- Repository ledger: **234 rows**.
- Official-only dates: **none**. Ledger-only dates: **none**.
- All 234 raw distribution amounts match the official workbook within $0.000001.
- Split-adjusted amounts match exactly for 233 rows.
- One explicit exception: **2022-03-01**. The official SSGA workbook shows zero; the reconciled ledger carries **$0.022** based on corroborating Yahoo and DivTrkr evidence. The override is flagged and not silently treated as an issuer value.
- The official SSGA workbook's **2026-12-01 $0.29709** distribution is present in the ledger, even though Yahoo's dividend action field omitted it.

### Total-return comparison

The comparison uses the official SSGA distribution workbook and applies the same split-basis conversion.

| Measure | Yahoo close + official distributions | Official SSGA NAV + official distributions |
|---|---:|---:|
| Cumulative multiple, 2007-05-30 to 2026-12-14 | 1.316503 | 1.317389 |
| Total return | 31.6503% | 31.7389% |

Difference in cumulative multiples: **−0.000886**, or about **−8.86 bps** of starting capital.

Using Yahoo adjusted close instead of reconstructing total return from close plus distributions gives a cumulative multiple of **1.316832**, only **−5.57 bps** below the SSGA NAV total-return multiple.

Daily return correlation is low (about 0.32) because BIL market prices have small bid/ask and rounding effects relative to the smooth NAV series. This should not be misread as a failure of cumulative total-return reconciliation: the mean absolute daily return difference is about 1.51 bps, the 95th percentile is 4.46 bps, and the maximum is 42.14 bps.

### Latest cross-check

On 2026-12-14:
- SSGA NAV: **$91.515586**
- Yahoo close: **$91.519997**
- Market premium: approximately **+0.0048%**.

## Disposition

**BIL price history and distribution ledger pass the targeted independent NAV/issuer-lineage screen with one explicitly documented distribution exception.** Use Yahoo split-adjusted OHLC for simulated market fills, the official SSGA distribution workbook/ledger for distributions, and SSGA NAV as an independent valuation/total-return cross-check.

This is sufficient to proceed to the next research step: rerun the 13-week DGS10 half-IEF-to-BIL challenger with corrected H.15 release-time availability and then implement the challenger in a versioned explicit-cashflow accounting engine. It is not sufficient to adopt the strategy.

## Provenance and reproducibility

- Audit script: `research/audit_bil_official_nav_distribution_lineage.py`
- Workflow run: `49563810172`
- Workflow URL: https://github.com/kschuyler64-web/sp500-data/actions/runs/49563810172
- Artifact ID: `16891761901`
- Artifact SHA-256: `82765a0bb19d5067df27e94f2070fb7f38e471980d0a0c7a1ede715ec1a94c94`
- Code/workflow commit: `0c34ae7f86cbfc48d6a7eb9520df077ed25dfb32`
- SSGA NAV workbook SHA-256: `a131ea8e91354abc93849b2e797b105aeee20b4908c83cdf1be566105c9da115`
- SSGA historical distribution workbook SHA-256: `7012b78bb2fea80ba3c341f571c26e22a90f60923a94cabfcf6ed2c900efdc3a`
- Yahoo BIL OHLC SHA-256: `7a3d4e67f50017d15d1b390f406a556f59736b14573eb606429fd4e3df859c39`
- Reconciled BIL distribution ledger SHA-256: `a630442ac2452eed9a822298f4926b2487d89752714d8a77e7d353109c420d6a`
- Output includes daily NAV/price/total-return comparison, annual comparisons, distribution reconciliation, and premium/discount outliers.


## Payable-date anomaly found while preparing explicit cashflow ledger — 2026-12-15

The SSGA historical distribution workbook has one additional date-field anomaly: the BIL distribution with ex-date **2008-03-03** and amount **$0.086739** carries record date **2008-02-05** and payable date **2008-02-11**, duplicating the February distribution's dates and placing payment before the March ex-date. This is not a valid payable sequence.

Three independent public dividend-history sources corroborate the correct dates as record date **2008-03-05** and payable date **2008-03-11**: TradersUnion, FinanceCharts, and DividendSpot. The ex-date and amount remain the SSGA workbook values. The BIL cashflow ledger builder therefore applies a separately flagged **date-only correction** for this row; it does not alter the distribution amount. The 2022-03-01 $0.022 amount override remains a separate issue.

This date correction is included in `research/audit/build_bil_cashflow_distribution_ledger.py` and will appear as `date_override=true` in the explicit-cashflow ledger. The source workbook itself is preserved unchanged. References: <https://tradersunion.com/etfs/dividends/bil/>; <https://www.financecharts.com/etfs/BIL/dividends/dividends>; <https://dividendspot.com/bil>.
