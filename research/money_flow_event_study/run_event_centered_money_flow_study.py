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
A=pd.read_csv(ROOT/"research/money_flow_event_study/input/candidate_A_events.csv",parse_dates=["date","signal_date"])
B=A.copy()
con=duckdb.connect()
p=str(PRICE.resolve()).replace("'","''"); m=str(MEMBERS.resolve()).replace("'","''")
cols={r[0] for r in con.execute(f"DESCRIBE SELECT * FROM read_parquet('{p}')").fetchall()}
required={"date","ticker","close","volume","high","low"}
missing=required-cols
if missing: raise RuntimeError(f"prices.parquet missing columns: {sorted(missing)}")
# Select one source per ticker/date. Prefer Yahoo, then first stable source.
src="source" if "source" in cols else None
src_expr="CASE WHEN lower(coalesce(source,''))='yahoo' THEN 0 ELSE 1 END" if src else "0"
adj_select=", CAST(adj_close AS DOUBLE) adj_close" if "adj_close" in cols else ""
adj_outer=",adj_close" if "adj_close" in cols else ""
q=f"""
WITH ranked AS (
 SELECT CAST(date AS DATE) date, upper(ticker) ticker,
        CAST(open AS DOUBLE) open, CAST(high AS DOUBLE) high,
        CAST(low AS DOUBLE) low, CAST(close AS DOUBLE) close,
        CAST(volume AS DOUBLE) volume{adj_select},
        row_number() OVER(PARTITION BY CAST(date AS DATE),upper(ticker) ORDER BY {src_expr}) rn
 FROM read_parquet('{p}')
 WHERE CAST(date AS DATE) >= DATE '1990-01-01' AND close IS NOT NULL AND close>0 AND volume IS NOT NULL AND volume>=0
)
SELECT date,ticker,open,high,low,close,volume{adj_outer} FROM ranked WHERE rn=1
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
mem=con.execute(f"""SELECT upper(ticker) ticker, CAST("start" AS DATE) start_date, CAST("end" AS DATE) end_date FROM read_parquet('{m}')""").df()
mem["start_date"]=pd.to_datetime(mem.start_date); mem["end_date"]=pd.to_datetime(mem.end_date)
# Point-in-time member rows only. Missing coverage is reported, not imputed.
active=px.merge(mem,on="ticker",how="inner")
active=active[(active.date>=active.start_date)&(active.end_date.isna()|(active.date<=active.end_date))]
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
breadth["up_volume_share"]=breadth.up_volume/breadth.total_volume.replace(0,np.nan)
breadth["down_volume_share"]=breadth.down_volume/breadth.total_volume.replace(0,np.nan)
breadth["adv_dec_ratio"]=breadth.advancers/breadth.decliners.replace(0,np.nan)
breadth["net_advancer_share"]=(breadth.advancers-breadth.decliners)/(breadth.advancers+breadth.decliners).replace(0,np.nan)
breadth["cum_net_volume_share"]=breadth.net_volume.cumsum()/breadth.total_volume.cumsum().replace(0,np.nan)
breadth["cum_net_volume_share_slope20"]=breadth.cum_net_volume_share-breadth.cum_net_volume_share.shift(20)
for c in ["up_volume","down_volume","net_volume","total_volume","advancers","decliners","member_rows","valid_return_rows"]:
    breadth[c+"_5d_mean"]=breadth[c].rolling(5,min_periods=3).mean()
    breadth[c+"_10d_mean"]=breadth[c].rolling(10,min_periods=5).mean()
breadth["net_volume_share_5d"]=breadth.net_volume_share.rolling(5,min_periods=3).mean()
breadth["net_volume_share_10d"]=breadth.net_volume_share.rolling(10,min_periods=5).mean()
breadth["net_volume_share_20d_slope"]=breadth.net_volume_share_10d-breadth.net_volume_share_10d.shift(10)
breadth["up_down_ratio_5d"]=breadth.up_down_volume_ratio.rolling(5,min_periods=3).mean()
breadth["up_down_ratio_10d"]=breadth.up_down_volume_ratio.rolling(10,min_periods=5).mean()
breadth["trin_sp500"]=breadth.adv_dec_ratio/breadth.up_down_volume_ratio.replace(0,np.nan)
breadth["trin_sp500"]=breadth["trin_sp500"].replace([np.inf,-np.inf],np.nan)
breadth["trin_sp500_5d"]=breadth.trin_sp500.rolling(5,min_periods=3).mean()
breadth["trin_sp500_10d"]=breadth.trin_sp500.rolling(10,min_periods=5).mean()
breadth["adv_dec_ratio_5d"]=breadth.advancers_5d_mean/breadth.decliners_5d_mean.replace(0,np.nan)
breadth["adv_dec_ratio_10d"]=breadth.advancers_10d_mean/breadth.decliners_10d_mean.replace(0,np.nan)
breadth["net_advancer_share_5d"]=breadth.net_advancer_share.rolling(5,min_periods=3).mean()
breadth["net_advancer_share_10d"]=breadth.net_advancer_share.rolling(10,min_periods=5).mean()
breadth["up_volume_share_5d"]=breadth.up_volume_share.rolling(5,min_periods=3).mean()
breadth["up_volume_share_10d"]=breadth.up_volume_share.rolling(10,min_periods=5).mean()
breadth["down_volume_share_5d"]=breadth.down_volume_share.rolling(5,min_periods=3).mean()
breadth["down_volume_share_10d"]=breadth.down_volume_share.rolling(10,min_periods=5).mean()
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
    g["ret_daily"]=g.close.pct_change()
    g["realized_vol20"]=g.ret_daily.rolling(20,min_periods=15).std()*np.sqrt(252)
    g["sma200"]=g.close.rolling(200,min_periods=150).mean()
    g["above_sma200"]=g.close>g.sma200
    # Simple rolling divergence: price at a 20-session extreme while flow fails to confirm.
    g["obv_div_bear20"]=(g.close>=g.close.rolling(20).max())&(g.obv<g.obv.rolling(20).max())
    g["obv_div_bull20"]=(g.close<=g.close.rolling(20).min())&(g.obv>g.obv.rolling(20).min())
    g["ad_div_bear20"]=(g.close>=g.close.rolling(20).max())&(g.ad_line<g.ad_line.rolling(20).max())
    g["ad_div_bull20"]=(g.close<=g.close.rolling(20).min())&(g.ad_line>g.ad_line.rolling(20).min())
    g["obv_div_bear60"]=(g.close>=g.close.rolling(60).max())&(g.obv<g.obv.rolling(60).max())
    g["obv_div_bull60"]=(g.close<=g.close.rolling(60).min())&(g.obv>g.obv.rolling(60).min())
    g["ad_div_bear60"]=(g.close>=g.close.rolling(60).max())&(g.ad_line<g.ad_line.rolling(60).max())
    g["ad_div_bull60"]=(g.close<=g.close.rolling(60).min())&(g.ad_line>g.ad_line.rolling(60).min())
    return g
etf=pd.concat([indicators(g) for _,g in etf.groupby("ticker")],ignore_index=True)
wide={}
for t in ["SPY","QQQ"]:
    x=etf[etf.ticker==t].set_index("date")
    wide[t]=x
feat=breadth.join(wide["SPY"].drop(columns=["ticker","open","high","low","volume","prev_close","ret"],errors="ignore").add_prefix("spy_"),how="left")
for w in [20,60]:
    feat[f"constituent_cum_flow_div_bear{w}"]=(feat.spy_close>=feat.spy_close.rolling(w).max())&(feat.cum_net_volume_share<feat.cum_net_volume_share.rolling(w).max())
    feat[f"constituent_cum_flow_div_bull{w}"]=(feat.spy_close<=feat.spy_close.rolling(w).min())&(feat.cum_net_volume_share>feat.cum_net_volume_share.rolling(w).min())
qcols=["cmf20","mfi14","obv_slope20_norm","ad_slope20_norm","close_ret5","close_ret20","obv_div_bear20","obv_div_bull20","ad_div_bear20","ad_div_bull20","obv_div_bear60","obv_div_bull60","ad_div_bear60","ad_div_bull60"]
for c in qcols:
    feat["qqq_"+c]=wide["QQQ"][c]
    feat["qqq_minus_spy_"+c]=wide["QQQ"][c].astype(float)-wide["SPY"][c].astype(float) if pd.api.types.is_numeric_dtype(wide["SPY"][c]) else np.nan
# Event inventory: recorded state-machine transitions plus completed-month changes.
calendar=pd.DatetimeIndex(sorted(px.date.unique()))
events=[]
for model,ev in [("A",A),("B",B)]:
    for r in ev.to_dict("records"):
        typ=r["event"]
        if typ=="rearmed_new_lower_close": continue
        sig=pd.Timestamp(r["date"])
        if pd.isna(sig): continue
        signal=pd.Timestamp(r["signal_date"]) if typ in ("early_entry","early_exit") and pd.notna(r["signal_date"]) else sig
        if typ=="monthly_risk_on_override":
            prevs=calendar[calendar<sig]
            if len(prevs): signal=prevs[-1]
        events.append(dict(model=model,event_type=typ,signal_date=signal,execution_date=sig,
                           signal_source="state_machine",details=json.dumps({k:(v.isoformat() if isinstance(v,pd.Timestamp) else v) for k,v in r.items() if pd.notna(v)})))
# Reconstruct the frozen monthly regime and Candidate B's monthly RSI leadership transitions.
adjcol="adj_close" if "adj_close" in px.columns else "close"
etf_month=px[px.ticker.isin(["SPY","XLU","QQQ"])].pivot(index="date",columns="ticker",values=adjcol).sort_index()
months=etf_month.resample("ME").last().dropna(subset=["SPY","XLU","QQQ"])
ratio=months.SPY/months.XLU
ratio_mom_10m=ratio/ratio.shift(10)-1
risk_on=ratio_mom_10m>0
def wilder_rsi(s,n=14):
    s=s.dropna(); d=s.diff(); up=d.clip(lower=0); dn=(-d).clip(lower=0)
    out=pd.Series(np.nan,index=s.index,dtype=float)
    if len(s)<=n:return out
    ag=float(up.iloc[1:n+1].mean()); al=float(dn.iloc[1:n+1].mean())
    def value(g,l): return 100.0 if l==0 and g>0 else (50.0 if l==0 else 100-100/(1+g/l))
    out.iloc[n]=value(ag,al)
    for k in range(n+1,len(s)):
        ag=((n-1)*ag+float(up.iloc[k]))/n; al=((n-1)*al+float(dn.iloc[k]))/n
        out.iloc[k]=value(ag,al)
    return out
rsi_spy=wilder_rsi(months.SPY,14); rsi_qqq=wilder_rsi(months.QQQ,14)
qqq_lead=rsi_qqq>rsi_spy
calendar=pd.DatetimeIndex(sorted(px.date.unique()))
month_last_dates=pd.Series(etf_month.index,index=etf_month.index.to_period("M")).groupby(level=0).max()
monthly_context_rows=[]
for k,month_end in enumerate(months.index):
    if k==0: continue
    period=month_end.to_period("M")
    signal_day=pd.Timestamp(month_last_dates.loc[period])
    nxt=calendar[calendar>signal_day]
    if len(nxt)==0: continue
    execution=nxt[0]
    monthly_context_rows.append({"signal_date":signal_day,"execution_date":execution,
        "monthly_ratio_mom_10m":ratio_mom_10m.iloc[k],
        "monthly_base_risk_on":risk_on.iloc[k],
        "monthly_qqq_rsi_spread":rsi_qqq.iloc[k]-rsi_spy.iloc[k],
        "monthly_qqq_lead":qqq_lead.iloc[k]})
    if pd.notna(risk_on.iloc[k]) and pd.notna(risk_on.iloc[k-1]) and bool(risk_on.iloc[k])!=bool(risk_on.iloc[k-1]):
        if bool(risk_on.iloc[k]):
            events.append(dict(model="A",event_type="monthly_risk_on",
                               signal_date=signal_day,execution_date=execution,signal_source="monthly_SPY_XLU_ratio",details="100% SPY"))
            # Candidate B enters QQQ directly when QQQ already leads at the risk-on transition.
            if pd.notna(qqq_lead.iloc[k]) and bool(qqq_lead.iloc[k]):
                events.append(dict(model="B",event_type="B_monthly_risk_on_QQQ",
                                   signal_date=signal_day,execution_date=execution,signal_source="monthly_SPY_XLU_ratio_plus_14m_RSI",
                                   details="100% QQQ"))
        else:
            events.append(dict(model="A",event_type="monthly_defensive",
                               signal_date=signal_day,execution_date=execution,signal_source="monthly_SPY_XLU_ratio",details="75% IEF / 25% XLP"))
    if bool(risk_on.iloc[k]) and bool(risk_on.iloc[k-1]) and pd.notna(qqq_lead.iloc[k]) and pd.notna(qqq_lead.iloc[k-1]) and bool(qqq_lead.iloc[k])!=bool(qqq_lead.iloc[k-1]):
        events.append(dict(model="B",event_type="QQQ_leadership_entry" if bool(qqq_lead.iloc[k]) else "QQQ_leadership_exit",
                           signal_date=signal_day,execution_date=execution,signal_source="monthly_14m_Wilder_RSI",details=""))
# Map completed-month context forward only from the next eligible session open.
mcx=pd.DataFrame(monthly_context_rows).sort_values("execution_date").reset_index(drop=True)
daily_ctx=pd.DataFrame(index=calendar,columns=["monthly_ratio_mom_10m","monthly_base_risk_on","monthly_qqq_rsi_spread","monthly_qqq_lead"])
for i,row in mcx.iterrows():
    start=pd.Timestamp(row.execution_date)
    end=pd.Timestamp(mcx.iloc[i+1].execution_date) if i+1<len(mcx) else calendar[-1]+pd.Timedelta(days=1)
    idx=calendar[(calendar>=start)&(calendar<end)]
    daily_ctx.loc[idx,["monthly_ratio_mom_10m","monthly_base_risk_on","monthly_qqq_rsi_spread","monthly_qqq_lead"]]=[
        row.monthly_ratio_mom_10m,row.monthly_base_risk_on,row.monthly_qqq_rsi_spread,row.monthly_qqq_lead]
feat=feat.join(daily_ctx.reindex(feat.index),how="left")
# Add adjusted open/close series for event-trigger forward-return tests.
adjcol="adj_close" if "adj_close" in px.columns else "close"
for ticker in ["SPY","QQQ","IEF","XLP"]:
    z=px[px.ticker==ticker].set_index("date").sort_index()
    adj_close=z[adjcol] if adjcol in z.columns else z.close
    adj_open=z.open*adj_close/z.close
    feat[ticker.lower()+"_adj_open"]=adj_open.reindex(feat.index)
    feat[ticker.lower()+"_adj_close"]=adj_close.reindex(feat.index)
ledger=pd.DataFrame(events).drop_duplicates(["model","event_type","signal_date","execution_date"]).sort_values(["signal_date","model","event_type"])
ledger.to_csv(O/"event_ledger.csv",index=False)
# Full daily feature panel enables matched non-event controls and lead-time analysis.
feat.reset_index(names="date").to_csv(O/"daily_feature_panel.csv",index=False)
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
 "spy_date_min":str(etf[etf.ticker=="SPY"].date.min().date()),"spy_date_max":str(etf[etf.ticker=="SPY"].date.max().date()),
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
