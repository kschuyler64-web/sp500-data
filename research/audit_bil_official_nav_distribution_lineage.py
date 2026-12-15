#!/usr/bin/env python3
"""Audit Yahoo BIL market-price inputs against official SSGA NAV and distribution files."""
import argparse, hashlib, json, os
import numpy as np
import pandas as pd

SPLIT_DATE=pd.Timestamp("2017-11-30")

def read_nav(path):
    d=pd.read_excel(path,sheet_name="navhist",header=3)
    d["date"]=pd.to_datetime(d["Date"],format="%d-%b-%Y",errors="coerce")
    d["nav"]=pd.to_numeric(d["NAV"],errors="coerce")
    d=d.dropna(subset=["date","nav"]).sort_values("date")
    if d.date.duplicated().any():raise ValueError("Duplicate SSGA NAV dates")
    return d.set_index("date")[["nav"]]

def read_official_distributions(path):
    d=pd.read_excel(path,sheet_name="dividend")
    d=d[d["TICKER"].astype(str).str.upper()=="BIL"].copy()
    d["date"]=pd.to_datetime(d["EX-DATE"],errors="coerce")
    for c in ["DIVIDEND ($)","SHORT TERM CAPITAL GAIN ($)","LONG TERM CAPITAL GAIN ($)"]:
        d[c]=pd.to_numeric(d[c].astype(str).str.replace(",","",regex=False).str.strip(),errors="coerce").fillna(0.0)
    d["distribution_raw"]=d[["DIVIDEND ($)","SHORT TERM CAPITAL GAIN ($)","LONG TERM CAPITAL GAIN ($)"]].sum(axis=1)
    d=d.dropna(subset=["date"]).sort_values("date")
    if d.date.duplicated().any():raise ValueError("Duplicate BIL ex-dates in official SSGA workbook")
    d["split_factor_to_yahoo_basis"]=np.where(d.date<SPLIT_DATE,2.0,1.0)
    d["distribution_yahoo_basis"]=d.distribution_raw*d.split_factor_to_yahoo_basis
    return d.set_index("date")

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--nav-xlsx",required=True)
    ap.add_argument("--distribution-xlsx",required=True)
    ap.add_argument("--yahoo-csv",required=True)
    ap.add_argument("--ledger-csv",required=True)
    ap.add_argument("--out",default="bil_ssga_nav_audit")
    a=ap.parse_args();os.makedirs(a.out,exist_ok=True)
    nav=read_nav(a.nav_xlsx)
    official=read_official_distributions(a.distribution_xlsx)
    y=pd.read_csv(a.yahoo_csv)
    y["date"]=pd.to_datetime(y.date)
    for c in ["open","close","adj_close"]:
        y[c]=pd.to_numeric(y[c],errors="coerce")
    if y.date.duplicated().any():raise ValueError("Duplicate Yahoo BIL dates")
    y=y.set_index("date").sort_index()
    ledger=pd.read_csv(a.ledger_csv)
    ledger["date"]=pd.to_datetime(ledger.date)
    ledger["distribution_raw"]=pd.to_numeric(ledger.distribution_raw,errors="coerce")
    ledger["split_factor_to_yahoo_basis"]=pd.to_numeric(ledger.split_factor_to_yahoo_basis,errors="coerce")
    ledger["ssga_distribution_split_adjusted"]=pd.to_numeric(ledger.ssga_distribution_split_adjusted,errors="coerce")
    if ledger.date.duplicated().any():raise ValueError("Duplicate dates in repository BIL ledger")
    ledger=ledger.set_index("date").sort_index()

    # Verify the two-for-one historical share-basis adjustment from SSGA NAV vs Yahoo close.
    common=nav.join(y,how="inner")
    factor=pd.Series(np.where(common.index<SPLIT_DATE,2.0,1.0),index=common.index)
    common["nav_yahoo_basis"]=common.nav*factor
    common["premium_discount"]=common.close/common.nav_yahoo_basis-1.0
    common["distribution_yahoo_basis"]=official["distribution_yahoo_basis"].reindex(common.index).fillna(0.0)
    common["nav_total_return"]=(common.nav_yahoo_basis+common.distribution_yahoo_basis)/common.nav_yahoo_basis.shift(1)-1.0
    common["yahoo_close_total_return"]=(common.close+common.distribution_yahoo_basis)/common.close.shift(1)-1.0
    common["yahoo_adj_close_return"]=common.adj_close/common.adj_close.shift(1)-1.0
    common["market_vs_nav_return_diff_bps"]=(common.yahoo_close_total_return-common.nav_total_return)*10000
    common["adj_vs_nav_return_diff_bps"]=(common.yahoo_adj_close_return-common.nav_total_return)*10000
    common.to_csv(os.path.join(a.out,"daily_nav_price_total_return_comparison.csv"))

    # Distribution reconciliation: raw SSGA workbook amount vs repository ledger.
    dist=official[["distribution_raw","split_factor_to_yahoo_basis","distribution_yahoo_basis"]].join(
        ledger[["distribution_raw","split_factor_to_yahoo_basis","ssga_distribution_split_adjusted","distribution_override"]],
        how="outer",lsuffix="_official",rsuffix="_ledger")
    dist["raw_amount_diff"]=dist.distribution_raw_ledger-dist.distribution_raw_official
    dist["split_adjusted_amount_diff"]=dist.ssga_distribution_split_adjusted-dist.distribution_yahoo_basis
    dist["split_factor_match"]=dist.split_factor_to_yahoo_basis_ledger.eq(dist.split_factor_to_yahoo_basis_official)
    dist.to_csv(os.path.join(a.out,"distribution_reconciliation.csv"))

    # Date coverage and split diagnostics.
    nav_only=nav.index.difference(y.index)
    yahoo_only=y.index.difference(nav.index)
    ledger_dates=set(ledger.index)
    official_dates=set(official.index)
    dist_only_ledger=sorted(ledger_dates-official_dates)
    dist_only_official=sorted(official_dates-ledger_dates)
    pre=common.loc[common.index<SPLIT_DATE,"close"]/common.loc[common.index<SPLIT_DATE,"nav"]
    post=common.loc[common.index>=SPLIT_DATE,"close"]/common.loc[common.index>=SPLIT_DATE,"nav"]
    prem=common.premium_discount.dropna()
    def stats(s):
        return {"count":int(s.count()),"mean":float(s.mean()),"median":float(s.median()),
                "std":float(s.std()),"p01":float(s.quantile(.01)),"p05":float(s.quantile(.05)),
                "p95":float(s.quantile(.95)),"p99":float(s.quantile(.99)),
                "min":float(s.min()),"max":float(s.max())}
    navr=common.nav_total_return.dropna()
    yclose=common.yahoo_close_total_return.dropna()
    yadj=common.yahoo_adj_close_return.dropna()
    def return_comparison(a1,b1):
        z=pd.concat([a1.rename("a"),b1.rename("b")],axis=1).dropna()
        diff=(z.a-z.b)
        return {"overlap":len(z),"correlation":float(z.a.corr(z.b)),
                "mean_abs_diff_bps":float(diff.abs().mean()*10000),
                "p95_abs_diff_bps":float(diff.abs().quantile(.95)*10000),
                "max_abs_diff_bps":float(diff.abs().max()*10000),
                "cumulative_multiple_a":float((1+z.a).prod()),
                "cumulative_multiple_b":float((1+z.b).prod()),
                "cumulative_multiple_diff":float((1+z.a).prod()-(1+z.b).prod())}
    official_split_mismatch=int((dist.split_factor_match==False).sum())
    raw_diff=dist.raw_amount_diff.dropna()
    split_diff=dist.split_adjusted_amount_diff.dropna()
    summary={
      "sources":{
        "ssga_nav_sha256":hashlib.sha256(open(a.nav_xlsx,"rb").read()).hexdigest(),
        "ssga_distribution_workbook_sha256":hashlib.sha256(open(a.distribution_xlsx,"rb").read()).hexdigest(),
        "yahoo_bil_ohlc_sha256":hashlib.sha256(open(a.yahoo_csv,"rb").read()).hexdigest(),
        "repository_distribution_ledger_sha256":hashlib.sha256(open(a.ledger_csv,"rb").read()).hexdigest()},
      "coverage":{"ssga_nav_rows":len(nav),"yahoo_rows":len(y),"overlap_rows":len(common),
        "ssga_nav_only_dates":[str(x.date()) for x in nav_only],
        "yahoo_only_dates":[str(x.date()) for x in yahoo_only],
        "nav_start":str(nav.index.min().date()),"nav_end":str(nav.index.max().date()),
        "yahoo_start":str(y.index.min().date()),"yahoo_end":str(y.index.max().date())},
      "split":{"inferred_split_date":str(SPLIT_DATE.date()),
        "median_yahoo_to_unadjusted_nav_ratio_pre_split":float(pre.median()),
        "median_yahoo_to_unadjusted_nav_ratio_post_split":float(post.median()),
        "ledger_official_split_factor_mismatches":official_split_mismatch},
      "premium_discount_after_split_adjustment":stats(prem),
      "premium_counts":{"abs_gt_0_10pct":int((prem.abs()>.001).sum()),
        "abs_gt_0_25pct":int((prem.abs()>.0025).sum()),
        "abs_gt_0_50pct":int((prem.abs()>.005).sum()),
        "max_premium_date":str(prem.idxmax().date()),"max_premium":float(prem.max()),
        "max_discount_date":str(prem.idxmin().date()),"max_discount":float(prem.min())},
      "distribution_reconciliation":{"official_bil_distribution_rows":len(official),
        "ledger_rows":len(ledger),"official_only_dates":[str(x.date()) for x in dist_only_official],
        "ledger_only_dates":[str(x.date()) for x in dist_only_ledger],
        "raw_amount_max_abs_diff":float(raw_diff.abs().max()) if len(raw_diff) else None,
        "split_adjusted_amount_max_abs_diff":float(split_diff.abs().max()) if len(split_diff) else None,
        "raw_amount_exact_matches_within_1e_6":int((raw_diff.abs()<=1e-6).sum()),
        "split_adjusted_exact_matches_within_1e_6":int((split_diff.abs()<=1e-6).sum()),
        "repository_distribution_overrides":int(ledger.distribution_override.fillna(False).astype(bool).sum())},
      "daily_return_comparison":{"yahoo_close_plus_distribution_vs_ssga_nav_plus_distribution":return_comparison(yclose,navr),
        "yahoo_adjusted_close_vs_ssga_nav_total_return":return_comparison(yadj,navr)},
      "latest":{"date":str(common.index[-1].date()),"ssga_nav":float(common.nav.iloc[-1]),
        "nav_yahoo_share_basis":float(common.nav_yahoo_basis.iloc[-1]),
        "yahoo_close":float(common.close.iloc[-1]),
        "premium_discount":float(common.premium_discount.iloc[-1])}
    }
    with open(os.path.join(a.out,"audit_summary.json"),"w") as f:json.dump(summary,f,indent=2)
    # Annual premium and return comparison diagnostics.
    annual=common.groupby(common.index.year).agg(
      sessions=("close","count"),mean_premium=("premium_discount","mean"),
      median_premium=("premium_discount","median"),max_abs_premium=("premium_discount",lambda s:s.abs().max()),
      nav_total_return=("nav_total_return",lambda s:(1+s.dropna()).prod()-1),
      yahoo_market_total_return=("yahoo_close_total_return",lambda s:(1+s.dropna()).prod()-1),
      yahoo_adj_close_return=("yahoo_adj_close_return",lambda s:(1+s.dropna()).prod()-1))
    annual.to_csv(os.path.join(a.out,"annual_nav_price_comparison.csv"))
    outliers=common.loc[common.premium_discount.abs()>.0025,["nav","nav_yahoo_basis","close","premium_discount",
        "nav_total_return","yahoo_close_total_return","yahoo_adj_close_return"]]
    outliers.to_csv(os.path.join(a.out,"premium_discount_outliers_gt_25bps.csv"))
    print(json.dumps(summary,indent=2))
if __name__=="__main__":main()
