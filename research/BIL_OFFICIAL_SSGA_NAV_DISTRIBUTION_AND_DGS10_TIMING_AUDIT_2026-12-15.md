# BIL Official SSGA NAV, Distribution, and DGS10 Timing Audit — 2026-12-15

**Status: BIL price/NAV lineage broadly validated; one small distribution exception remains documented.** The half IEF-to-BIL challenger remains unadopted pending combined-model testing and explicit-cashflow validation.

## Official-source inputs

- SSGA official BIL NAV history workbook: `https://www.ssga.com/library-content/products/fund-data/etfs/us/navhist-us-en-bil.xlsx`
- SSGA official historical distribution workbook: `https://www.ssga.com/library-content/products/fund-data/etfs/us/spdr-etf-historical-distributions.xlsx`
- Yahoo BIL daily OHLC and adjusted close, refreshed through 2026-12-14.
- Repository distribution ledger: `data/research_inputs/BIL_distribution_ledger_reconciled_2007-2026.csv`.

## Coverage and split basis

- SSGA NAV workbook: **4,921** daily rows, 2007-05-30 through 2026-12-14.
- Yahoo BIL OHLC: **4,918** sessions, same start/end.
- Every Yahoo date has an SSGA NAV observation. The three additional SSGA NAV dates—2012-10-29, 2012-10-30, and 2014-04-18—are non-XNYS exchange-closure dates, not missing Yahoo trading sessions.
- The historical NAV workbook is on the pre-split share basis before **2017-11-30**. The Yahoo series is on the current share basis. Applying a 2.0 NAV factor before 2017-11-30 and 1.0 thereafter yields median Yahoo/NAV ratios of **2.00008 before** and **1.00007 after** the split date.
- The repository distribution ledger's split factors match this split convention on every official distribution date.

## Yahoo market price versus official SSGA NAV

After applying the split adjustment:
- Mean market-price premium/discount: **+0.0090%**.
- Median: **+0.0059%**.
- 95th percentile: **+0.0562%**; 99th percentile: **+0.1081%**.
- 78 sessions exceeded 0.10% absolute premium/discount; 8 exceeded 0.25%; one exceeded 0.50%.
- Largest premium: **+0.6491% on 2008-09-29**.
- Largest discount: **-0.2738% on 2008-12-29**.

These are market-price/NAV differences, not automatically data errors. They cluster in the 2008 liquidity crisis. The model should continue using market prices for execution rather than silently replacing them with NAV.

As of 2026-12-14:
- Official SSGA NAV: **$91.515586**.
- Yahoo close: **$91.519997**.
- Premium: **+0.0048%**.

SSGA's product page rounds both NAV and closing price to $91.52 and reports a 0.00% premium/discount for that date. <Cite ref="turn445774view0"/>

## Total-return comparison

Using the same split-adjusted SSGA distribution amounts:
- Yahoo close plus distributions versus SSGA NAV plus distributions: daily mean absolute difference **1.51 bps**, 95th percentile **4.46 bps**, maximum **42.14 bps**.
- Cumulative total-return multiple: Yahoo market-price method **1.31650x** versus SSGA NAV method **1.31739x**; cumulative difference **-0.00089x**, approximately **-0.089%** over the full 2007–2026 period.
- Yahoo adjusted-close returns versus SSGA NAV total returns show a similarly small cumulative difference, approximately **-0.056%**.

Daily correlation is only about 0.32 because BIL's daily returns are very small and market-price premium/discount changes can dominate the daily difference. The low correlation should not be interpreted as a major total-return mismatch; the mean absolute daily differences and long-run cumulative difference are more informative.

## Distribution ledger reconciliation

- Official SSGA historical distribution workbook: **234 BIL ex-date rows**.
- Repository ledger: **234 rows**.
- No official-only or ledger-only ex-dates.
- Raw distribution amounts match exactly for all 234 rows.
- Split-adjusted amounts match for **233 of 234** rows.
- One exception: **2022-03-01**, where the official workbook has a zero row but the repository ledger carries a **$0.022** split-adjusted override. The ledger note says it is corroborated by Yahoo and DivTrkr.
- Independent public dividend histories show $0.022 for that date, while Tiingo lists $0.0215. <Cite refs={["turn185049search0","turn185049search1","turn185049search7"]}/>

**Disposition of the override:** retain it as a documented exception for now, but do not describe it as directly confirmed by the SSGA workbook. The difference is small and isolated; preserve the override flag and source note in future calculations.

## DGS10 timing check

The DGS10 series is sourced from the Federal Reserve's H.15 Selected Interest Rates release. H.15 is published at **4:15 p.m. Eastern**, after the regular U.S. equity close. <Cite ref="turn939293search0"/>

**Timing correction:** the initial screen's next-calendar-day shortcut was too early. The corrected rule maps each observation to the next Federal business day H.15 release, then makes it usable at the close of the next XNYS session after release. This avoids using a Treasury observation before its 4:15 p.m. publication. Under that corrected calendar, the latest raw observation was 4.88% on 2026-12-11, released 2026-12-14 at 4:15 p.m. and usable at the 2026-12-15 close. As of the 2026-12-14 close, the latest usable observation was 4.93% on 2026-12-10, and the 65-XNYS-session change was **+0.10 percentage points**. The corrected half-substitution screen is documented in `DGS10_H15_RELEASE_AWARE_HALF_IEF_BIL_SCREEN_2026-12-15.md`.

## Conclusion for the half IEF-to-BIL challenger

The BIL Yahoo price series is closely aligned with official SSGA NAV on a split-consistent basis, and the long-run total-return difference is small. The distribution ledger matches the official SSGA workbook except for the one documented 2022-03-01 override. DGS10 publication timing supports the one-session availability convention used by the challenger.

This removes a major concern about the BIL input series. It does **not** validate the challenger as a strategy: the half-substitution still lowers full-sample CAGR slightly, and its benefit is regime-dependent. The next step is the 2×2 ablation combining the half BIL defensive substitution with the CNN Extreme Fear entry assist. If the combination is promising, rerun it through the explicit-cashflow engine, preserving the 2022-03-01 distribution override as a flagged sensitivity.

## Reproducibility

- Audit script: `research/audit_bil_official_nav_distribution_lineage.py`
- Workflow: `.github/workflows/audit-bil-official-nav-distribution-lineage.yml`
- Successful run: `49563810172`
- Workflow URL: https://github.com/kschuyler64-web/sp500-data/actions/runs/49563810172
- Artifact ID: `16891761901`
- Artifact SHA-256 digest: `82765a0bb19d5067df27e94f2070fb7f38e471980d0a0c7a1ede715ec1a94c94`
- Code/workflow commit: `0c34ae7f86cbfc48d6a7eb9520df077ed25dfb32`

### Input hashes

- SSGA NAV workbook: `a131ea8e91354abc93849b2e797b105aeee20b4908c83cdf1be566105c9da115`
- SSGA distribution workbook: `7012b78bb2fea80ba3c341f571c26e22a90f60923a94cabfcf6ed2c900efdc3a`
- Yahoo BIL OHLC: `7a3d4e67f50017d15d1b390f406a556f59736b14573eb606429fd4e3df859c39`
- Repository distribution ledger: `a630442ac2452eed9a822298f4926b2487d89752714d8a77e7d353109c420d6a`


## Superseding DGS10 timing correction — 2026-12-15

The prior section above describing the next-calendar-day mapping as conservative is superseded. H.15 is published at 4:15 p.m. ET on the next Federal business day after the DGS10 observation, after the 4:00 p.m. ET equity close. The observation is first usable by a close-based XNYS signal at the close of the next XNYS session after that release. Special Federal Reserve Board closures on 2018-12-05 and 2025-01-09 are included. A Friday DGS10 observation is therefore not available at Monday's close; it is published Monday at 4:15 p.m. ET and first usable Tuesday at the close.

The latest as-of value at the 2026-12-14 close is therefore the 2026-12-10 observation (4.93%), not the 2026-12-11 observation (4.88%), and the 13-week change is +0.10 pp, not -0.07 pp. The corrected half-BIL screen is documented in research/DGS10_H15_RELEASE_TIMING_CORRECTION_2026-12-15.md. The corrected 2x2 ablation uses the same convention (run 49565263891). Do not use the earlier one-calendar-day mapping or its first combined run 49564789551.
