#!/usr/bin/env python3
"""Build an auditable BIL cashflow ledger with SSGA ex/record/payable dates."""
import argparse
from pathlib import Path
import pandas as pd

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--distribution-xlsx",required=True)
    ap.add_argument("--bil-ledger",required=True)
    ap.add_argument("--out",required=True)
    a=ap.parse_args()
    wb=pd.read_excel(a.distribution_xlsx,sheet_name="dividend")
    x=wb.loc[wb["TICKER"].astype(str).str.upper().eq("BIL")].copy()
    for c in ["EX-DATE","RECORD DATE","PAYABLE DATE"]:
        x[c]=pd.to_datetime(x[c],errors="coerce")
    amount_cols=["DIVIDEND ($)","SHORT TERM CAPITAL GAIN ($)","LONG TERM CAPITAL GAIN ($)"]
    for c in amount_cols:x[c]=pd.to_numeric(x[c],errors="coerce").fillna(0.0)
    x["official_raw_amount"]=x[amount_cols].sum(axis=1)
    x=x.rename(columns={"EX-DATE":"ex_date","RECORD DATE":"record_date","PAYABLE DATE":"payable_date"})
    x=x[["ex_date","record_date","payable_date","official_raw_amount"]].sort_values("ex_date")
    if x[["ex_date","record_date","payable_date"]].isna().any().any():raise ValueError("Missing SSGA BIL ex/record/payable date")
    if x.ex_date.duplicated().any():raise ValueError("Duplicate SSGA BIL ex-date")
    ledger=pd.read_csv(a.bil_ledger,parse_dates=["date"])
    ledger=ledger.rename(columns={"date":"ex_date"})
    if ledger.ex_date.duplicated().any():raise ValueError("Duplicate BIL ledger ex-date")
    m=x.merge(ledger,on="ex_date",how="outer",indicator=True,validate="one_to_one")
    if not m._merge.eq("both").all():
        raise ValueError("BIL SSGA workbook and reconciled ledger ex-date coverage differs: "+str(m[m._merge!="both"][["ex_date","_merge"]].to_dict("records")))
    m["distribution_override"]=m["distribution_override"].astype(bool)\n    m["date_override"]=False
    raw_diff=(m.official_raw_amount-m.distribution_raw).abs()
    bad=(raw_diff>0.000001)&(~m.distribution_override)
    if bad.any():raise ValueError("Unexpected raw distribution mismatch: "+str(m.loc[bad,["ex_date","official_raw_amount","distribution_raw"]].to_dict("records")))
    if int(m.distribution_override.sum())!=1 or not bool(m.loc[m.distribution_override,"ex_date"].eq(pd.Timestamp("2022-03-01")).all()):
        raise ValueError("Expected exactly one flagged 2022-03-01 override")
    # The SSGA workbook contains a copied February 2008 record/payable date on
    # the March 3, 2008 ex-date row. Independent histories corroborate record
    # date 2008-03-05 and payable date 2008-03-11.
    date_mask=m.ex_date.eq(pd.Timestamp("2008-03-03"))
    if int(date_mask.sum())!=1: raise ValueError("Expected one 2008-03-03 BIL distribution row")
    if not (m.loc[date_mask,"record_date"].iloc[0]==pd.Timestamp("2008-02-05") and
            m.loc[date_mask,"payable_date"].iloc[0]==pd.Timestamp("2008-02-11")):
        raise ValueError("Unexpected source dates for 2008-03-03 BIL date correction")
    m.loc[date_mask,"record_date"]=pd.Timestamp("2008-03-05")
    m.loc[date_mask,"payable_date"]=pd.Timestamp("2008-03-11")
    m.loc[date_mask,"date_override"]=True
    m["amount_as_traded"]=m["distribution_raw"]
    m.loc[m.distribution_override,"amount_as_traded"]=(
        m.loc[m.distribution_override,"ssga_distribution_split_adjusted"]/
        m.loc[m.distribution_override,"split_factor_to_yahoo_basis"])
    m["amount_split_adjusted"]=m["ssga_distribution_split_adjusted"]
    m["share_basis_factor_to_split_adjusted"]=m["split_factor_to_yahoo_basis"]
    m["ticker"]="BIL"
    m["evidence_status"]="ISSUER_OFFICIAL"\n    m.loc[m.date_override,"evidence_status"]="ISSUER_AMOUNT_SECONDARY_DATE_CORRECTION"
    m.loc[m.distribution_override,"evidence_status"]="CORROBORATED_OVERRIDE"
    m["source"]="State Street SSGA historical distribution workbook"\n    m.loc[m.date_override,"source"]="SSGA amount/ex-date; record/payable date corrected from copied workbook row using independent dividend histories"
    m.loc[m.distribution_override,"source"]="SSGA workbook zero row; override corroborated by Yahoo and DivTrkr"
    m["audit_note"]="Issuer ex-date, record date, payable date, and raw distribution; split-adjusted to Yahoo current-share basis."\n    m.loc[m.date_override,"audit_note"]="SSGA workbook row repeats February 5/11 dates on March 3 ex-date. Corrected to March 5 record / March 11 payable, corroborated by TradersUnion, FinanceCharts, and DividendSpot; amounts remain issuer workbook values."
    m.loc[m.distribution_override,"audit_note"]="SSGA workbook row is zero; $0.022 override is separately flagged and corroborated by Yahoo and DivTrkr; one vendor lists $0.0215."
    out=m[["ticker","ex_date","record_date","payable_date","amount_as_traded",
           "share_basis_factor_to_split_adjusted","amount_split_adjusted",
           "evidence_status","source","audit_note","official_raw_amount",
           "distribution_override","date_override"]].sort_values("ex_date")
    if len(out)!=234:raise ValueError(f"Expected 234 BIL distributions, found {len(out)}")
    if out.payable_date.isna().any():raise ValueError("Missing BIL payable date")
    if (out.payable_date<out.ex_date).any():raise ValueError("BIL payable date before ex-date")
    Path(a.out).parent.mkdir(parents=True,exist_ok=True)
    out.to_csv(a.out,index=False,float_format="%.10g")
    print("BIL cashflow ledger rows:",len(out))
    print("Date range:",out.ex_date.min().date(),out.ex_date.max().date())
    print("Amount override rows:",int(out.distribution_override.sum()))\n    print("Date correction rows:",int(out.date_override.sum()))
    print("Latest rows:",out.tail(3).to_string(index=False))
if __name__=="__main__":main()
