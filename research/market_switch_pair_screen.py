#!/usr/bin/env python3
"""Exploratory Market Switch pair screen.

Signals are computed on completed adjusted closes. The resulting target is
implemented at the next session's adjusted open. Returns are open-to-next-open.
A switch from one fully invested ETF to the other incurs 5 bps on each traded
side (10 bps of NAV turnover for a full switch). This is a pair-level screen,
not a comparison against frozen Candidate A/B.
"""
from __future__ import annotations
import json, hashlib
from pathlib import Path
import numpy as np
import pandas as pd
import yfinance as yf

OUT=Path("output"); OUT.mkdir(exist_ok=True)
PAIRS={
 "SPY_USMV":("SPY","USMV"),       # broad equity / minimum volatility
 "SPY_XLP":("SPY","XLP"),         # broad equity / consumer staples
 "QQQ_SPY":("QQQ","SPY"),         # growth/technology / broad equity
 "SPY_IEF":("SPY","IEF"),         # equity / intermediate Treasuries
 "VUG_VTV":("VUG","VTV"),         # growth / value leadership
 "VCR_VDC":("VCR","VDC"),         # discretionary / staples leadership
}
FEE=0.0005
INITIAL=100000.0
START=pd.Timestamp("2007-01-01")
END=(pd.Timestamp.utcnow().tz_localize(None).normalize()+pd.Timedelta(days=1))
TICKERS=sorted({t for pair in PAIRS.values() for t in pair})

def macd(s):
    line=s.ewm(span=12,adjust=False,min_periods=26).mean()-s.ewm(span=26,adjust=False,min_periods=26).mean()
    sig=line.ewm(span=9,adjust=False,min_periods=9).mean()
    return line-sig

def persist_state(signal, confirmations=2):
    # Switch only after N consecutive completed closes confirm the opposite state.
    raw=signal.fillna(False).astype(bool).to_numpy()
    state=False
    count=0
    out=[]
    for value in raw:
        if value == state:
            count=0
        else:
            count += 1
            if count >= confirmations:
                state=bool(value)
                count=0
        out.append(state)
    return pd.Series(out,index=signal.index,dtype=bool)

def indicators(ratio):
    # Signals use only information available after each completed close.
    mom12=ratio/ratio.shift(252)>1
    return {
      "MACD": macd(ratio)>0,
      "EMA50": ratio>ratio.ewm(span=50,adjust=False,min_periods=50).mean(),
      "MOM3": ratio/ratio.shift(63)>1,
      "MOM6": ratio/ratio.shift(126)>1,
      "MOM12": mom12,
      "MOM12_PERSIST2": persist_state(mom12,2),
      "MACD_EMA50": (macd(ratio)>0)&(ratio>ratio.ewm(span=50,adjust=False,min_periods=50).mean()),
    }

def metrics(returns, equity, switches, risk_weight):
    r=pd.Series(returns).dropna()
    if len(r)<2:return {}
    years=len(r)/252
    dd=equity/equity.cummax()-1
    sd=r.std(ddof=1)
    return {
      "sessions":int(len(r)),
      "ending_value":float(equity.iloc[-1]),
      "CAGR":float((equity.iloc[-1]/INITIAL)**(1/years)-1),
      "max_drawdown":float(dd.min()),
      "annualized_volatility":float(sd*np.sqrt(252)),
      "Sharpe_rf0":float(r.mean()/sd*np.sqrt(252)) if sd>0 else None,
      "switches":int(switches),
      "risk_asset_pct_sessions":float(risk_weight.mean()),
    }

DETAIL_ROWS=[]

def run_pair(name,risk,defensive,raw):
    x=raw.xs(risk,axis=1,level=0)
    y=raw.xs(defensive,axis=1,level=0)
    frame=pd.DataFrame({
      "risk_open":x["Open"],"risk_close":x["Close"],
      "def_open":y["Open"],"def_close":y["Close"],
    }).dropna()
    frame=frame.loc[frame.index>=START].copy()
    ratio=frame.risk_close/frame.def_close
    sigs=indicators(ratio)
    rows=[]
    # Every strategy gets the same valid evaluation dates within this pair.
    valid=sigs["MACD"].notna()
    for rule,signal in sigs.items():
        signal=signal.reindex(frame.index).fillna(False)
        # signal at close[t-1] determines holding from open[t] to open[t+1].
        target=signal.shift(1).fillna(False).astype(int)
        opret_r=frame.risk_open.shift(-1)/frame.risk_open-1
        opret_d=frame.def_open.shift(-1)/frame.def_open-1
        switch=target.ne(target.shift(1).fillna(target.iloc[0]))
        gross=np.where(target.eq(1),opret_r,opret_d)
        # Full switch trades both sold and bought assets: 10 bps of NAV.
        net=gross-np.where(switch,FEE*2,0.0)
        idx=frame.index[:-1]
        rr=pd.Series(net[:-1],index=idx)
        if len(rr): rr.iloc[0]-=FEE  # initial purchase of the selected ETF
        eq=INITIAL*(1+rr).cumprod()
        if name == "SPY_XLP":
            for dt, tw, ret, val in zip(rr.index, target.iloc[:-1], rr.values, eq.values):
                DETAIL_ROWS.append({"date":str(dt.date()),"rule":rule,"risk_weight":int(tw),
                                    "net_return":float(ret),"equity":float(val),
                                    "relative_ratio":float(ratio.loc[dt]),
                                    "raw_mom12_signal":bool(sigs["MOM12"].loc[dt]),
                                    "risk_open":float(frame.loc[dt,"risk_open"]),
                                    "defensive_open":float(frame.loc[dt,"def_open"])})
        rows.append({"pair":name,"risk_asset":risk,"defensive_asset":defensive,
          "rule":rule,**metrics(rr,eq,int(switch.iloc[:-1].sum()),target.iloc[:-1])})
    # Benchmarks: buy and hold each leg, same open-to-next-open convention.
    for label,col in [("BUY_HOLD_RISK","risk_open"),("BUY_HOLD_DEFENSIVE","def_open")]:
        rr=frame[col].shift(-1)/frame[col]-1
        rr=rr.iloc[:-1].copy()
        if len(rr): rr.iloc[0]-=FEE  # initial purchase of the benchmark ETF
        eq=INITIAL*(1+rr).cumprod()
        if name == "SPY_XLP":
            fixed_weight = 1 if label == "BUY_HOLD_RISK" else 0
            for dt, ret, val in zip(rr.index, rr.values, eq.values):
                DETAIL_ROWS.append({"date":str(dt.date()),"rule":label,"risk_weight":fixed_weight,
                                    "net_return":float(ret),"equity":float(val)})
        rows.append({"pair":name,"risk_asset":risk,"defensive_asset":defensive,
          "rule":label,**metrics(rr,eq,0,pd.Series(1.0 if label=="BUY_HOLD_RISK" else 0.0,index=rr.index))})
    return rows

def main():
    data=yf.download(TICKERS,start="2003-01-01",end=END.strftime("%Y-%m-%d"),
      auto_adjust=True,actions=False,progress=False,group_by="ticker",threads=False)
    if data.empty: raise RuntimeError("No Yahoo Finance data returned")
    if isinstance(data.columns,pd.MultiIndex):
        raw=data
    else: raise RuntimeError("Expected ticker/field MultiIndex from yfinance")
    # Retain raw adjusted OHLC; no forward filling and only pairwise common sessions.
    rows=[]
    for name,(risk,defensive) in PAIRS.items():
        rows.extend(run_pair(name,risk,defensive,raw))
    result=pd.DataFrame(rows)
    result.to_csv(OUT/"market_switch_pair_screen.csv",index=False)
    pd.DataFrame(DETAIL_ROWS).to_csv(OUT/"spy_xlp_daily_paths.csv",index=False)
    coverage=[]
    for t in TICKERS:
        q=raw[t].dropna(subset=["Open","Close"])
        coverage.append({"ticker":t,"rows":len(q),"first":str(q.index.min().date()),"last":str(q.index.max().date())})
    manifest={"data_vendor":"Yahoo Finance via yfinance; auto_adjust=True",
      "signal":"Completed daily adjusted close; next session adjusted open execution",
      "return_convention":"Open-to-next-open",
      "transaction_cost":"5 bps per traded side; full switch charged 10 bps of NAV",
      "initial_value":INITIAL,"evaluation_start":str(START.date()),
      "pairs":{k:list(v) for k,v in PAIRS.items()},"coverage":coverage,
      "rules":["MACD(12,26,9) line minus signal > 0","ratio above EMA50",
       "3-month relative momentum > 0","6-month relative momentum > 0",
       "12-month relative momentum > 0",
       "12-month relative momentum with two consecutive opposite daily closes required to switch",
       "MACD positive AND ratio above EMA50"],
      "limitations":["Exploratory secondary-source data; no independent corporate-action validation",
       "Pairwise results are not Candidate A/B portfolio comparisons",
       "ETF inception dates create different sample starts",
       "No parameter optimization; no forward filling"]}
    (OUT/"market_switch_manifest.json").write_text(json.dumps(manifest,indent=2))
    print(result.to_string(index=False))
    print(json.dumps(manifest,indent=2))
if __name__=="__main__":main()
