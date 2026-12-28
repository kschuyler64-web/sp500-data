from pathlib import Path
import hashlib, json
import duckdb, pandas as pd, numpy as np

PRICE_URL="https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet"
PRICE_SHA="600dd2f649c1906c422ae1d5170abe123df2dff183e4112e6c6e5582bb38e164"
NFCI_URL="https://fred.stlouisfed.org/graph/fredgraph.csv?id=NFCI"
END_CLAIM="2026-09-01"
END_LATEST="2026-12-28"

def rsi_wilder(s,n):
    d=s.diff(); up=d.clip(lower=0); dn=-d.clip(upper=0)
    ag=up.ewm(alpha=1/n,adjust=False,min_periods=n).mean()
    al=dn.ewm(alpha=1/n,adjust=False,min_periods=n).mean()
    rs=ag/al
    return 100-100/(1+rs)

def main():
    p=Path("research_input/prices.parquet"); nfpath=Path("research_input/NFCI.csv")
    con=duckdb.connect()
    df=con.execute("""SELECT CAST(date AS DATE) date, upper(ticker) ticker,
       CAST(open AS DOUBLE) open, CAST(close AS DOUBLE) close, CAST(adj_close AS DOUBLE) adj_close
       FROM read_parquet(?) WHERE upper(ticker)='QQQ' AND lower(source)='yahoo'
       ORDER BY date""",[str(p)]).df()
    if df.empty: raise RuntimeError("No QQQ Yahoo rows in pinned parquet")
    df["date"]=pd.to_datetime(df.date)
    if df.date.duplicated().any(): raise RuntimeError("Duplicate QQQ dates")
    df=df.set_index("date").sort_index()
    # Adjusted open proxy makes overnight and intraday returns consistent with adjusted-close distributions.
    df["adj_open"]=df.open*df.adj_close/df.close
    nf=pd.read_csv(nfpath)
    dc=next(c for c in nf.columns if c.lower() in ("observation_date","date"))
    nf["obs"]=pd.to_datetime(nf[dc],errors="coerce")
    nf["nfci"]=pd.to_numeric(nf["NFCI"],errors="coerce")
    nf=nf.dropna(subset=["obs","nfci"]).sort_values("obs")
    nf["available"]=nf.obs+pd.Timedelta(days=6)
    nf["sma50w"]=nf.nfci.rolling(50,min_periods=50).mean()
    nf["sma10w"]=nf.nfci.rolling(10,min_periods=10).mean()
    # Only released weekly data may inform a session's signal.
    daily=pd.merge_asof(pd.DataFrame({"date":df.index}).sort_values("date"),
       nf[["available","nfci","sma50w","sma10w"]].sort_values("available"),
       left_on="date",right_on="available",direction="backward").set_index("date")
    daily["rsi14"]=rsi_wilder(df.adj_close,14)
    daily["rsi2"]=rsi_wilder(df.adj_close,2)
    variants={
      "OR_RSI14_40_NFCI_SMA50W": daily.rsi14.lt(40)|daily.nfci.lt(daily.sma50w),
      "OR_RSI14_40_NFCI_SMA10W": daily.rsi14.lt(40)|daily.nfci.lt(daily.sma10w),
      "OR_RSI2_40_NFCI_SMA50W": daily.rsi2.lt(40)|daily.nfci.lt(daily.sma50w),
      "NFCI_SMA50W_ONLY": daily.nfci.lt(daily.sma50w),
      "RSI14_40_ONLY": daily.rsi14.lt(40),
      "QQQ_BUY_HOLD": pd.Series(True,index=df.index)
    }
    # Signal observed at close; trade at next session's adjusted open. Hold state until changed.
    rows=[]; dailyout=[]
    for name,sig in variants.items():
      sig=sig.reindex(df.index).fillna(False)
      # First valid session establishes signal, then next-session execution.
      held=sig.shift(1).fillna(False)
      held.iloc[0]=True if name=="QQQ_BUY_HOLD" else False
      # For first strategy session, no lookahead: start cash until first close signal.
      prev=held.shift(1).fillna(held.iloc[0])
      change=held.ne(prev)
      fees=change.astype(float)*0.0005
      gross=(df.adj_close/df.adj_close.shift(1)-1).fillna(0)
      # Return for session t is position held from previous close, minus transaction cost at t open.
      ret=held.astype(float)*gross-fees
      # initial buy-and-hold starts invested at first close; report cost of initial position.
      if name=="QQQ_BUY_HOLD": ret.iloc[0]=-0.0005
      wealth=10000*(1+ret).cumprod()
      for end in [END_CLAIM,END_LATEST]:
        e=pd.Timestamp(end)
        mask=df.index<=e
        rr=ret.loc[mask]
        ww=wealth.loc[mask]
        years=(ww.index[-1]-ww.index[0]).days/365.25
        dd=ww/ww.cummax()-1
        sd=rr.iloc[1:].std(ddof=1)
        rows.append({"strategy":name,"through":str(ww.index[-1].date()),"ending_10000":float(ww.iloc[-1]),
          "CAGR":float((ww.iloc[-1]/10000)**(1/years)-1),"max_drawdown":float(dd.min()),
          "Sharpe_rf0":float(rr.iloc[1:].mean()/sd*np.sqrt(252)) if sd>0 else None,
          "time_in_market":float(held.loc[mask].mean()),"switches":int(change.loc[mask].sum()),
          "5bps_costs_paid":float(fees.loc[mask].sum())})
      temp=pd.DataFrame({"date":df.index,"strategy":name,"signal_at_close":sig.values,
         "held_next_session":held.values,"rsi14":daily.rsi14.values,"rsi2":daily.rsi2.values,
         "nfci":daily.nfci.values,"nfci_sma50w":daily.sma50w.values,"nfci_sma10w":daily.sma10w.values,
         "adjusted_close":df.adj_close.values})
      dailyout.append(temp)
    out=Path("research_output/qqq_rsi_nfci_claim_test");out.mkdir(parents=True,exist_ok=True)
    pd.DataFrame(rows).to_csv(out/"summary.csv",index=False)
    pd.concat(dailyout).to_csv(out/"daily_signals_and_positions.csv",index=False)
    pd.DataFrame({"price_sha256":[hashlib.sha256(p.read_bytes()).hexdigest()],
       "nfci_sha256":[hashlib.sha256(nfpath.read_bytes()).hexdigest()],
       "price_first_date":[str(df.index.min().date())],"price_last_date":[str(df.index.max().date())],
       "nfci_latest_obs":[str(nf.obs.max().date())]}).to_csv(out/"input_manifest.csv",index=False)
    (out/"methodology.md").write_text("""# QQQ RSI/NFCI screen
- Claim window ends 2026-09-01; extension ends 2026-12-28 (or latest input date).
- Daily RSI uses Wilder smoothing on QQQ adjusted close; periods 14 and 2; threshold strictly below 40.
- NFCI is weekly; publication availability conservatively observation date + 6 calendar days.
- NFCI SMA50W is 50 weekly observations; SMA10W is a 50-trading-day-equivalent approximation.
- Signals are computed after close and applied next session. Adjusted-open is approximated as raw open * adjusted close / raw close.
- 5 bps charged on each position transition. Cash return is 0%; results are therefore conservative relative to interest-bearing cash.
- This is a preliminary screen, not an exact replication of the advertiser's undefined settings. Latest-history NFCI values are revised; ALFRED vintage reconstruction remains necessary.
""")
    print(pd.DataFrame(rows).to_string(index=False))
    print((out/"input_manifest.csv").read_text())

if __name__=="__main__": main()
