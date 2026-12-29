#!/usr/bin/env python3
"""Portfolio-level challenger tests for leading event-centered money-flow signals.
Settled Candidate A/B baselines are reconstructed from the daily state context.
No settled rule or live allocation is changed.
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd

O=Path("output")
ctx=pd.read_csv(O/"event_state_context_panel.csv",parse_dates=["date"]).set_index("date").sort_index()
start=pd.Timestamp("2007-01-01")
ctx=ctx.loc[ctx.index>=start].copy()
assets=["SPY","QQQ","IEF","XLP"]
for a in assets:
    for suffix in ["adj_open","adj_close"]:
        col=a.lower()+"_"+suffix
        if col not in ctx.columns: raise RuntimeError(f"Missing adjusted price field {col}")
dates=ctx.index
n=len(ctx)
base=ctx.base_risk_on_bool.fillna(False).astype(bool).to_numpy()
early=ctx.early_entry_active.fillna(False).astype(bool).to_numpy()
qlead=ctx.qqq_lead_bool.fillna(False).astype(bool).to_numpy()
# Compute 3-session persistence conditions using only completed closes.
ctx["trin5_change5"]=ctx.trin_sp500_5d-ctx.trin_sp500_5d.shift(5)
def persist(series, comparator):
    s=comparator(series).fillna(False).astype(int)
    return s.rolling(3,min_periods=3).sum().eq(3).fillna(False).to_numpy()
updown_confirm=persist(ctx.up_down_ratio_5d,lambda x:x>1.0)
trin_exit_confirm=persist(ctx.trin5_change5,lambda x:x>0.0)
trin_improve_confirm=persist(ctx.trin5_change5,lambda x:x<0.0)
trin10_confirm=persist(ctx.trin_sp500_10d,lambda x:x<1.0)
trin5_confirm=persist(ctx.trin_sp500_5d,lambda x:x<1.0)
netvol_confirm=persist(ctx.net_volume_share_10d,lambda x:x>0.0)
qqq_rel_cmf_mfi_confirm=persist(ctx.qqq_minus_spy_cmf20,lambda x:x>0.0) & persist(ctx.qqq_minus_spy_mfi14,lambda x:x>0.0)
qqq_trin_rel_confirm=trin5_confirm & qqq_rel_cmf_mfi_confirm
# Pair for monthly risk-on: up/down volume and positive SPY OBV slope.
updown_obv_confirm=persist(ctx.up_down_ratio_10d,lambda x:x>1.0) & persist(ctx.spy_obv_slope20_norm,lambda x:x>0.0)
# Number of trading sessions remaining through the last session of each month.
pos=np.arange(n)
periods=dates.to_period("M")
month_last=pd.Series(pos,index=dates).groupby(periods).transform("max").to_numpy()
sessions_to_month_end=month_last-pos
# Portfolio target weights: order SPY, QQQ, IEF, XLP.
def w(spy=0,qqq=0,ief=0,xlp=0):
    return np.array([spy,qqq,ief,xlp],dtype=float)
DEF=w(ief=.75,xlp=.25)
EARLY=w(spy=.5,ief=.375,xlp=.125)
SPY=w(spy=1)
QQQ=w(qqq=1)
def base_weights(model):
    out=np.zeros((n,4))
    for i in range(n):
        if base[i]:
            out[i]=SPY if model=="A" or not qlead[i] else QQQ
        elif early[i]:
            out[i]=EARLY
        else:
            out[i]=DEF
    return out
def weights_entry_flow_delay(model):
    out=np.zeros((n,4)); active=False
    for i in range(n):
        if base[i] or not early[i]:
            active=False
        elif i>0 and not active and updown_confirm[i-1]:
            active=True
        if base[i]:
            out[i]=SPY if model=="A" or not qlead[i] else QQQ
        elif early[i] and active:
            out[i]=EARLY
        else:
            out[i]=DEF
    return out
def weights_trin_early_exit(model):
    out=np.zeros((n,4)); exited=False
    for i in range(n):
        if base[i] or not early[i]:
            exited=False
        elif i>0 and not exited and early[i-1] and trin_exit_confirm[i-1]:
            exited=True
        if base[i]:
            out[i]=SPY if model=="A" or not qlead[i] else QQQ
        elif early[i] and not exited:
            out[i]=EARLY
        else:
            out[i]=DEF
    return out
def weights_trin_exit_reenter(model):
    out=np.zeros((n,4)); exited=False
    for i in range(n):
        if base[i] or not early[i]:
            exited=False
        else:
            if i>0 and not exited and early[i-1] and trin_exit_confirm[i-1]:
                exited=True
            elif i>0 and exited and early[i-1] and trin_improve_confirm[i-1]:
                exited=False
        if base[i]:
            out[i]=SPY if model=="A" or not qlead[i] else QQQ
        elif early[i] and not exited:
            out[i]=EARLY
        else:
            out[i]=DEF
    return out
def weights_entry_delay_plus_trin_exit(model):
    out=np.zeros((n,4)); active=False; exited=False
    for i in range(n):
        if base[i] or not early[i]:
            active=False; exited=False
        else:
            if i>0 and not active and updown_confirm[i-1]:
                active=True
            if i>0 and active and not exited and early[i-1] and trin_exit_confirm[i-1]:
                exited=True
        if base[i]:
            out[i]=SPY if model=="A" or not qlead[i] else QQQ
        elif early[i] and active and not exited:
            out[i]=EARLY
        else:
            out[i]=DEF
    return out
def weights_monthly_early(model,signal,window):
    out=np.zeros((n,4)); active=False; prior_period=None
    for i in range(n):
        period=dates[i].to_period("M")
        if period!=prior_period:
            active=False
            prior_period=period
        if base[i]:
            active=False
        elif early[i]:
            active=False
        elif i>0 and not active and sessions_to_month_end[i-1]<=window and dates[i-1].to_period("M")==period and signal[i-1]:
            active=True
        if base[i]:
            out[i]=SPY if model=="A" or not qlead[i] else QQQ
        elif early[i]:
            out[i]=EARLY
        elif active:
            out[i]=SPY if model=="A" or not qlead[i] else QQQ
        else:
            out[i]=DEF
    return out
def weights_B_monthly_QQQ_early(signal,window):
    out=np.zeros((n,4)); active=False; prior_period=None
    for i in range(n):
        period=dates[i].to_period("M")
        if period!=prior_period:
            active=False
            prior_period=period
        if base[i] or early[i]:
            active=False
        elif i>0 and not active and sessions_to_month_end[i-1]<=window and dates[i-1].to_period("M")==period and qlead[i-1] and signal[i-1]:
            active=True
        if base[i]:
            out[i]=QQQ if qlead[i] else SPY
        elif early[i]:
            out[i]=EARLY
        elif active:
            out[i]=QQQ
        else:
            out[i]=DEF
    return out
# Daily portfolio returns with previous-close -> current-open old weights, current-open -> current-close new weights.
price={}
for a in assets:
    price[a]={"open":pd.to_numeric(ctx[a.lower()+"_adj_open"],errors="coerce").to_numpy(float),
              "close":pd.to_numeric(ctx[a.lower()+"_adj_close"],errors="coerce").to_numpy(float)}
def simulate(weights):
    daily=np.zeros(n); turnover=np.zeros(n); costs=np.zeros(n)
    for i in range(n):
        nw=weights[i]
        if i==0:
            intraday=np.array([price[a]["close"][i]/price[a]["open"][i]-1 for a in assets])
            daily[i]=np.nansum(nw*intraday)
            continue
        ow=weights[i-1]
        overnight=np.array([price[a]["open"][i]/price[a]["close"][i-1]-1 for a in assets])
        intraday=np.array([price[a]["close"][i]/price[a]["open"][i]-1 for a in assets])
        onret=float(np.nansum(ow*overnight))
        idret=float(np.nansum(nw*intraday))
        turnover[i]=float(np.abs(nw-ow).sum())
        costs[i]=0.0005*turnover[i]
        daily[i]=(1+onret)*(1-costs[i])*(1+idret)-1
    equity=100000*np.cumprod(1+daily)
    peak=np.maximum.accumulate(equity)
    dd=equity/peak-1
    years=len(daily)/252
    cagr=(equity[-1]/100000)**(1/years)-1 if years>0 else np.nan
    vol=float(np.nanstd(daily,ddof=1)*np.sqrt(252))
    sharpe=float(np.nanmean(daily)/np.nanstd(daily,ddof=1)*np.sqrt(252)) if np.nanstd(daily,ddof=1)>0 else np.nan
    return {"ending_value":equity[-1],"CAGR":cagr,"max_drawdown":float(np.nanmin(dd)),
            "annualized_volatility":vol,"Sharpe_rf0":sharpe,
            "total_turnover":float(turnover.sum()),"total_cost_bps":float(costs.sum()*10000),
            "allocation_transitions":int((turnover>1e-9).sum()),
            "time_SPY_pct":float(weights[:,0].mean()*100),
            "time_QQQ_pct":float(weights[:,1].mean()*100),
            "time_defensive_pct":float((weights[:,2]+weights[:,3]).mean()*100),
            "time_early_sleeve_pct":float(((weights[:,0]>.49)&(weights[:,0]<.51)&(weights[:,2]>.3)).mean()*100)}
def bench_weights(asset):
    z=np.zeros((n,4)); z[:,assets.index(asset)]=1
    return z
tests={}
for model in ["A","B"]:
    tests[f"Candidate_{model}_baseline"]=base_weights(model)
    tests[f"Candidate_{model}_early_entry_flow_delay"]=weights_entry_flow_delay(model)
    tests[f"Candidate_{model}_TRIN_early_exit"]=weights_trin_early_exit(model)
    tests[f"Candidate_{model}_TRIN_exit_reenter"]=weights_trin_exit_reenter(model)
    tests[f"Candidate_{model}_combined_entry_delay_TRIN_exit"]=weights_entry_delay_plus_trin_exit(model)
# Monthly risk-on early entries: 15-session window for TRIN10 and breadth/OBV pair.
tests["Candidate_A_monthly_early_TRIN10"]=weights_monthly_early("A",trin10_confirm,15)
tests["Candidate_A_monthly_early_updown_OBV"]=weights_monthly_early("A",updown_obv_confirm,15)
# Candidate B direct QQQ pre-entry tests: 10-session window, prior monthly QQQ leadership required.
tests["Candidate_B_monthly_early_QQQ_TRIN5"]=weights_B_monthly_QQQ_early(trin5_confirm,10)
tests["Candidate_B_monthly_early_QQQ_netvolume10"]=weights_B_monthly_QQQ_early(netvol_confirm,10)
tests["Candidate_B_monthly_early_QQQ_relative_CMF_MFI"]=weights_B_monthly_QQQ_early(qqq_rel_cmf_mfi_confirm,10)
tests["Candidate_B_monthly_early_QQQ_TRIN5_relative_CMF_MFI"]=weights_B_monthly_QQQ_early(qqq_trin_rel_confirm,20)
# Combined best simple overlays.
# Apply monthly early overlay to A after early-exit state for combined candidate.
wa=weights_trin_early_exit("A")
# Preserve the early-exit result, but allow pre-month-end SPY entry only when base defensive and no early sleeve.
early_month=weights_monthly_early("A",trin10_confirm,15)
mask=(~base)&(~early)
wa[mask]=early_month[mask]
tests["Candidate_A_combined_TRIN_exit_plus_monthly_TRIN10"]=wa
# Benchmarks.
tests["Buy_hold_SPY"]=bench_weights("SPY")
tests["Buy_hold_QQQ"]=bench_weights("QQQ")
rows=[]
for name,weights in tests.items():
    m=simulate(weights)
    m.update({"model_variant":name,"start_date":str(dates[0].date()),"end_date":str(dates[-1].date()),"sessions":n})
    rows.append(m)
pd.DataFrame(rows).to_csv(O/"money_flow_portfolio_challenger_metrics.csv",index=False)
# Preserve daily weights and returns for audit.
daily_rows=[]
for name,weights in tests.items():
    rets=simulate(weights)
    # recompute daily returns without retaining large intermediate state in the summary function
    r=np.zeros(n)
    for i in range(n):
        if i==0:
            intraday=np.array([price[a]["close"][i]/price[a]["open"][i]-1 for a in assets])
            r[i]=np.nansum(weights[i]*intraday)
        else:
            overnight=np.array([price[a]["open"][i]/price[a]["close"][i-1]-1 for a in assets])
            intraday=np.array([price[a]["close"][i]/price[a]["open"][i]-1 for a in assets])
            onret=float(np.nansum(weights[i-1]*overnight))
            idret=float(np.nansum(weights[i]*intraday))
            cost=0.0005*float(np.abs(weights[i]-weights[i-1]).sum())
            r[i]=(1+onret)*(1-cost)*(1+idret)-1
    eq=100000*np.cumprod(1+r)
    daily_rows.append(pd.DataFrame({"date":dates,"variant":name,"daily_return":r,"equity":eq,
                                    "SPY_weight":weights[:,0],"QQQ_weight":weights[:,1],
                                    "IEF_weight":weights[:,2],"XLP_weight":weights[:,3]}))
pd.concat(daily_rows,ignore_index=True).to_csv(O/"money_flow_portfolio_challenger_daily.csv",index=False)
print(pd.DataFrame(rows).to_string(index=False))
