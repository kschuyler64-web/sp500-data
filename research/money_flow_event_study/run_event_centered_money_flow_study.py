#!/usr/bin/env python3
"""Event-centred money-flow feature extraction for Settled Candidates A/B.
Descriptive only: no strategy rules are changed and no thresholds are optimized here.
"""
from pathlib import Path
import json, hashlib
import duckdb
import numpy as np
import pandas as pd

ROOT=Path(".")
I=ROOT/"input"; O=ROOT/"output"; O.mkdir(exist_ok=True)
PRICE=I/"prices.parquet"; MEMBERS=I/"membership_intervals.parquet"
A=pd.read_csv(I/"candidate_A_events.csv",parse_dates=["date","signal_date"])
B=pd.read_csv(I/"candidate_B_events.csv",parse_dates=["date","signal_date"])
DA=pd.read_csv(I/"candidate_A_daily_state.csv",parse_dates=["date"]).set_index("date")
DB=pd.read_csv(I/"candidate_B_daily_state.csv",parse_dates=["date"]).set_index("date")
con=duckdb.connect()
p=str(PRICE.resolve()).replace("'","''"); m=str(MEMBERS.resolve()).replace("'","''")
cols={r[0] for r in con.execute(f"DESCRIBE SELECT * FROM read_parquet('{p}')").fetchall()}
required={"date","ticker","close","volume","high","low"}
missing=required-cols
if missing: raise RuntimeError(f"prices.parquet missing columns: {sorted(missing)}")
# Select one source per ticker/date. Prefer Yahoo, then first stable source.
src="source" if "source" in cols else None
src_expr="CASE WHEN lower(coalesce(source,''))='yahoo' THEN 0 ELSE 1 END" if src else "0"
q=f"""
WITH ranked AS (
 SELECT CAST(date AS DATE) date, upper(ticker) ticker,
        CAST(open AS DOUBLE) open, CAST(high AS DOUBLE) high,
        CAST(low AS DOUBLE) low, CAST(close AS DOUBLE) close,
        CAST(volume AS DOUBLE) volume,
        row_number() OVER(PARTITION BY CAST(date AS DATE),upper(ticker) ORDER BY {src_expr}) rn
 FROM read_parquet('{p}')
 WHERE close IS NOT NULL AND close>0 AND volume IS NOT NULL AND volume>=0
)
SELECT date,ticker,open,high,low,close,volume FROM ranked WHERE rn=1
"""
px=con.execute(q).df()
px["date"]=pd.to_datetime(px.date)
px=px.sort_values(["ticker","date"])
px["prev_close"]=px.groupby("ticker").close.shift()
px["ret"]=px.close/px.prev_close-1
# Membership interval field names are part of this dataset's published schema.
mc={r[0] for r in con.execute(f"DESCRIBE SELECT * FROM read_parquet('{m}')").fetchall()}
if not {"ticker","start","end"}.issubset(mc):
    raise RuntimeError(f"Unexpected membership schema: {sorted(mc)}")
mem=con.execute(f"SELECT upper(ticker) ticker, CAST("start" AS DATE) start, CAST("end" AS DATE) end FROM read_parquet('{m}')").df()
mem["start"]=pd.to_datetime(mem.start); mem["end"]=pd.to_datetime(mem.end)
# Point-in-time member rows only. Missing coverage is reported, not imputed.
active=px.merge(mem,on="ticker",how="inner")
active=active[(active.date>=active.start)&(active.end.isna()|(active.date<=active.end))]
active["upvol"]=np.where(active.ret>0,active.volume,0.0)
active["downvol"]=np.where(active.ret<0,active.volume,0.0)
active["netvol"]=active.upvol-active.downvol
active["adv"]=((active.ret>0)&active.ret.notna()).astype(int)
active["dec"]=((active.ret<0)&active.ret.notna()).astype(int)
breadth=active.groupby("date").agg(
 member_rows=("ticker","size"), valid_return_rows=("ret","count"),
 advancers=("adv","sum"), decliners=("dec","sum"),
 up_volume=("upvol","sum"),down_volume=("downvol","sum"),net_volume=("netvol","sum"),
 total_volume=("volume","sum")).sort_index()
breadth["up_down_volume_ratio"]=breadth.up_volume/breadth.down_volume.replace(0,np.nan)
breadth["net_volume_share"]=breadth.net_volume/breadth.total_volume.replace(0,np.nan)
for c in ["up_volume","down_volume","net_volume","total_volume","advancers","decliners","member_rows","valid_return_rows"]:
    breadth[c+"_5d_mean"]=breadth[c].rolling(5,min_periods=3).mean()
    breadth[c+"_10d_mean"]=breadth[c].rolling(10,min_periods=5).mean()
breadth["net_volume_share_5d"]=breadth.net_volume_share.rolling(5,min_periods=3).mean()
breadth["net_volume_share_10d"]=breadth.net_volume_share.rolling(10,min_periods=5).mean()
breadth["net_volume_share_20d_slope"]=breadth.net_volume_share_10d-breadth.net_volume_share_10d.shift(10)
breadth["up_down_ratio_5d"]=breadth.up_down_volume_ratio.rolling(5,min_periods=3).mean()
breadth["up_down_ratio_10d"]=breadth.up_down_volume_ratio.rolling(10,min_periods=5).mean()
# SPY/QQQ price-volume indicators
etf=px[px.ticker.isin(["SPY","QQQ"])].copy()
def indicators(g):
    g=g.sort_values("date").copy()
    rng=(g.high-g.low).replace(0,np.nan)
    mf_mult=((g.close-g.low)-(g.high-g.close))/rng
    mf_vol=mf_mult*g.volume
    g["cmf20"]=mf_vol.rolling(20,min_periods=15).sum()/g.volume.rolling(20,min_periods=15).sum()
    tp=(g.high+g.low+g.close)/3
    flow=tp*g.volume
    delta=tp.diff()
    pos=flow.where(delta>0,0.0); neg=flow.where(delta<0,0.0)
    ps=pos.rolling(14,min_periods=10).sum(); ns=neg.rolling(14,min_periods=10).sum()
    g["mfi14"]=100-100/(1+ps/ns.replace(0,np.nan))
    g.loc[(ns==0)&(ps>0),"mfi14"]=100
    direction=np.sign(g.close.diff()).fillna(0)
    g["obv"]= (direction*g.volume).cumsum()
    g["obv_slope20"]=g.obv-g.obv.shift(20)
    g["obv_slope20_norm"]=g.obv_slope20/g.volume.rolling(20,min_periods=15).sum()
    clv=((g.close-g.low)-(g.high-g.close))/rng
    g["ad_line"]=(clv.fillna(0)*g.volume).cumsum()
    g["ad_slope20_norm"]=(g.ad_line-g.ad_line.shift(20))/g.volume.rolling(20,min_periods=15).sum()
    g["close_ret5"]=g.close.pct_change(5); g["close_ret20"]=g.close.pct_change(20)
    # Simple rolling divergence: price at a 20-session extreme while flow fails to confirm.
    g["obv_div_bear20"]=(g.close>=g.close.rolling(20).max())&(g.obv<g.obv.rolling(20).max())
    g["obv_div_bull20"]=(g.close<=g.close.rolling(20).min())&(g.obv>g.obv.rolling(20).min())
    g["ad_div_bear20"]=(g.close>=g.close.rolling(20).max())&(g.ad_line<g.ad_line.rolling(20).max())
    g["ad_div_bull20"]=(g.close<=g.close.rolling(20).min())&(g.ad_line>g.ad_line.rolling(20).min())
    return g
etf=etf.groupby("ticker",group_keys=False).apply(indicators)
wide={}
for t in ["SPY","QQQ"]:
    x=etf[etf.ticker==t].set_index("date")
    wide[t]=x
feat=breadth.join(wide["SPY"].drop(columns=["ticker","open","high","low","volume","prev_close","ret"],errors="ignore").add_prefix("spy_"),how="left")
qcols=["cmf20","mfi14","obv_slope20_norm","ad_slope20_norm","close_ret5","close_ret20","obv_div_bear20","obv_div_bull20","ad_div_bear20","ad_div_bull20"]
for c in qcols:
    feat["qqq_"+c]=wide["QQQ"][c]
    feat["qqq_minus_spy_"+c]=wide["QQQ"][c]-wide["SPY"][c] if pd.api.types.is_numeric_dtype(wide["SPY"][c]) else np.nan
# Event inventory: actual signals plus next-session executions, monthly flips, and QQQ leadership switches.
events=[]
for model,ev,daily in [("A",A,DA),("B",B,DB)]:
    for r in ev.to_dict("records"):
        typ=r["event"]
        if typ=="rearmed_new_lower_close": continue
        sig=pd.Timestamp(r["date"])
        if pd.isna(sig): continue
        if typ in ("early_entry","early_exit"):
            signal=pd.Timestamp(r["signal_date"]) if pd.notna(r["signal_date"]) else sig
            events.append(dict(model=model,event_type=typ,signal_date=signal,execution_date=sig,signal_source="state_machine",details=json.dumps({k:(v.isoformat() if isinstance(v,pd.Timestamp) else v) for k,v in r.items() if pd.notna(v)})))
        elif typ in ("entry_signal","exit_signal"):
            events.append(dict(model=model,event_type=typ,signal_date=sig,execution_date=sig,signal_source="state_machine",details=json.dumps({k:(v.isoformat() if isinstance(v,pd.Timestamp) else v) for k,v in r.items() if pd.notna(v)})))
        elif typ=="monthly_risk_on_override":
            events.append(dict(model=model,event_type=typ,signal_date=sig,execution_date=sig,signal_source="monthly_override",details=""))
    x=daily.copy()
    prev=x.base_risk_on.shift(1)
    for day in x.index[prev.notna() & (x.base_risk_on!=prev)]:
        prior=x.index[x.index.get_loc(day)-1]
        events.append(dict(model=model,event_type="monthly_risk_on" if bool(x.loc[day,"base_risk_on"]) else "monthly_defensive",
                           signal_date=prior,execution_date=day,signal_source="monthly_regime",details=""))
    if model=="B":
        qprev=x.QQQ_weight.shift(1).fillna(0)
        for day in x.index[(x.QQQ_weight!=qprev)&(x.QQQ_weight>0)]:
            prior=x.index[x.index.get_loc(day)-1] if x.index.get_loc(day)>0 else day
            events.append(dict(model=model,event_type="QQQ_leadership_entry",signal_date=prior,execution_date=day,signal_source="monthly_RSI_leadership",details=""))
        for day in x.index[(x.QQQ_weight!=qprev)&(x.QQQ_weight==0)&(qprev>0)]:
            prior=x.index[x.index.get_loc(day)-1] if x.index.get_loc(day)>0 else day
            events.append(dict(model=model,event_type="QQQ_leadership_exit",signal_date=prior,execution_date=day,signal_source="monthly_RSI_leadership",details=""))
ledger=pd.DataFrame(events).drop_duplicates(["model","event_type","signal_date","execution_date"]).sort_values(["signal_date","model","event_type"])
ledger.to_csv(O/"event_ledger.csv",index=False)
# Windows are anchored on signal date D; predictors stop at D-1. D close is separate.
snap=[]; trajectories=[]
for ev in ledger.to_dict("records"):
    d=pd.Timestamp(ev["signal_date"])
    if d not in feat.index:
        pos=feat.index.searchsorted(d)
        if pos>=len(feat.index): continue
        d=feat.index[pos]
    idx=feat.index.get_loc(d)
    for lag in range(20,0,-1):
        if idx-lag<0: continue
        day=feat.index[idx-lag]
        row=feat.loc[day].to_dict()
        trajectories.append({"model":ev["model"],"event_type":ev["event_type"],"signal_date":ev["signal_date"],"lookback_date":day,"sessions_before":lag,**row})
    for lag in [20,10,5,3,1,0]:
        j=idx-lag
        if j<0: continue
        day=feat.index[j]; row=feat.loc[day].to_dict()
        snap.append({"model":ev["model"],"event_type":ev["event_type"],"signal_date":ev["signal_date"],"snapshot_date":day,"sessions_before":lag,"is_signal_close":lag==0,**row})
pd.DataFrame(trajectories).to_csv(O/"event_trajectories_Dminus20_to_Dminus1.csv",index=False)
sn=pd.DataFrame(snap); sn.to_csv(O/"event_snapshots.csv",index=False)
# Compact event-type diagnostics: pre-event D-1 values and within-window change D-20 to D-1.
if len(sn):
    piv=sn[sn.sessions_before.isin([20,1])].pivot_table(index=["model","event_type","signal_date"],columns="sessions_before",values=["net_volume_share","up_down_volume_ratio","spy_cmf20","spy_mfi14","spy_obv_slope20_norm","spy_ad_slope20_norm","qqq_minus_spy_cmf20","qqq_minus_spy_mfi14"],aggfunc="first")
    piv.columns=[f"{a}_Dminus{b}" for a,b in piv.columns]
    piv.reset_index().to_csv(O/"event_type_feature_pairs.csv",index=False)
coverage={
 "price_rows":int(len(px)),"price_tickers":int(px.ticker.nunique()),
 "price_date_min":str(px.date.min().date()),"price_date_max":str(px.date.max().date()),
 "membership_intervals":int(len(mem)),"breadth_dates":int(len(breadth)),
 "median_member_rows":float(breadth.member_rows.median()),
 "median_valid_return_coverage":float((breadth.valid_return_rows/breadth.member_rows).median()),
 "event_ledger_rows":int(len(ledger)),"event_counts":ledger.groupby(["model","event_type"]).size().reset_index(name="count").to_dict(orient="records"),
 "predictor_rule":"D-20 through D-1 only; D close separately; no post-signal values",
 "price_sha256":hashlib.sha256(PRICE.read_bytes()).hexdigest(),
 "membership_sha256":hashlib.sha256(MEMBERS.read_bytes()).hexdigest()
}
(O/"coverage_manifest.json").write_text(json.dumps(coverage,indent=2,default=str))
print(json.dumps(coverage,indent=2,default=str))
