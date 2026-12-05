#!/usr/bin/env python3
"""Descriptive IEF-vs-SHY rate-regime attribution during frozen strategy defensive days.

Uses the canonical ETF price parquet and FRED DGS10/DGS2. Does not alter signals.
Rate regimes are classified retrospectively by trailing 63-session yield change:
falling <= -0.25 percentage points; rising >= +0.25; otherwise stable.
"""
import argparse, os, json
import duckdb
import numpy as np
import pandas as pd

PRICE_URL = "https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet"
FRED_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10,DGS2&cosd=2007-01-01&coed=2026-12-03"

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--equity",default="research_output/daily_equity.csv")
    ap.add_argument("--out",default="rate_output")
    ap.add_argument("--price-url",default=PRICE_URL)
    ap.add_argument("--fred-url",default=FRED_URL)
    args=ap.parse_args()
    os.makedirs(args.out,exist_ok=True)

    eq=pd.read_csv(args.equity,parse_dates=["date"])
    # IEF strategy dates define defensive exposure intervals. The same dates are
    # used for SHY, avoiding any difference in signal timing.
    ie=eq[eq.strategy=="IEF_0bps"].set_index("date")
    if ie.empty: raise RuntimeError("IEF_0bps strategy series missing from daily_equity.csv")
    defensive=ie["defensive_weight"]>0.5

    con=duckdb.connect()
    con.execute("INSTALL httpfs; LOAD httpfs;")
    q=f"""SELECT CAST(date AS DATE) date,ticker,adj_close
           FROM read_parquet('{args.price_url}')
           WHERE ticker IN ('IEF','SHY') AND date >= DATE '2007-01-01'
           ORDER BY date,ticker"""
    px=con.execute(q).df()
    px["date"]=pd.to_datetime(px["date"])
    close=px.pivot(index="date",columns="ticker",values="adj_close").dropna()
    rets=close.pct_change()

    yields=pd.read_csv(args.fred_url)
    yields.columns=[c.strip() for c in yields.columns]
    date_col=yields.columns[0]
    yields[date_col]=pd.to_datetime(yields[date_col])
    yields=yields.rename(columns={date_col:"date"}).set_index("date")
    for c in ["DGS10","DGS2"]:
        yields[c]=pd.to_numeric(yields[c],errors="coerce")
    # FRED values are percent yields; differences are percentage points.
    y10_63=yields["DGS10"]-yields["DGS10"].shift(63)
    y2_63=yields["DGS2"]-yields["DGS2"].shift(63)
    regime=pd.Series("stable",index=yields.index)
    regime[y10_63<=-0.25]="falling"
    regime[y10_63>=0.25]="rising"

    d=pd.concat([rets[["IEF","SHY"]],yields[["DGS10","DGS2"]],y10_63.rename("DGS10_change_63d"),y2_63.rename("DGS2_change_63d"),regime.rename("rate_regime")],axis=1)
    d=d.join(defensive.rename("defensive_day"),how="inner").dropna(subset=["IEF","SHY","DGS10_change_63d"])
    d["IEF_minus_SHY"]=d["IEF"]-d["SHY"]
    d["in_defensive_period"]=d["defensive_day"].astype(bool)

    summaries=[]
    for scope,g in [("all_dates",d),("strategy_defensive_days",d[d.in_defensive_period])]:
        for reg,h in g.groupby("rate_regime"):
            for asset in ["IEF","SHY"]:
                r=h[asset]
                summaries.append({"scope":scope,"rate_regime":reg,"asset":asset,"observations":len(r),
                    "compounded_return":float((1+r).prod()-1),"annualized_return":float((1+r).prod()**(252/len(r))-1) if len(r)>0 else np.nan,
                    "annualized_volatility":float(r.std(ddof=1)*np.sqrt(252)) if len(r)>1 else np.nan,
                    "positive_day_pct":float((r>0).mean()) if len(r)>0 else np.nan})
            spread=h["IEF_minus_SHY"]
            summaries.append({"scope":scope,"rate_regime":reg,"asset":"IEF_minus_SHY","observations":len(spread),
                "compounded_return":np.nan,"annualized_return":float(spread.mean()*252),
                "annualized_volatility":float(spread.std(ddof=1)*np.sqrt(252)) if len(spread)>1 else np.nan,
                "positive_day_pct":float((spread>0).mean())})
    pd.DataFrame(summaries).to_csv(os.path.join(args.out,"rate_regime_summary.csv"),index=False)
    d.to_csv(os.path.join(args.out,"daily_rate_join.csv"))
    meta={"price_source":args.price_url,"yield_source":args.fred_url,"yield_series":{"DGS10":"10-year Treasury constant maturity yield","DGS2":"2-year Treasury constant maturity yield"},
          "regime_rule":"retrospective trailing 63-session DGS10 change: falling <= -0.25 percentage points; rising >= +0.25; otherwise stable",
          "defensive_day_rule":"use dates when frozen SPY/XLU->IEF 0bps strategy defensive_weight > 0.5; compare IEF and SHY on exactly the same dates",
          "caveat":"Descriptive attribution, not a tradable signal. FRED yield changes are not ETF duration-adjusted returns."}
    with open(os.path.join(args.out,"methodology.json"),"w") as f: json.dump(meta,f,indent=2)
    print(pd.DataFrame(summaries).to_string(index=False))
    print(json.dumps(meta,indent=2))
if __name__=="__main__": main()
