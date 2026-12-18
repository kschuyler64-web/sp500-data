#!/usr/bin/env python3
"""Pre-registered daily relative-leadership signal event study.

Signal ETFs: VUG/VTV and VDC/VCR. SPY is the outcome benchmark only.
Uses dividend-adjusted daily OHLC from yfinance; no portfolio rule is changed.
"""
import json, hashlib
from pathlib import Path
import numpy as np
import pandas as pd
import yfinance as yf
from scipy.stats import mannwhitneyu

TICKERS = ["VUG", "VTV", "VDC", "VCR", "SPY"]
START, END = "2004-01-01", "2026-12-19"
TEST_START = pd.Timestamp("2007-01-01")
TEST_END = pd.Timestamp("2026-12-18")

def rsi(s, n=14):
    d=s.diff(); up=d.clip(lower=0); dn=-d.clip(upper=0)
    au=up.ewm(alpha=1/n, adjust=False, min_periods=n).mean()
    ad=dn.ewm(alpha=1/n, adjust=False, min_periods=n).mean()
    return 100-100/(1+au/ad.replace(0,np.nan))

def main():
    # Fetch sequentially: Yahoo's yfinance timezone cache can throw SQLite
    # "database is locked" errors when several symbols are requested concurrently.
    frames={}
    for t in TICKERS:
        raw=yf.download(t,start=START,end=END,auto_adjust=True,actions=False,
                        progress=False,threads=False,timeout=30)
        if raw.empty: raise RuntimeError(f"Yahoo returned no observations for {t}")
        x=raw.copy()
        if isinstance(x.columns,pd.MultiIndex): x.columns=x.columns.get_level_values(0)
        x=x.rename(columns=str.lower)
        x=x[["open","high","low","close"]].dropna()
        x.index=pd.to_datetime(x.index).tz_localize(None).normalize()
        if x.index.duplicated().any() or (x<=0).any().any():
            raise RuntimeError(f"Invalid/duplicate OHLC for {t}")
        frames[t]=x
    common=frames["SPY"].index
    for t in TICKERS:
        common=common.intersection(frames[t].index)
    if len(common)<4000: raise RuntimeError(f"Insufficient common daily history: {len(common)}")
    d=pd.DataFrame({f"{t}_{c}":frames[t].loc[common,c] for t in TICKERS for c in ["open","close"]})
    for name,num,den in [("growth_value","VUG","VTV"),("staples_discretionary","VDC","VCR")]:
        ratio=frames[num].loc[common,"close"]/frames[den].loc[common,"close"]
        ema20=ratio.ewm(span=20,adjust=False,min_periods=20).mean()
        sma50=ratio.rolling(50,min_periods=50).mean()
        sma200=ratio.rolling(200,min_periods=200).mean()
        r=rsi(ratio,14)
        macd=ratio.ewm(span=12,adjust=False).mean()-ratio.ewm(span=26,adjust=False).mean()
        sig=macd.ewm(span=9,adjust=False).mean()
        d[name+"_ratio"]=ratio
        d[name+"_ema20"]=ema20; d[name+"_sma50"]=sma50; d[name+"_sma200"]=sma200
        d[name+"_rsi14"]=r; d[name+"_macd"]=macd; d[name+"_macd_signal"]=sig
        d[name+"_under_ema20"]=ratio<ema20
        d[name+"_under_sma50"]=ratio<sma50
        d[name+"_under_sma200"]=ratio<sma200
        d[name+"_ema20_cross_down_sma50"]=(ema20<sma50)&(ema20.shift(1)>=sma50.shift(1))
        d[name+"_ratio_cross_down_ema20"]=(ratio<ema20)&(ratio.shift(1)>=ema20.shift(1))
        d[name+"_ratio_cross_down_sma50"]=(ratio<sma50)&(ratio.shift(1)>=sma50.shift(1))
        d[name+"_sma50_cross_down_sma200"]=(sma50<sma200)&(sma50.shift(1)>=sma200.shift(1))
        d[name+"_rsi_cross_down_50"]=(r<50)&(r.shift(1)>=50)
        d[name+"_macd_cross_down"]=(macd<sig)&(macd.shift(1)>=sig.shift(1))
        d[name+"_ema20_cross_up_sma50"]=(ema20>sma50)&(ema20.shift(1)<=sma50.shift(1))
    # Evaluate signals at close; outcome starts at next common-session open.
    spy_open=d["SPY_open"]; spy_close=d["SPY_close"]
    d["spy_fwd20"]=(spy_close.shift(-20)/spy_open.shift(-1))-1
    d["spy_fwd60"]=(spy_close.shift(-60)/spy_open.shift(-1))-1
    d["spy_min20"] = pd.concat([spy_close.shift(-i) for i in range(1,21)],axis=1).min(axis=1)/spy_open.shift(-1)-1
    d["spy_min60"] = pd.concat([spy_close.shift(-i) for i in range(1,61)],axis=1).min(axis=1)/spy_open.shift(-1)-1
    test=d.loc[(d.index>=TEST_START)&(d.index<=TEST_END)].copy()
    rows=[]
    for pair in ["growth_value","staples_discretionary"]:
        for suffix in ["ratio_cross_down_ema20","ratio_cross_down_sma50","ema20_cross_down_sma50",
                       "sma50_cross_down_sma200","rsi_cross_down_50","macd_cross_down"]:
            col=pair+"_"+suffix
            ev=test[test[col].fillna(False)]
            for horizon in [20,60]:
                outcome=f"spy_fwd{horizon}"
                valid=ev[outcome].dropna(); base=test[outcome].dropna()
                if len(valid):
                    rows.append({"pair":pair,"signal":suffix,"horizon_sessions":horizon,
                      "events":len(valid),"mean_forward_spy_return":float(valid.mean()),
                      "median_forward_spy_return":float(valid.median()),
                      "mean_spy_max_adverse_excursion":float(ev.loc[valid.index,f"spy_min{horizon}"].mean()),
                      "unconditional_mean_forward_return":float(base.mean()),
                      "difference_vs_unconditional":float(valid.mean()-base.mean()),
                      "event_win_rate":float((valid>0).mean()),
                      "unadjusted_mann_whitney_p":float(mannwhitneyu(valid,base,alternative="less").pvalue) if len(valid)>1 else None})
    out=Path("research_output/relative_leadership"); out.mkdir(parents=True,exist_ok=True)
    test.to_csv(out/"daily_signals_and_outcomes.csv",index_label="date")
    pd.DataFrame(rows).to_csv(out/"event_metrics.csv",index=False)
    meta={"tickers":TICKERS,"source":"Yahoo Finance via yfinance; auto_adjust=True (adjusted OHLC)",
      "download_start":START,"download_end_exclusive":END,"test_start":str(TEST_START.date()),
      "test_end":str(TEST_END.date()),"common_sessions":len(common),
      "first_common_session":str(common.min().date()),"last_common_session":str(common.max().date()),
      "signal_timing":"Completed common-session close; forward outcome starts next common-session open.",
      "signals":"Ratio below EMA20; ratio below SMA50; EMA20/SMA50 bearish cross; SMA50/SMA200 bearish cross; RSI14 cross below 50; MACD(12,26,9) bearish cross.",
      "limitations":"Exploratory event study only. No portfolio simulation, no baseline-model overlay, no causal flow inference. Yahoo adjusted OHLC is a secondary-source proxy; validate against issuer data before adoption.",
      "multiple_testing":"12 signal/horizon comparisons; p-values descriptive and unadjusted; no parameter tuning or adoption based on this screen."}
    meta["data_sha256"]=hashlib.sha256(test.to_csv().encode()).hexdigest()
    (out/"methodology.json").write_text(json.dumps(meta,indent=2))
    print(json.dumps(meta,indent=2)); print(pd.DataFrame(rows).to_string(index=False))
if __name__=="__main__": main()
