#!/usr/bin/env python3
"""Portfolio comparison of frozen monthly Candidate A vs daily/weekly ratio timing variants."""
import argparse, os
import numpy as np
import pandas as pd

def calendar_momentum(series, months=10):
    idx=series.index
    out=[]
    for date in idx:
        target=date-pd.DateOffset(months=months)
        j=idx.searchsorted(target,side="right")-1
        out.append(np.nan if j<0 else series.loc[date]/series.iloc[j]-1)
    return pd.Series(out,index=idx,dtype=float)

def persistent_state(state,n):
    out=pd.Series(np.nan,index=state.index,dtype=float)
    for i in range(n-1,len(state)):
        window=state.iloc[i-n+1:i+1]
        if window.notna().all() and (window==window.iloc[-1]).all():
            out.iloc[i]=int(window.iloc[-1])
    return out

def transitions(state,label):
    x=state.dropna()
    previous=x.shift(1)
    changed=x[(x!=previous)&previous.notna()]
    return pd.DataFrame({"method":label,"signal_date":changed.index,
        "from":previous.loc[changed.index].astype(int).values,
        "to":changed.astype(int).values})

def run_portfolio(name,signal,frequency,dates,close,adj_open,cost_bps):
    weights={"SPY":1.0,"IEF":0.0,"XLP":0.0}
    wealth=100000.0
    returns=[]; equity=[]; daily_rows=[]
    changes=0; turnover_total=0.0
    signal_map=(dict(zip(signal.index.to_period("M"),signal.values))
                if frequency=="monthly" else signal.dropna().to_dict())
    for i,date in enumerate(dates):
        if i==0:
            equity.append(wealth); returns.append(0.0)
            daily_rows.append({"date":date,"strategy":name,"daily_return":0.0,
                "equity":wealth,"drawdown":0.0,**{f"{k}_weight":v for k,v in weights.items()}})
            continue
        previous_date=dates[i-1]
        target=weights.copy()
        if frequency=="monthly":
            if date.to_period("M")!=previous_date.to_period("M"):
                state=signal_map.get(previous_date.to_period("M"),np.nan)
                if pd.notna(state):
                    target={"SPY":1.0,"IEF":0.0,"XLP":0.0} if bool(state) else {"SPY":0.0,"IEF":0.75,"XLP":0.25}
        else:
            state=signal_map.get(previous_date,np.nan)
            if pd.notna(state):
                target={"SPY":1.0,"IEF":0.0,"XLP":0.0} if bool(state) else {"SPY":0.0,"IEF":0.75,"XLP":0.25}
        turnover=sum(abs(target[k]-weights[k]) for k in weights)
        if turnover>1e-12: changes+=1
        turnover_total+=turnover
        gap=sum(weights[t]*(adj_open.loc[date,t]/close.loc[previous_date,t]-1) for t in weights)
        intraday=sum(target[t]*(close.loc[date,t]/adj_open.loc[date,t]-1) for t in target)
        cost=turnover*cost_bps/10000.0
        day_return=(1+gap)*(1-cost)*(1+intraday)-1
        wealth*=1+day_return
        returns.append(day_return); equity.append(wealth)
        weights=target
        daily_rows.append({"date":date,"strategy":name,"daily_return":day_return,
            "equity":wealth,"drawdown":np.nan,**{f"{k}_weight":v for k,v in weights.items()}})
    idx=pd.DatetimeIndex(dates)
    r=pd.Series(returns,index=idx); e=pd.Series(equity,index=idx)
    dd=e/e.cummax()-1
    years=(idx[-1]-idx[0]).days/365.25
    spy_ret=close.SPY.pct_change().fillna(0.0)
    up=spy_ret>0; down=spy_ret<0
    row={
      "strategy":name,"start":str(idx[0].date()),"end":str(idx[-1].date()),
      "observations":len(r),"ending_value":float(e.iloc[-1]),
      "CAGR":float((e.iloc[-1]/100000.0)**(1/years)-1),
      "max_drawdown":float(dd.min()),
      "volatility":float(r.std(ddof=1)*np.sqrt(252)),
      "Sharpe_rf0":float(r.mean()/r.std(ddof=1)*np.sqrt(252)),
      "turnover":float(turnover_total),"allocation_changes":int(changes),
      "upside_participation_pct":float(100*r[up].mean()/spy_ret[up].mean()),
      "downside_participation_pct":float(100*r[down].mean()/spy_ret[down].mean()),
      "cost_bps_per_traded_side":cost_bps
    }
    daily=pd.DataFrame(daily_rows)
    daily["drawdown"]=dd.values
    return row,daily

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--prices",required=True)
    ap.add_argument("--start",default="2007-01-01")
    ap.add_argument("--end",default="2026-12-03")
    ap.add_argument("--cost-bps",type=float,default=5.0)
    ap.add_argument("--out",default="daily_weekly_timing_output")
    args=ap.parse_args()
    os.makedirs(args.out,exist_ok=True)
    raw=pd.read_csv(args.prices,parse_dates=["date"])
    raw=raw[raw.ticker.isin(["SPY","XLU","IEF","XLP"])].copy()
    raw=raw[(raw.date>=pd.Timestamp(args.start))&(raw.date<=pd.Timestamp(args.end))]
    raw["adj_open"]=raw.open*raw.adj_close/raw.close
    close=raw.pivot(index="date",columns="ticker",values="adj_close").sort_index()
    adj_open=raw.pivot(index="date",columns="ticker",values="adj_open").sort_index()
    required=["SPY","XLU","IEF","XLP"]
    if close[required].isna().any().any() or adj_open[["SPY","IEF","XLP"]].isna().any().any():
        raise RuntimeError("Missing required daily price rows; do not forward-fill.")
    dates=close[required].dropna().index.intersection(adj_open[["SPY","IEF","XLP"]].dropna().index)
    close=close.loc[dates]; adj_open=adj_open.loc[dates]
    ratio=(close.SPY/close.XLU).dropna()

    daily_raw=(calendar_momentum(ratio)>0).where(calendar_momentum(ratio).notna())
    daily5=persistent_state(daily_raw,5)
    month_ratio=ratio.resample("ME").last()
    month_momentum=month_ratio/month_ratio.shift(10)-1
    monthly=(month_momentum>0).where(month_momentum.notna())
    weekly_ratio=ratio.groupby(pd.Grouper(freq="W-FRI")).tail(1)
    week_ends=pd.Series(weekly_ratio.index.to_period("W-FRI").map(lambda p:p.end_time.normalize()),index=weekly_ratio.index)
    weekly_ratio=weekly_ratio.loc[week_ends<=pd.Timestamp(args.end)]
    weekly_raw=(calendar_momentum(weekly_ratio)>0).where(calendar_momentum(weekly_ratio).notna())
    weekly2=persistent_state(weekly_raw,2)

    methods={
      "daily_raw":daily_raw,"daily_5_session_confirm":daily5,
      "weekly_raw":weekly_raw,"weekly_2_week_confirm":weekly2
    }
    monthly_events=transitions(monthly,"monthly")
    freq_rows=[]; transition_rows=[]
    for name,state in methods.items():
        tr=transitions(state,name)
        tr["month_end_state"]=[monthly.get(d.to_period("M").to_timestamp("M"),np.nan) for d in tr.signal_date]
        tr["confirmed_by_same_month_end"]=tr["to"]==tr["month_end_state"]
        tr["execution_date"]=[dates[dates.searchsorted(d,side="right")] if dates.searchsorted(d,side="right")<len(dates) else pd.NaT for d in tr.signal_date]
        leads=[]
        for _,event in monthly_events.iterrows():
            month_start=event.signal_date.to_period("M").to_timestamp()
            candidates=tr[(tr.signal_date>=month_start)&(tr.signal_date<=event.signal_date)&(tr["to"]==event["to"])]
            if not candidates.empty: leads.append((event.signal_date-candidates.signal_date.iloc[0]).days)
        freq_rows.append({
          "method":name,"transitions_total":len(tr),
          "risk_on_to_defensive_transitions":int((tr["to"]==0).sum()),
          "defensive_to_risk_on_transitions":int((tr["to"]==1).sum()),
          "unconfirmed_by_same_month_end":int((~tr.confirmed_by_same_month_end).sum()),
          "same_month_end_confirmation_rate_pct":round(100*tr.confirmed_by_same_month_end.mean(),2),
          "monthly_transitions_anticipated":len(leads),
          "monthly_transitions_total":len(monthly_events),
          "median_calendar_days_early":float(np.median(leads)) if leads else np.nan,
          "mean_calendar_days_early":float(np.mean(leads)) if leads else np.nan
        })
        transition_rows.append(tr)
    freq=pd.DataFrame(freq_rows)
    freq.to_csv(os.path.join(args.out,"frequency_comparison_summary.csv"),index=False)
    pd.concat(transition_rows,ignore_index=True).to_csv(os.path.join(args.out,"daily_weekly_transition_ledger.csv"),index=False)

    strategies=[
      ("monthly_control",monthly,"monthly"),
      ("daily_5_session_confirm",daily5,"daily"),
      ("weekly_2_week_confirm",weekly2,"weekly")
    ]
    summaries=[]; daily_ledgers=[]
    for name,signal,frequency in strategies:
        row,daily=run_portfolio(name,signal,frequency,dates,close,adj_open,args.cost_bps)
        summaries.append(row); daily_ledgers.append(daily)
    pd.DataFrame(summaries).to_csv(os.path.join(args.out,"portfolio_comparison_summary.csv"),index=False)
    pd.concat(daily_ledgers,ignore_index=True).to_csv(os.path.join(args.out,"daily_equity_comparison.csv"),index=False)
    print("FREQUENCY DIAGNOSTIC")
    print(freq.to_string(index=False))
    print("\nPORTFOLIO COMPARISON")
    print(pd.DataFrame(summaries).to_string(index=False))

if __name__=="__main__":
    main()
