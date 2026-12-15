import argparse,hashlib,json
from pathlib import Path
import duckdb,numpy as np,pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score,brier_score_loss
P=["spy_mom20","spy_vol20","spy_dist252_high","spy_sma50_gap"]
V=["vix_pct_5y","vix_change5","vix_change20","term_ratio","term_ratio_change5","term_inverted"]
def sha(p):
 h=hashlib.sha256()
 with open(p,"rb") as f:
  for b in iter(lambda:f.read(8*1024*1024),b""):h.update(b)
 return h.hexdigest()
def loadspy(p):
 c=duckdb.connect();p=Path(p).resolve().as_posix().replace("'","''")
 s=c.execute(f"select source from read_parquet('{p}') where upper(ticker)='SPY' group by source order by count(*) desc,source limit 1").fetchone()[0]
 d=c.execute(f"select cast(date as date) date,cast(adj_close as double) adj_close from read_parquet('{p}') where upper(ticker)='SPY' and source={s!r} order by date").df();c.close()
 d.date=pd.to_datetime(d.date);d=d.set_index("date")
 if d.index.duplicated().any() or d.adj_close.isna().any():raise ValueError("Invalid SPY input")
 return d,str(s)
def fred(path,series,dates):
 x=pd.read_csv(path);dc="observation_date" if "observation_date" in x else x.columns[0];vc=series if series in x else x.columns[1]
 x=x[[dc,vc]].copy();x.columns=["date","v"];x.date=pd.to_datetime(x.date,errors="coerce");x.v=pd.to_numeric(x.v,errors="coerce")
 x=x.dropna().sort_values("date").drop_duplicates("date",keep="last")
 if len(x)<3500 or x.date.min()>pd.Timestamp("2007-12-04") or x.date.max()<dates.max()-pd.Timedelta(days=5):raise ValueError(f"{series} history incomplete")
 # FRED/CBOE posts prior close around 8:38 a.m. next business day; usable at next XNYS open.
 ix=dates.searchsorted(x.date.values,side="right");ok=ix<len(dates)
 a=pd.DataFrame({"date":dates.take(ix[ok]),"v":x.v.to_numpy()[ok]}).drop_duplicates("date",keep="last")
 return a.set_index("date").v.reindex(dates).ffill()
def main():
 ap=argparse.ArgumentParser()
 for z in ["parquet","vix","vxv","out"]:ap.add_argument("--"+z,required=True)
 a=ap.parse_args();out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
 s,src=loadspy(a.parquet);s=s.loc[s.index>=pd.Timestamp("2007-01-01")]
 x=fred(a.vix,"VIXCLS",s.index);y=fred(a.vxv,"VXVCLS",s.index)
 d=s.copy();p=d.adj_close
 d["spy_mom20"]=p/p.shift(20)-1;d["spy_vol20"]=p.pct_change().rolling(20).std()*np.sqrt(252)
 d["spy_dist252_high"]=p/p.rolling(252).max()-1;d["spy_sma50_gap"]=p/p.rolling(50).mean()-1
 d["vix"]=x;d["vxv"]=y;d["term_ratio"]=x/y;d["term_inverted"]=(x>y).astype(float)
 d["vix_change5"]=x/x.shift(5)-1;d["vix_change20"]=x/x.shift(20)-1;d["term_ratio_change5"]=d.term_ratio-d.term_ratio.shift(5)
 d["vix_pct_5y"]=x.rolling(1260,min_periods=252).apply(lambda z:float(np.mean(z<=z[-1])),raw=True)
 ar=p.to_numpy();n=len(d);dd20=np.full(n,np.nan);dd60=dd20.copy();r20=dd20.copy();r60=dd20.copy()
 for i in range(n-60):
  dd20[i]=np.min(ar[i+1:i+21])/ar[i]-1;dd60[i]=np.min(ar[i+1:i+61])/ar[i]-1;r20[i]=ar[i+20]/ar[i]-1;r60[i]=ar[i+60]/ar[i]-1
 d["dd20"]=dd20;d["dd60"]=dd60;d["r20"]=r20;d["r60"]=r60
 d["e20"]=(d.dd20<=-.05).astype(float);d["e60"]=(d.dd60<=-.08).astype(float)
 d.loc[d.dd20.isna(),"e20"]=np.nan;d.loc[d.dd60.isna(),"e60"]=np.nan
 need=P+V+["e20","e60","dd20","dd60","r20","r60"];d=d.replace([np.inf,-np.inf],np.nan).dropna(subset=need)
 tr=d.loc[(d.index>="2009-01-01")&(d.index<"2018-10-01")];te=d.loc[d.index>="2019-01-01"]
 if len(tr)<1500 or len(te)<1000:raise ValueError(f"Insufficient train/test {len(tr)}/{len(te)}")
 rows=[]
 for target in ["e20","e60"]:
  for name,features in [("PRICE_ONLY",P),("VOL_ONLY",V),("PRICE_PLUS_VOL",P+V)]:
   m=make_pipeline(StandardScaler(),LogisticRegression(C=1,max_iter=1000));m.fit(tr[features],tr[target].astype(int))
   pr=m.predict_proba(te[features])[:,1];obs=te[target].astype(int).to_numpy();rate=float(obs.mean());br=float(brier_score_loss(obs,pr));cb=float(brier_score_loss(obs,np.full(len(obs),rate)))
   q=np.quantile(pr,.9);alert=pr>=q;top=te.loc[alert]
   rows.append({"model":name,"target":target,"n":len(obs),"events":int(obs.sum()),"event_rate":rate,"brier":br,"constant_brier":cb,"brier_skill":1-br/cb,"auc":float(roc_auc_score(obs,pr)),"top_decile_event_rate":float(obs[alert].mean()),"top_decile_recall":float(obs[alert].sum()/obs.sum()),"top_decile_mean_ret20":float(top.r20.mean()),"top_decile_mean_ret60":float(top.r60.mean()),"top_decile_mean_dd20":float(top.dd20.mean()),"top_decile_mean_dd60":float(top.dd60.mean())})
 sm=pd.DataFrame(rows);sm.to_csv(out/"holdout_metrics.csv",index=False)
 latest=d.iloc[-1]
 manifest={"screen":"VIX/VIX3M term-structure incremental-value screen","price_source":src,"train":{"start":str(tr.index.min().date()),"end":str(tr.index.max().date()),"n":len(tr)},"holdout":{"start":str(te.index.min().date()),"end":str(te.index.max().date()),"n":len(te)},"data":{"VIX":"FRED VIXCLS, CBOE VIX daily close","VIX3M":"FRED VXVCLS, CBOE 3-month implied volatility daily close","availability":"CBOE/FRED updates prior close around 8:38 a.m. CT next business day; mapped to that session's open."},"features":{"price":P,"volatility":V,"term_ratio":"VIX/VIX3M; >1 means front-end inversion"},"targets":{"e20":"next-20-session minimum SPY adjusted close <= -5%","e60":"next-60-session minimum SPY adjusted close <= -8%"},"method":"Train 2009 through 2018-09-30; 60-session purge; 2019+ holdout; standardized L2 logistic C=1; fixed top-decile alert budget.","latest":{"date":str(d.index[-1].date()),"vix":float(latest.vix),"vxv":float(latest.vxv),"term_ratio":float(latest.term_ratio),"inverted":bool(latest.term_inverted),"vix_5y_percentile":float(latest.vix_pct_5y),"vix_change5":float(latest.vix_change5),"vix_change20":float(latest.vix_change20)},"inputs":{"spy_sha256":sha(a.parquet),"vix_sha256":sha(a.vix),"vxv_sha256":sha(a.vxv)},"limitations":["VIX/VIX3M are implied expectations, not realized risk forecasts.","VXVCLS begins 2007-12-04; rolling feature warm-up delays start.","CBOE raw data is not included in artifacts; only derived results and hashes are retained.","Predictive screen only; no Candidate A/B rules changed."],"outputs":{f.name:{"bytes":f.stat().st_size,"sha256":sha(f)} for f in out.iterdir() if f.is_file()}}
 (out/"run_manifest.json").write_text(json.dumps(manifest,indent=2));print(sm.to_string(index=False));print(json.dumps(manifest,indent=2))
if __name__=="__main__":main()
