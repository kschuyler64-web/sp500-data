#!/usr/bin/env python3
"""Create a point-in-time breadth + SPY + CBOE VIX signal/event-study panel.

This stage deliberately stops short of portfolio backtesting because the
published Parquet contains SPY but not BIL. It evaluates forward SPY total
returns after signal episodes; it does not claim those returns are portfolio
returns or drawdown savings from an allocation strategy.
"""
from __future__ import annotations
import argparse, json, urllib.request
from pathlib import Path
import duckdb
import numpy as np
import pandas as pd

VIX_URL = "https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv"

def rsi_wilder(s, period=14):
    d=s.diff(); g=d.clip(lower=0).to_numpy(float); l=(-d.clip(upper=0)).to_numpy(float)
    out=np.full(len(s),np.nan)
    if len(s)<=period: return pd.Series(out,index=s.index)
    ag=float(g[1:period+1].mean()); al=float(l[1:period+1].mean())
    def val(a,b):
        if b==0: return 50.0 if a==0 else 100.0
        if a==0: return 0.0
        return 100-100/(1+a/b)
    out[period]=val(ag,al)
    for i in range(period+1,len(s)):
        ag=((period-1)*ag+g[i])/period; al=((period-1)*al+l[i])/period
        out[i]=val(ag,al)
    return pd.Series(out,index=s.index)

def load_spy(parquet):
    con=duckdb.connect()
    p=str(Path(parquet).resolve()).replace("'","''")
    src=con.execute(f"SELECT DISTINCT source FROM read_parquet('{p}') WHERE upper(ticker)='SPY'").fetchall()
    if len(src)!=1 or str(src[0][0]).strip().lower()!='yahoo':
        raise ValueError(f"SPY source must be exactly Yahoo for the known split-adjusted close convention; got {src}")
    x=con.execute(f"""SELECT CAST(date AS DATE) date,CAST(open AS DOUBLE) raw_open,
      CAST(close AS DOUBLE) signal_close,CAST(adj_close AS DOUBLE) total_return_close,
      CAST(stock_splits AS DOUBLE) stock_splits
      FROM read_parquet('{p}') WHERE upper(ticker)='SPY' AND lower(trim(source))='yahoo'
      ORDER BY date""").df()
    if x.date.duplicated().any(): raise ValueError("Duplicate SPY dates")
    if x[['raw_open','signal_close','total_return_close']].isna().any().any(): raise ValueError("Missing SPY OHLC/adjusted close")
    if (x[['raw_open','signal_close','total_return_close']]<=0).any().any(): raise ValueError("Nonpositive SPY price")
    # Yahoo close is already split-adjusted in this source panel. The stock_splits
    # field records corporate-action events; it is not evidence that close needs
    # another adjustment. Keep the raw event series for audit, but do not reject it.
    x['spy_open_tr']=x.raw_open*(x.total_return_close/x.signal_close)
    x['spy_close_tr']=x.total_return_close
    return x.set_index('date').sort_index()

def load_vix(url=VIX_URL):
    req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 research data audit'})
    with urllib.request.urlopen(req,timeout=60) as r: raw=r.read()
    p=Path('VIX_History.csv'); p.write_bytes(raw)
    x=pd.read_csv(p)
    cols={c.strip().lower():c for c in x.columns}
    if 'date' not in cols or 'close' not in cols: raise ValueError(f"Unexpected CBOE VIX headers: {list(x.columns)}")
    out=pd.DataFrame({'date':pd.to_datetime(x[cols['date']],errors='coerce'),
                      'vix':pd.to_numeric(x[cols['close']],errors='coerce')})
    out=out.dropna().set_index('date').sort_index()
    if out.index.duplicated().any() or (out.vix<=0).any(): raise ValueError("Invalid CBOE VIX dates/values")
    return out

def weekly_flags(d):
    w=d.groupby(d.index.to_period('W-FRI'),sort=True).tail(1).copy()
    w.index=pd.DatetimeIndex(w.index)
    w['sma5w']=w.signal_close.rolling(5,min_periods=5).mean()
    w['sma20w']=w.signal_close.rolling(20,min_periods=20).mean()
    w['sma50w']=w.signal_close.rolling(50,min_periods=50).mean()
    w['rsi14w']=rsi_wilder(w.signal_close,14)
    fast=w.signal_close.ewm(span=12,adjust=False,min_periods=26).mean()
    slow=w.signal_close.ewm(span=26,adjust=False,min_periods=26).mean()
    w['macd_line']=fast-slow
    w['macd_signal']=w.macd_line.ewm(span=9,adjust=False,min_periods=9).mean()
    w['below20w']=w.signal_close<w.sma20w
    w['below20w_2']=w.below20w.fillna(False)&w.below20w.shift(1).fillna(False)
    br=w.pct_above_200d
    w['breadth_deteriorating_legacy']=(br<br.shift(1))&(br<br.shift(2))
    w['breadth_deteriorating_consecutive']=(br<br.shift(1))&(br.shift(1)<br.shift(2))
    w['rsi_warn']=(w.rsi14w.shift(3)>65)&(w.rsi14w.shift(2)>65)&(w.rsi14w.shift(1)>65)&(w.rsi14w<w.rsi14w.shift(1))&(w.rsi14w.shift(1)<w.rsi14w.shift(2))
    w['washout_low_8w']=br.rolling(8,min_periods=8).min()
    w['washout_8w']=w.washout_low_8w<25
    w['breadth_rebound']=br-w.washout_low_8w
    w['breadth_rising']=br>br.shift(1)
    v4=w.vix.rolling(4,min_periods=4).mean()
    w['model_a_stage1']=(w.signal_close>w.sma5w)&((w.macd_line>w.macd_signal)|(w.rsi14w>50))&(((w.washout_8w)&(w.breadth_rebound>=10))|((br>=40)&w.breadth_rising))
    w['model_a_stage2']=(w.signal_close>w.sma20w)&((br>=50)|((w.washout_8w)&(br>45)&w.breadth_rising))&(w.vix<=30)&((w.vix<v4)|(w.vix<w.vix.shift(1)))
    return w

def episodes(mask):
    s=mask.fillna(False).astype(bool)
    return s & ~s.shift(1,fill_value=False)

def event_rows(d, mask, name):
    starts=episodes(mask)
    rows=[]
    idx=d.index
    positions=np.flatnonzero(starts.to_numpy())
    for pos in positions:
        entry=pos+1
        if entry>=len(d): continue
        r={'signal':name,'signal_date':idx[pos].date().isoformat(),'entry_date':idx[entry].date().isoformat()}
        p0=float(d.spy_close_tr.iloc[entry])
        for n,label in [(21,'1m'),(63,'3m'),(126,'6m'),(252,'12m')]:
            j=entry+n
            r[f'return_{label}_pct']=((float(d.spy_close_tr.iloc[j])/p0)-1)*100 if j<len(d) else np.nan
        end=min(entry+126,len(d)-1)
        path=d.spy_close_tr.iloc[entry:end+1].to_numpy(float)
        peaks=np.maximum.accumulate(np.r_[p0,path])
        dd=path/peaks[1:]-1
        r['max_drawdown_next_6m_pct']=float(dd.min()*100) if len(dd) else np.nan
        rows.append(r)
    return rows, int(starts.sum()), int(mask.fillna(False).sum())

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--prices-parquet',required=True); p.add_argument('--breadth',required=True)
    p.add_argument('--output-dir',default='research_output')
    a=p.parse_args(); outdir=Path(a.output_dir); outdir.mkdir(parents=True,exist_ok=True)
    spy=load_spy(a.prices_parquet); vix=load_vix()
    br=pd.read_csv(a.breadth,parse_dates=['date']).set_index('date').sort_index()
    d=spy.join(vix,how='left').join(br,how='left')
    # Preserve missing VIX as unknown rather than failing the whole event study or
    # forward-filling an unobserved volatility reading. VIX-dependent rules naturally
    # fail closed on those dates; report every affected SPY session in the output.
    d['vix_verified']=d.vix.notna()
    vix_missing_dates=[str(x.date()) for x in d.index[d.vix.isna()]]
    if d.pct_above_200d.isna().any(): print(f"NOTE: 200d breadth unavailable on {int(d.pct_above_200d.isna().sum())} SPY sessions; breadth-dependent signals fail closed.")
    for c in ['pct_above_20d','pct_above_50d','pct_above_200d','pct_within_1pct_52w_low','advancing_volume','declining_volume']:
        if c not in d: raise ValueError(f"Breadth input missing {c}")
    d['sma5d']=d.signal_close.rolling(5,min_periods=5).mean()
    d['sma20d']=d.signal_close.rolling(20,min_periods=20).mean()
    d['sma200d']=d.signal_close.rolling(200,min_periods=200).mean()
    d['vix_sma20']=d.vix.rolling(20,min_periods=20).mean()
    d['vix_3w_change']=d.vix/d.vix.shift(15)-1
    d['vix_down3']=(d.vix<d.vix.shift(1))&(d.vix.shift(1)<d.vix.shift(2))&(d.vix.shift(2)<d.vix.shift(3))
    d['breadth20_change4w']=d.pct_above_20d-d.pct_above_20d.shift(20)
    d['breadth50_change4w']=d.pct_above_50d-d.pct_above_50d.shift(20)
    d['breadth200_change4w']=d.pct_above_200d-d.pct_above_200d.shift(20)
    d['low_change4w']=d.pct_within_1pct_52w_low-d.pct_within_1pct_52w_low.shift(20)
    d['up_volume_share']=d.up_volume_share
    d['up_volume_change4w']=d.up_volume_share-d.up_volume_share.shift(20)
    w=weekly_flags(d)
    d['is_weekly_close']=d.index.isin(w.index)
    for c in ['sma5w','sma20w','sma50w','rsi14w','macd_line','macd_signal','below20w','below20w_2','breadth_deteriorating_legacy','breadth_deteriorating_consecutive','rsi_warn']:
        d[c]=w[c].reindex(d.index).ffill()
    d['price_warn']=d.signal_close<d.sma20w
    d['breadth_warn']=d.pct_above_200d.between(35,50)&(d.breadth200_change4w<0)
    d['vol_warn']=(d.vix_3w_change>.25)&(d.signal_close>d.sma20w)
    d['E4_first_exit']=(d.price_warn.astype(int)+d.breadth_warn.fillna(False).astype(int)+d.vol_warn.fillna(False).astype(int))>=2
    d['E0_first_exit']=(d.price_warn.astype(int)+d.breadth_warn.fillna(False).astype(int)+d.vol_warn.fillna(False).astype(int)+d.rsi_warn.fillna(False).astype(int))>=2
    d['price_exit']=(d.signal_close<d.sma200d)&(d.signal_close<d.sma50w)
    d['breadth_exit']=d.pct_above_200d<35
    d['vix_stress']=d.vix>d.vix_sma20
    d['breadth_vix_exit']=(d.pct_above_200d<45)&d.vix_stress
    d['persistent_exit']=d.below20w_2.fillna(False)&d.breadth_deteriorating_consecutive.fillna(False)
    d['S0_second_exit']=(d.price_exit&(d.breadth_exit|d.vix_stress))|d.breadth_vix_exit|d.persistent_exit
    d['emergency_exit']=(d.signal_close<d.sma200d)&(d.pct_above_200d<20)&(d.vix>40)
    # Model B reentry internal two-of-three with availability gating.
    vals=[d.low_change4w,d.breadth20_change4w,d.up_volume_change4w]
    avail=[z.notna() for z in vals]
    good=[vals[0]<0,vals[1]>0,vals[2]>0]
    n_avail=sum(z.astype(int) for z in avail)
    n_good=sum((g&v).fillna(False).astype(int) for g,v in zip(good,avail))
    d['model_b_internal_available']=n_avail
    d['model_b_internal_improving']=n_good
    d['model_b_stage1_internal']=(n_avail>=2)&(n_good>=2)&(d.signal_close>d.sma5d)
    washout_recent=d.pct_above_200d.rolling(40,min_periods=40).min()<=40
    d['model_b_stage1_rapid']=(d.breadth200_change4w>=10)&washout_recent&(d.breadth50_change4w>0)&(d.signal_close>d.sma5d)
    d['model_b_stage1']=d.model_b_stage1_internal|d.model_b_stage1_rapid
    d['model_b_stage2']=(d.signal_close>d.sma20d)&(d.sma20d>d.sma20d.shift(5))&(d.pct_above_50d>50)&(d.breadth50_change4w>0)&((d.vix<d.vix_sma20)|d.vix_down3)
    # Reentry stages are weekly, forward-filled only after the completed weekly close.
    for c in ['model_a_stage1','model_a_stage2']:
        d[c]=w[c].reindex(d.index).ffill()
    d['model_b_stage1_weekly']=d.model_b_stage1 & d.is_weekly_close
    d['model_b_stage2_weekly']=d.model_b_stage2 & d.is_weekly_close
    d['model_a_stage1_weekly']=d.model_a_stage1 & d.is_weekly_close
    d['model_a_stage2_weekly']=d.model_a_stage2 & d.is_weekly_close
    # Ordinary exits are weekly; emergency remains daily. E4 and E0 are kept separate.
    d['E4_first_exit_weekly']=d.E4_first_exit & d.is_weekly_close
    d['E0_first_exit_weekly']=d.E0_first_exit & d.is_weekly_close
    d['S0_second_exit_weekly']=d.S0_second_exit & d.is_weekly_close
    # RSI is only evaluated on weekly bars; remove signals in incomplete current week.
    last_date=d.index.max()
    if last_date.weekday()!=4:
        for c in ['E4_first_exit_weekly','E0_first_exit_weekly','S0_second_exit_weekly',
                  'model_a_stage1_weekly','model_a_stage2_weekly','model_b_stage1_weekly','model_b_stage2_weekly']:
            d.loc[d.index==last_date,c]=False
    # Event study is based on distinct episodes, with next-session close as entry proxy.
    tests={
      'E4_first_exit':d.E4_first_exit_weekly,
      'E0_first_exit_RSI_included':d.E0_first_exit_weekly,
      'S0_second_exit':d.S0_second_exit_weekly,
      'emergency_exit':d.emergency_exit,
      'Model_A_reentry_stage1':d.model_a_stage1_weekly,
      'Model_A_reentry_stage2':d.model_a_stage2_weekly,
      'Model_B_reentry_stage1':d.model_b_stage1_weekly,
      'Model_B_reentry_stage2':d.model_b_stage2_weekly,
    }
    events=[]; summary={}
    for name,mask in tests.items():
        rows,ep,weeks=event_rows(d,mask,name); events.extend(rows)
        summary[name]={'episode_starts':ep,'active_signal_sessions':weeks}
    pd.DataFrame(events).to_csv(outdir/'signal_event_study.csv',index=False)
    d.reset_index().to_csv(outdir/'spy_breadth_vix_signals.csv',index=False)
    summary.update({
      'spy_first_date':str(d.index.min().date()),'spy_last_date':str(d.index.max().date()),
      'sessions':len(d),'vix_source':VIX_URL,
      'vix_missing_sessions':int((~d.vix_verified).sum()),'vix_missing_dates':vix_missing_dates,
      'breadth_200d_verified_sessions':int(d.pct_above_200d.notna().sum()),
      'volume_verified_sessions':int(d.up_volume_share.notna().sum()),
      'evaluation_note':'Signal/event study only. Not a portfolio backtest; no BIL defensive returns or execution accounting included.',
      'price_basis':'SPY Yahoo split-adjusted close for signals; Yahoo adjusted close for total-return forward outcomes.',
    })
    (outdir/'signal_event_study_summary.json').write_text(json.dumps(summary,indent=2))
    print(json.dumps(summary,indent=2))

if __name__=='__main__': main()
