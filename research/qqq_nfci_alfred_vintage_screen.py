from pathlib import Path
import io, time, hashlib
import requests
import pandas as pd
import numpy as np
import duckdb

START = "2011-05-26"  # first ALFRED point-in-time release was 2011-05-25
END = "2026-12-28"
BATCH = 10
BASE = "https://alfred.stlouisfed.org/graph/alfredgraph.csv"

def rsi_wilder(close, period):
    d=close.diff()
    ag=d.clip(lower=0).ewm(alpha=1/period,adjust=False,min_periods=period).mean()
    al=(-d.clip(upper=0)).ewm(alpha=1/period,adjust=False,min_periods=period).mean()
    return 100-100/(1+ag/al)

def main():
    p=Path("research_input/prices.parquet")
    con=duckdb.connect()
    px=con.execute("""SELECT CAST(date AS DATE) date, CAST(open AS DOUBLE) open,
      CAST(close AS DOUBLE) close, CAST(adj_close AS DOUBLE) adj_close
      FROM read_parquet(?) WHERE upper(ticker)='QQQ' AND lower(source)='yahoo'
      ORDER BY date""",[str(p)]).df()
    px["date"]=pd.to_datetime(px.date)
    px=px.set_index("date").sort_index()
    px=px.loc[START:END]
    px["adj_open"]=px.open*px.adj_close/px.close
    px["open_to_open"]=px.adj_open.pct_change().fillna(0)
    px["rsi14"]=rsi_wilder(px.adj_close,14)
    px["rsi2"]=rsi_wilder(px.adj_close,2)

    # NFCI weekly observation is assumed available on the following Thursday
    # (Friday observation date + 6 calendar days), matching the conservative lag.
    # Official ALFRED release history starts 2011-05-25; no genuine NFCI vintages
    # are available before that date, so the PIT test begins on 2011-05-26.
    asofs=pd.date_range(pd.Timestamp(START)+pd.Timedelta(days=6),
                        pd.Timestamp(END),freq="W-THU")
    snapshots=[]
    sess=requests.Session()
    for i in range(0,len(asofs),BATCH):
        dates=[d.strftime("%Y-%m-%d") for d in asofs[i:i+BATCH]]
        params={"id":",".join(["NFCI"]*len(dates)),
                "vintage_date":",".join(dates),
                "cosd":",".join([START]*len(dates)),
                "coed":",".join([END]*len(dates))}
        resp=sess.get(BASE,params=params,timeout=90)
        resp.raise_for_status()
        raw=pd.read_csv(io.StringIO(resp.text))
        if raw.empty or raw.columns[0].lower() not in ("observation_date","date"):
            raise RuntimeError("ALFRED response did not contain expected observation_date header")
        expected=[f"NFCI_{d.replace('-','')}" for d in dates]
        if list(raw.columns[1:]) != expected:
            raise RuntimeError(f"ALFRED vintage columns mismatch. Expected {expected}; got {list(raw.columns[1:])}")
        raw["obs_date"]=pd.to_datetime(raw.iloc[:,0],errors="coerce")
        for d,col in zip(dates,expected):
            one=raw[["obs_date",col]].copy()
            one["nfci"]=pd.to_numeric(one[col],errors="coerce")
            one=one.dropna(subset=["obs_date","nfci"])[["obs_date","nfci"]]
            one["asof"]=pd.Timestamp(d)
            snapshots.append(one)
        time.sleep(0.5)

    vint=pd.concat(snapshots,ignore_index=True).sort_values(["asof","obs_date"])
    vint.to_csv("research_output/qqq_nfci_alfred_vintage_test/alfred_nfci_long.csv",index=False)
    out=Path("research_output/qqq_nfci_alfred_vintage_test");out.mkdir(parents=True,exist_ok=True)
    # At each trading session, select the Thursday vintage already available.
    sessions=pd.DataFrame({"date":px.index}).sort_values("date")
    # Join each trading session to the latest Thursday vintage already available;
    # Friday must use the prior Thursday, never the following week's snapshot.
    # For each as-of date, derive latest released NFCI and SMA solely from that vintage.
    records=[]
    for asof,g in vint.groupby("asof"):
        g=g.sort_values("obs_date").drop_duplicates("obs_date",keep="last")
        if g.empty: continue
        latest=g.iloc[-1]
        sma50w=g.nfci.tail(50).mean() if len(g)>=50 else np.nan
        records.append({"asof":asof,"nfci":latest.nfci,"nfci_obs_date":latest.obs_date,
                        "sma50w":sma50w,"history_count":len(g)})
    snap=pd.DataFrame(records).sort_values("asof")
    sessions=pd.merge_asof(sessions,snap,left_on="date",right_on="asof",direction="backward")
    sessions=sessions.set_index("date")
    # 50-session mean of the vintage-correct value available on each session.
    sessions["sma50d"]=sessions.nfci.rolling(50,min_periods=50).mean()
    signals={
      "RSI14_OR_NFCI_SMA50W_PIT":px.rsi14.lt(40)|sessions.nfci.lt(sessions.sma50w),
      "RSI14_OR_NFCI_SMA50D_PIT":px.rsi14.lt(40)|sessions.nfci.lt(sessions.sma50d),
      "RSI14_ONLY":px.rsi14.lt(40),
      "QQQ_BUY_HOLD":pd.Series(True,index=px.index)}
    summaries=[]; daily=[]
    for name,sig in signals.items():
        sig=sig.reindex(px.index).fillna(False)
        pos=sig.shift(1).fillna(False).astype(bool)
        if name=="QQQ_BUY_HOLD": pos.iloc[0]=True
        fee_at_open=pos.ne(pos.shift(1).fillna(False)).astype(float)*.0005
        if name=="QQQ_BUY_HOLD": fee_at_open.iloc[0]=.0005
        fee_interval=fee_at_open.shift(1).fillna(fee_at_open.iloc[0])
        ret=pos.shift(1).fillna(False).astype(float)*px.open_to_open-fee_interval
        if name!="QQQ_BUY_HOLD": ret.iloc[0]=0
        wealth=10000*(1+ret).cumprod()
        for label,cut in [("advertised_cutoff",pd.Timestamp("2026-09-01")),("latest",pd.Timestamp(END))]:
            mask=px.index<=cut
            w=wealth.loc[mask]; r=ret.loc[mask]
            yrs=(w.index[-1]-w.index[0]).days/365.25
            dd=w/w.cummax()-1; sd=r.iloc[1:].std()
            summaries.append({"strategy":name,"period":label,"through":str(w.index[-1].date()),
              "ending_10000":w.iloc[-1],"CAGR":(w.iloc[-1]/10000)**(1/yrs)-1,
              "max_drawdown":dd.min(),"Sharpe_rf0":r.iloc[1:].mean()/sd*np.sqrt(252),
              "time_in_market":pos.loc[mask].mean(),"transitions":int(fee_at_open.loc[mask].sum()/.0005)})
        daily.append(pd.DataFrame({"date":px.index,"strategy":name,"signal_close":sig.values,
          "position_open_next":pos.values,"return_interval_position":pos.shift(1).fillna(False).values,
          "return":ret.values,"fee_at_open":fee_at_open.values,"nfci_pit":sessions.nfci.values,
          "nfci_obs_date":sessions.nfci_obs_date.values,"sma50w_pit":sessions.sma50w.values,
          "sma50d_pit":sessions.sma50d.values}))
    pd.DataFrame(summaries).to_csv(out/"summary_pit.csv",index=False)
    pd.concat(daily,ignore_index=True).to_csv(out/"daily_pit_signals_returns.csv",index=False)
    pd.DataFrame([{"asof_snapshots":len(snap),"first_asof":str(snap["asof"].min().date()),
      "last_asof":str(snap["asof"].max().date()),"price_sha256":hashlib.sha256(p.read_bytes()).hexdigest(),
      "alfred_endpoint":BASE,"vintage_policy":"Thursday as-of vintage; Friday NFCI observation +6 calendar days",
      "cash_return":0.0,"cost_per_transition":0.0005}]).to_csv(out/"manifest.csv",index=False)
    (out/"methodology.md").write_text("""# Point-in-time NFCI test
Each QQQ trading date uses an ALFRED snapshot for the most recent Thursday, which is the conservative availability date (Friday observation + 6 calendar days). Each snapshot contains only NFCI values available as of that date. The 50-week average uses the latest 50 weekly observations in that vintage. The 50-day average uses 50 QQQ trading sessions of point-in-time NFCI values carried forward between weekly snapshots. RSI is Wilder RSI(14) on adjusted close. Signals are formed at close and enter next session open. Return interval and 5-bps transaction fee are aligned to the holding interval. Cash return is zero. This removes later NFCI revisions from the signal history but does not resolve the advertiser's undocumented parameter choices.
""")
    print(pd.DataFrame(summaries).to_string(index=False))
    print("vintage snapshots:",len(snap))

if __name__=="__main__":
    Path("research_output/qqq_nfci_alfred_vintage_test").mkdir(parents=True,exist_ok=True)
    main()
