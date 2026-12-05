#!/usr/bin/env python3
"""Point-in-time S&P 500 breadth builder. Requires duckdb and pandas."""
import argparse
from pathlib import Path
import pandas as pd

def split_primary_and_supplemental_sources(x):
    if not {'ticker','source','source_rows'} <= set(x): raise ValueError("Missing source count fields")
    s=x.source.astype(str)
    mask=s.str.endswith(('-patch','-splice')) | s.eq('carried-patch')
    return x.loc[~mask].copy(),x.loc[mask].copy()

def resolve_source_choices(x, source_priority=None):
    if not {'ticker','source','source_rows'} <= set(x): raise ValueError("Missing source count fields")
    x=x.copy()
    if x[['ticker','source']].isna().any().any() or x.duplicated(['ticker','source']).any(): raise ValueError("Null or duplicate ticker/source")
    x.ticker=x.ticker.astype(str).str.upper(); x.source=x.source.astype(str)
    if source_priority is None:
        if x.groupby('ticker').source.nunique().gt(1).any(): raise ValueError("Multiple primary sources; explicit source priority required")
        x['source_priority']=1
    else:
        p=[str(v).strip() for v in source_priority if str(v).strip()]
        if not p or len(p)!=len(set(p)) or set(x.source)-set(p): raise ValueError("Priority must uniquely include every observed primary source")
        x['source_priority']=x.source.map({v:i+1 for i,v in enumerate(p)})
    x=x.sort_values(['ticker','source_priority','source'])
    y=x.groupby('ticker',as_index=False).head(1).copy()
    y['candidate_source_count']=x.groupby('ticker').source.nunique().reindex(y.ticker).to_numpy()
    y['selection_reason']='fixed source priority; row counts not used'
    return y[['ticker','source','source_rows','source_priority','candidate_source_count','selection_reason']]

def current_constituents_from_intervals(m):
    if not {'ticker','start','end'}<=set(m): raise ValueError("Membership requires ticker,start,end")
    x=m.loc[m.end.isna(),['ticker']].drop_duplicates().copy()
    x.ticker=x.ticker.astype(str).str.strip().str.upper()
    return x[x.ticker.ne('')].sort_values('ticker').reset_index(drop=True)

def apply_coverage_policy(x,min_price_coverage=.95,min_volume_coverage=.95):
    x=x.copy()
    cols=['coverage_price','coverage_20d','coverage_50d','coverage_200d','coverage_52w_low']
    if any(c not in x for c in cols): raise ValueError("Missing metric-specific coverage")
    for c in cols: x[c+'_flag']=x[c]>=min_price_coverage
    x['coverage_flag']=x.coverage_200d_flag
    for metric,flag in [('pct_above_20d','coverage_20d_flag'),('pct_above_20d_legacy','coverage_200d_flag'),('pct_above_50d','coverage_50d_flag'),('pct_above_50d_legacy','coverage_200d_flag'),('pct_above_200d','coverage_200d_flag'),('pct_within_1pct_52w_low','coverage_52w_low_flag')]:
        if metric in x: x[metric]=x[metric].where(x[flag])
    x['breadth_200d_status']=x.coverage_200d_flag.map({True:'VERIFIED',False:'UNVERIFIED'})
    x['breadth_52w_low_status']=x.coverage_52w_low_flag.map({True:'VERIFIED',False:'UNVERIFIED'})
    v=['volume_coverage_active','volume_coverage_directional_active','volume_coverage_directional']
    if any(c not in x for c in v): raise ValueError("Missing full-universe volume coverage")
    x['volume_coverage_flag']=(x[v]>=min_volume_coverage).all(axis=1)
    for a,b in [('advancing_volume_observed','advancing_volume'),('declining_volume_observed','declining_volume'),('up_volume_share_observed','up_volume_share')]:
        x[b]=x[a].where(x.volume_coverage_flag)
    x['volume_signal_status']=x.volume_coverage_flag.map({True:'VERIFIED',False:'UNVERIFIED'})
    return x

def main():
    p=argparse.ArgumentParser()
    for a in ['prices','membership']: p.add_argument('--'+a,required=True)
    p.add_argument('--output',default='sp500_breadth_v21.csv'); p.add_argument('--source-report',default='breadth_source_selection_v21.csv')
    p.add_argument('--source-priority'); p.add_argument('--min-coverage',type=float,default=.95); p.add_argument('--min-volume-coverage',type=float,default=.95)
    p.add_argument('--calendar'); p.add_argument('--membership-mode',choices=['point-in-time','current-constituents'],default='point-in-time')
    a=p.parse_args()
    if not 0<a.min_coverage<=1 or not 0<a.min_volume_coverage<=1: raise ValueError("Coverage thresholds must be in (0,1]")
    import duckdb
    con=duckdb.connect()
    def q(s): return Path(s).resolve().as_posix().replace("'","''")
    con.execute(f"CREATE TEMP VIEW raw AS SELECT CAST(date AS DATE) date,upper(trim(ticker)) ticker,CAST(close AS DOUBLE) close,CAST(stock_splits AS DOUBLE) stock_splits,CAST(volume AS DOUBLE) volume,trim(source) source FROM read_parquet('{q(a.prices)}')")
    bad=con.execute("SELECT * FROM raw WHERE date IS NULL OR ticker IS NULL OR ticker='' OR source IS NULL OR source='' LIMIT 5").fetchall()
    dup=con.execute("SELECT date,ticker,source,count(*) n FROM raw GROUP BY 1,2,3 HAVING n>1 LIMIT 5").fetchall()
    if bad or dup: raise ValueError(f"Invalid identifiers={bad}; duplicate rows={dup}")
    con.execute("CREATE TEMP VIEW prices AS SELECT * FROM raw WHERE close>0 AND close IS NOT NULL")
    counts=con.execute("SELECT ticker,source,count(*) source_rows FROM prices GROUP BY 1,2").df()
    prim,supp=split_primary_and_supplemental_sources(counts)
    chosen=resolve_source_choices(prim,a.source_priority.split(',') if a.source_priority else None)
    if len(supp):
        supp['item']=supp.source+':'+supp.source_rows.astype(str)
        extra=supp.groupby('ticker').item.agg('; '.join).reset_index(name='supplemental_sources')
    else: extra=pd.DataFrame(columns=['ticker','supplemental_sources'])
    report=chosen.merge(extra,on='ticker',how='left').fillna({'supplemental_sources':''})
    report.to_csv(a.source_report,index=False)
    con.register('choice',report[['ticker','source','source_priority']])
    con.execute("""CREATE TEMP VIEW selected AS SELECT p.*,c.source base_source FROM prices p JOIN choice c USING(ticker) WHERE p.source=c.source OR regexp_matches(p.source,'(-patch|-splice)$') OR p.source='carried-patch'""")
    dup=con.execute("SELECT date,ticker,count(*) n FROM selected GROUP BY 1,2 HAVING n>1 LIMIT 5").fetchall()
    if dup: raise ValueError(f"Duplicate date/ticker after patch/splice merge: {dup}")
    con.execute(f"""CREATE TEMP VIEW mi AS SELECT upper(trim(ticker)) ticker,CAST(start AS DATE) st,CAST("end" AS DATE) en FROM read_parquet('{q(a.membership)}')""")
    if a.membership_mode=='current-constituents':
        con.execute("CREATE TEMP VIEW mem AS SELECT DISTINCT ticker,DATE '1900-01-01' st,CAST(NULL AS DATE) en FROM mi WHERE en IS NULL")
        print("WARNING: current-constituent proxy is survivorship biased")
    else: con.execute("CREATE TEMP VIEW mem AS SELECT * FROM mi")
    bad=con.execute("SELECT * FROM mem WHERE ticker IS NULL OR st IS NULL OR (en IS NOT NULL AND en<=st) LIMIT 5").fetchall()
    ov=con.execute("""WITH z AS (SELECT *,lead(st) OVER(PARTITION BY ticker ORDER BY st) ns FROM mem) SELECT * FROM z WHERE ns IS NOT NULL AND (en IS NULL OR ns<en) LIMIT 5""").fetchall()
    if bad or ov: raise ValueError(f"Invalid membership={bad}; overlaps={ov}")
    if a.calendar:
        src=f"read_parquet('{q(a.calendar)}')" if Path(a.calendar).suffix.lower() in ('.parquet','.pq') else f"read_csv_auto('{q(a.calendar)}')"
        con.execute(f"CREATE TEMP VIEW cal AS SELECT date,lag(date) OVER(ORDER BY date) session_prev FROM (SELECT DISTINCT CAST(date AS DATE) date FROM {src} WHERE date IS NOT NULL)")
        calnote='explicit calendar'
    elif con.execute("SELECT count(*) FROM prices WHERE ticker='SPY'").fetchone()[0]:
        con.execute("CREATE TEMP VIEW cal AS SELECT date,row_number() OVER(ORDER BY date) session_seq,lag(date) OVER(ORDER BY date) session_prev FROM (SELECT DISTINCT date FROM prices WHERE ticker='SPY')"); calnote='SPY calendar'
    else:
        con.execute("CREATE TEMP VIEW cal AS SELECT date,row_number() OVER(ORDER BY date) session_seq,lag(date) OVER(ORDER BY date) session_prev FROM (SELECT DISTINCT date FROM prices)"); calnote='fallback union calendar; unverified'
    con.execute("""CREATE TEMP VIEW ind AS WITH s AS (SELECT p.*,c.session_prev,c.session_seq,
      CASE WHEN lower(base_source) IN ('tiingo','wiki','crsp') THEN p.close*EXP(-COALESCE(SUM(LN(CASE WHEN p.stock_splits IS NULL OR p.stock_splits=0 THEN 1.0 ELSE p.stock_splits END)) OVER(PARTITION BY p.ticker ORDER BY p.date ROWS BETWEEN 1 FOLLOWING AND UNBOUNDED FOLLOWING),0)) ELSE p.close END px
      FROM selected p JOIN cal c ON p.date=c.date),
      r AS (SELECT *,row_number() OVER(PARTITION BY ticker ORDER BY date) seq,
      avg(px) OVER(PARTITION BY ticker ORDER BY date ROWS BETWEEN 19 PRECEDING AND CURRENT ROW) m20,
      avg(px) OVER(PARTITION BY ticker ORDER BY date ROWS BETWEEN 49 PRECEDING AND CURRENT ROW) m50,
      avg(px) OVER(PARTITION BY ticker ORDER BY date ROWS BETWEEN 199 PRECEDING AND CURRENT ROW) m200,
      min(px) OVER(PARTITION BY ticker ORDER BY date ROWS BETWEEN 251 PRECEDING AND CURRENT ROW) l252,
      count(*) OVER(PARTITION BY ticker ORDER BY date ROWS BETWEEN 19 PRECEDING AND CURRENT ROW) n20,
      count(*) OVER(PARTITION BY ticker ORDER BY date ROWS BETWEEN 49 PRECEDING AND CURRENT ROW) n50,
      count(*) OVER(PARTITION BY ticker ORDER BY date ROWS BETWEEN 199 PRECEDING AND CURRENT ROW) n200,
      count(*) OVER(PARTITION BY ticker ORDER BY date ROWS BETWEEN 251 PRECEDING AND CURRENT ROW) n252, min(session_seq) OVER(PARTITION BY ticker ORDER BY date ROWS BETWEEN 19 PRECEDING AND CURRENT ROW) f20, min(session_seq) OVER(PARTITION BY ticker ORDER BY date ROWS BETWEEN 49 PRECEDING AND CURRENT ROW) f50, min(session_seq) OVER(PARTITION BY ticker ORDER BY date ROWS BETWEEN 199 PRECEDING AND CURRENT ROW) f200, min(session_seq) OVER(PARTITION BY ticker ORDER BY date ROWS BETWEEN 251 PRECEDING AND CURRENT ROW) f252,
      lag(px) OVER(PARTITION BY ticker ORDER BY date) prev,lag(date) OVER(PARTITION BY ticker ORDER BY date) prevdate FROM s)
      SELECT *,(n20=20 AND session_seq-f20=19) full20,(n50=50 AND session_seq-f50=49) full50,(n200=200 AND session_seq-f200=199) full200,(n252=252 AND session_seq-f252=251) full252,
      CASE WHEN prev IS NULL OR prevdate IS DISTINCT FROM session_prev THEN NULL WHEN px>prev THEN 1 WHEN px<prev THEN -1 ELSE 0 END direction,
      CASE WHEN prev IS NULL OR prevdate IS DISTINCT FROM session_prev OR volume IS NULL OR volume<=0 THEN NULL WHEN px>prev THEN volume ELSE 0 END upvol,
      CASE WHEN prev IS NULL OR prevdate IS DISTINCT FROM session_prev OR volume IS NULL OR volume<=0 THEN NULL WHEN px<prev THEN volume ELSE 0 END downvol,
      CASE WHEN prev IS NULL OR prevdate IS DISTINCT FROM session_prev OR volume IS NULL OR volume<=0 THEN NULL ELSE volume END dirvol FROM r""")
    con.execute("""CREATE TEMP VIEW mt AS SELECT i.* FROM ind i JOIN mem m ON i.ticker=m.ticker AND i.date>=m.st AND (m.en IS NULL OR i.date<m.en)""")
    x=con.execute("""WITH ac AS (SELECT c.date,count(*) active FROM cal c JOIN mem m ON c.date>=m.st AND (m.en IS NULL OR c.date<m.en) GROUP BY c.date),
    d AS (SELECT date,count(*) priced,count(*) FILTER(WHERE full20) e20,count(*) FILTER(WHERE full50) e50,count(*) FILTER(WHERE full200) e200,count(*) FILTER(WHERE full252) e252,
    100.0*count(*) FILTER(WHERE full20 AND px>m20)/NULLIF(count(*) FILTER(WHERE full20),0) b20,
    100.0*count(*) FILTER(WHERE full50 AND px>m50)/NULLIF(count(*) FILTER(WHERE full50),0) b50,
    100.0*count(*) FILTER(WHERE full200 AND px>m200)/NULLIF(count(*) FILTER(WHERE full200),0) b200,
    100.0*count(*) FILTER(WHERE full252 AND px<=l252*1.01)/NULLIF(count(*) FILTER(WHERE full252),0) low52,
    count(*) FILTER(WHERE direction=1) adv,count(*) FILTER(WHERE direction=-1) dec,
    count(*) FILTER(WHERE volume>0) voln,count(*) FILTER(WHERE dirvol IS NOT NULL) dirn,count(*) FILTER(WHERE direction IS NOT NULL) dirbase,
    sum(upvol) upv,sum(downvol) dnv,sum(upvol)/NULLIF(sum(upvol)+sum(downvol),0) upshare FROM mt GROUP BY date)
    SELECT ac.date,ac.active,coalesce(priced,0) priced,1.0*coalesce(priced,0)/active coverage_price,
    coalesce(e20,0) e20,coalesce(e50,0) e50,coalesce(e200,0) e200,coalesce(e252,0) e252,
    1.0*coalesce(e20,0)/active coverage_20d,1.0*coalesce(e50,0)/active coverage_50d,1.0*coalesce(e200,0)/active coverage_200d,1.0*coalesce(e252,0)/active coverage_52w_low,
    b20 pct_above_20d,b50 pct_above_50d,b200 pct_above_200d,low52 pct_within_1pct_52w_low,
    coalesce(adv,0) advancers,coalesce(dec,0) decliners,coalesce(voln,0) volume_observation_count,
    1.0*coalesce(voln,0)/active volume_coverage_active,1.0*coalesce(dirn,0)/NULLIF(dirbase,0) volume_coverage_directional,
    1.0*coalesce(dirn,0)/active volume_coverage_directional_active,upv advancing_volume_observed,dnv declining_volume_observed,upshare up_volume_share_observed,
    coalesce(dirbase,0) direction_observation_count FROM ac LEFT JOIN d USING(date) ORDER BY date""").df()
    x=apply_coverage_policy(x,a.min_coverage,a.min_volume_coverage)
    x['calendar_source']=calnote;x['calendar_verified']=not calnote.startswith('fallback')
    x['membership_mode']=a.membership_mode;x['membership_bias_note']='point-in-time' if a.membership_mode=='point-in-time' else 'survivorship-biased current constituent proxy'
    x.to_csv(a.output,index=False,date_format='%Y-%m-%d')
    print(f"Saved {len(x)} dates: {x.date.min()} to {x.date.max()} ({calnote})")

if __name__=='__main__': main()
