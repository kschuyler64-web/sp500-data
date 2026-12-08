#!/usr/bin/env python3
"""Reproduce daily/weekly frequency diagnostics for frozen Candidate A's SPY/XLU ratio."""
import argparse
import numpy as np
import pandas as pd

def calendar_momentum(series, months=10):
    idx=series.index
    out=[]
    for d in idx:
        target=d-pd.DateOffset(months=months)
        j=idx.searchsorted(target,side="right")-1
        out.append(np.nan if j<0 else series.loc[d]/series.iloc[j]-1)
    return pd.Series(out,index=idx,dtype=float)

def transitions(state, label):
    x=state.dropna()
    prev=x.shift(1)
    z=x[(x!=prev)&prev.notna()]
    out=pd.DataFrame({"method":label,"signal_date":z.index,
                      "from":prev.loc[z.index].astype(int).values,
                      "to":z.astype(int).values})
    return out

def persistent_state(state,n):
    out=pd.Series(np.nan,index=state.index,dtype=float)
    for i in range(n-1,len(state)):
        w=state.iloc[i-n+1:i+1]
        if w.notna().all() and (w==w.iloc[-1]).all():
            out.iloc[i]=int(w.iloc[-1])
    return out

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--prices",required=True)
    ap.add_argument("--start",default="2007-01-01")
    ap.add_argument("--summary",default="frequency_comparison_summary.csv")
    ap.add_argument("--transitions",default="daily_weekly_transition_ledger.csv")
    a=ap.parse_args()
    d=pd.read_csv(a.prices,parse_dates=["date"])
    px=d.pivot(index="date",columns="ticker",values="adj_close").sort_index()
    ratio=(px["SPY"]/px["XLU"]).dropna()
    ratio=ratio.loc[ratio.index>=pd.Timestamp(a.start)]
    daily_raw=(calendar_momentum(ratio)>0).where(calendar_momentum(ratio).notna())
    month_ratio=ratio.resample("ME").last()
    month_mom=month_ratio/month_ratio.shift(10)-1
    monthly=(month_mom>0).where(month_mom.notna())
    weekly_ratio=ratio.groupby(pd.Grouper(freq="W-FRI")).last().dropna()
    weekly_mom=calendar_momentum(weekly_ratio)
    weekly_raw=(weekly_mom>0).where(weekly_mom.notna())
    states={
      "daily_raw":daily_raw,
      "daily_5_session_confirm":persistent_state(daily_raw,5),
      "weekly_raw":weekly_raw,
      "weekly_2_week_confirm":persistent_state(weekly_raw,2)
    }
    monthly_tr=transitions(monthly,"monthly")
    summary=[]; ledgers=[]
    for name,state in states.items():
        tr=transitions(state,name)
        tr["month_end_state"]=[monthly.get(x.to_period("M").to_timestamp("M"),np.nan) for x in tr.signal_date]
        tr["confirmed_by_same_month_end"]=tr["to"]==tr["month_end_state"]
        summary.append({
          "method":name,"transitions_total":len(tr),
          "risk_on_to_defensive":int((tr["to"]==0).sum()),
          "defensive_to_risk_on":int((tr["to"]==1).sum()),
          "unconfirmed_by_same_month_end":int((~tr.confirmed_by_same_month_end).sum()),
          "confirmation_rate_pct":100*tr.confirmed_by_same_month_end.mean()
        })
        ledgers.append(tr)
    pd.DataFrame(summary).to_csv(a.summary,index=False)
    pd.concat(ledgers,ignore_index=True).to_csv(a.transitions,index=False)
    print(pd.DataFrame(summary).to_string(index=False))
    print("Monthly transitions:",len(monthly_tr))

if __name__=="__main__":
    main()
