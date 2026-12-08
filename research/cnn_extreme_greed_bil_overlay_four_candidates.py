#!/usr/bin/env python3
"""Independent CNN Fear & Greed 10% BIL overlay on four frozen candidates.

CNN score >=75: at the next XNYS session open, move 10% of portfolio NAV
pro-rata from the candidate's current target holdings to BIL.
CNN score 45..55 inclusive: if the 10% sleeve is in BIL, reinvest it
pro-rata into that candidate's then-current target holdings at the next open.
No other candidate rules change. This is a diagnostic adjusted-open proxy.
"""
import argparse, hashlib, json, os
from datetime import datetime, timezone
import duckdb
import numpy as np
import pandas as pd
import exchange_calendars as xc

CORE = ["SPY", "XLU", "QQQ", "IEF", "XLP"]
ALL_TICKERS = CORE + ["BIL"]
START = pd.Timestamp("2011-01-03")
END = pd.Timestamp("2026-12-03")
CNN_URL = "https://raw.githubusercontent.com/whit3rabbit/fear-greed-data/main/fear-greed.csv"
PRICE_URL = "https://github.com/Johnbrick123/sp500-data/releases/download/data/prices.parquet"
COST_BPS = 5.0
INITIAL_CAPITAL = 100000.0
EXIT_SCORE = 75.0
REENTRY_LOW = 45.0
REENTRY_HIGH = 55.0
BIL_WEIGHT = 0.10

def wilder_rsi(values, period=14):
    x = pd.Series(values, dtype=float)
    delta = x.diff()
    gains, losses = delta.clip(lower=0), -delta.clip(upper=0)
    out = pd.Series(np.nan, index=x.index, dtype=float)
    if len(x) <= period:
        return out
    ag = gains.iloc[1:period+1].mean()
    al = losses.iloc[1:period+1].mean()
    def calc(g, l):
        if l == 0:
            return 100.0 if g > 0 else 50.0
        return 100.0 - 100.0 / (1.0 + g/l)
    out.iloc[period] = calc(ag, al)
    for i in range(period+1, len(x)):
        ag = ((period-1)*ag + gains.iloc[i]) / period
        al = ((period-1)*al + losses.iloc[i]) / period
        out.iloc[i] = calc(ag, al)
    return out

def weights_for_variant(dates, base_signal, qqq_leads, qqq_weight):
    rows = []
    w = {"SPY":1.0,"QQQ":0.0,"IEF":0.0,"XLP":0.0}
    for i, dt in enumerate(dates):
        if i > 0 and dt.to_period("M") != dates[i-1].to_period("M"):
            signal_month = dates[i-1].to_period("M")
            signal = base_signal.get(signal_month, np.nan)
            if pd.notna(signal):
                if not bool(signal):
                    w = {"SPY":0.0,"QQQ":0.0,"IEF":0.75,"XLP":0.25}
                else:
                    lead = bool(qqq_leads.get(signal_month, False))
                    q = qqq_weight if lead else 0.0
                    w = {"SPY":1.0-q,"QQQ":q,"IEF":0.0,"XLP":0.0}
        rows.append(w.copy())
    return pd.DataFrame(rows,index=dates)

def metrics(returns, equity, turnover, changes, exit_count, reentry_count,
            bil_days, label):
    r = returns.iloc[1:]
    years = (equity.index[-1] - equity.index[0]).days / 365.25
    peak = equity.cummax()
    sd = r.std(ddof=1)
    return {
        "strategy": label,
        "start_equity_date": str(equity.index[0].date()),
        "first_return_date": str(r.index[0].date()) if len(r) else None,
        "end_date": str(equity.index[-1].date()),
        "observations_including_initial_valuation": int(len(equity)),
        "ending_value_100k": float(equity.iloc[-1]),
        "CAGR": float((equity.iloc[-1]/INITIAL_CAPITAL)**(1/years)-1),
        "max_drawdown": float((equity/peak-1).min()),
        "annualized_volatility": float(sd*np.sqrt(252)),
        "Sharpe_rf0": float(r.mean()/sd*np.sqrt(252)) if sd and np.isfinite(sd) else None,
        "one_way_turnover": float(turnover),
        "allocation_changes": int(changes),
        "CNN_extreme_greed_exits": int(exit_count),
        "CNN_neutral_reentries": int(reentry_count),
        "sessions_with_10pct_BIL_sleeve": int(bil_days),
        "BIL_sleeve_session_share": float(bil_days/max(1,len(r))),
    }

def simulate(label, base_weights, opn, close, bil_distribution, cnn_score, overlay):
    dates = base_weights.index
    start_pos = dates.get_loc(START)
    if not isinstance(start_pos, (int, np.integer)):
        raise RuntimeError("Could not identify CNN overlap start in price calendar")
    dates = dates[start_pos:]
    base_weights = base_weights.loc[dates]
    if dates[0] != START:
        raise RuntimeError(f"Expected overlap start {START.date()}, got {dates[0].date()}")

    # Initial capital is marked at the first CNN date's close. The first CNN
    # observation can therefore only change holdings at the next session open.
    base0 = base_weights.iloc[0].to_dict()
    active_bil = False
    eff = {k:0.0 for k in ALL_TICKERS}
    for k,v in base0.items():
        eff[k] = (1-BIL_WEIGHT)*v if overlay else v
    if overlay:
        eff["BIL"] = BIL_WEIGHT if active_bil else 0.0
    wealth = INITIAL_CAPITAL
    equity=[wealth]
    ret_values=[0.0]
    ret_dates=[dates[0]]
    daily_rows=[{"date":dates[0],"strategy":label,"daily_return":0.0,
                 "equity":wealth,"CNN_score":float(cnn_score.loc[dates[0]]),
                 "overlay_in_BIL":False,**{f"{k}_weight":eff[k] for k in ALL_TICKERS}}]
    event_rows=[]
    turnover_total=0.0
    changes=0
    exits=0
    reentries=0
    bil_days=0

    for i in range(1,len(dates)):
        prev,dt=dates[i-1],dates[i]
        base_target=base_weights.loc[dt].to_dict()
        score=float(cnn_score.loc[prev]) if pd.notna(cnn_score.loc[prev]) else np.nan
        new_active=active_bil
        event=None
        if overlay and np.isfinite(score):
            if (not active_bil) and score >= EXIT_SCORE:
                new_active=True
                event="EXTREME_GREED_TO_BIL"
                exits += 1
            elif active_bil and REENTRY_LOW <= score <= REENTRY_HIGH:
                new_active=False
                event="NEUTRAL_REENTRY"
                reentries += 1

        target={k:0.0 for k in ALL_TICKERS}
        for k,v in base_target.items():
            target[k]=(1-BIL_WEIGHT)*v if (overlay and new_active) else v
        if overlay and new_active:
            target["BIL"]=BIL_WEIGHT

        # Overnight gap uses holdings carried from the prior close.
        gap=0.0
        for k in ALL_TICKERS:
            if eff[k]:
                if k=="BIL":
                    gap += eff[k]*((opn.loc[dt,k]+bil_distribution.loc[dt])/close.loc[prev,k]-1.0)
                else:
                    gap += eff[k]*(opn.loc[dt,k]/close.loc[prev,k]-1.0)
        # Intraday return uses target holdings after all signals execute at open.
        intraday=0.0
        for k in ALL_TICKERS:
            if target[k]:
                intraday += target[k]*(close.loc[dt,k]/opn.loc[dt,k]-1.0)
        turnover=sum(abs(target[k]-eff[k]) for k in ALL_TICKERS)
        cost=turnover*COST_BPS/10000.0
        dayret=(1+gap)*(1-cost)*(1+intraday)-1
        wealth *= (1+dayret)
        equity.append(wealth); ret_values.append(dayret); ret_dates.append(dt)
        if turnover > 1e-12:
            changes += 1
        turnover_total += turnover
        if new_active:
            bil_days += 1
        if event:
            event_rows.append({
                "strategy":label,"signal_date":str(prev.date()),
                "execution_date":str(dt.date()),"CNN_score_at_signal":score,
                "event":event,"BIL_weight_after_execution":target["BIL"],
                "base_weights_after_execution":json.dumps(base_target,sort_keys=True)
            })
        daily_rows.append({"date":dt,"strategy":label,"daily_return":dayret,
            "equity":wealth,"CNN_score":score,"overlay_in_BIL":bool(new_active),
            **{f"{k}_weight":target[k] for k in ALL_TICKERS}})
        eff=target
        active_bil=new_active

    idx=pd.DatetimeIndex(ret_dates)
    r=pd.Series(ret_values,index=idx)
    e=pd.Series(equity,index=idx)
    summary=metrics(r,e,turnover_total,changes,exits,reentries,bil_days,label)
    return summary,pd.DataFrame(daily_rows),pd.DataFrame(event_rows)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--parquet",required=True)
    ap.add_argument("--cnn-csv",required=True)
    ap.add_argument("--bil-csv",required=True)
    ap.add_argument("--bil-distributions",required=True)
    ap.add_argument("--prices-sha256",default="")
    ap.add_argument("--cnn-sha256",default="")
    ap.add_argument("--bil-sha256",default="")
    ap.add_argument("--bil-dist-sha256",default="")
    ap.add_argument("--out",default="cnn_extreme_greed_bil_overlay_output")
    a=ap.parse_args()
    os.makedirs(a.out,exist_ok=True)

    con=duckdb.connect()
    raw=con.execute(f"""
        SELECT CAST(date AS DATE) AS date,ticker,open,close,adj_close,source
        FROM read_parquet('{a.parquet}')
        WHERE ticker IN ('SPY','XLU','QQQ','IEF','XLP')
          AND date >= DATE '2005-01-01'
          AND date <= DATE '{END.date()}'
        ORDER BY date,ticker
    """).df()
    if raw.empty:
        raise RuntimeError("Canonical prices Parquet returned no rows")
    raw["date"]=pd.to_datetime(raw["date"])
    if raw.duplicated(["date","ticker"]).any():
        raise RuntimeError("Duplicate date/ticker price rows")
    if raw[["open","close","adj_close"]].isna().any().any():
        raise RuntimeError("Null OHLC/adjusted-close data; no silent fill/drop permitted")
    if (raw[["open","close","adj_close"]] <= 0).any().any():
        raise RuntimeError("Nonpositive price")
    found=set(raw.ticker.unique())
    if found != set(CORE):
        raise RuntimeError(f"Core ticker coverage mismatch: {sorted(found)}")
    raw["adj_open"]=raw["open"]*raw["adj_close"]/raw["close"]
    close=raw.pivot(index="date",columns="ticker",values="adj_close").sort_index()
    opn=raw.pivot(index="date",columns="ticker",values="adj_open").sort_index()

    # BIL is not in the canonical Parquet. Download its full Yahoo daily
    # OHLC history (Yahoo OHLC is split-adjusted but dividend-excluded) and
    # pair it with the preserved reconciled SSGA distribution ledger, whose
    # cash amounts are already converted to Yahoo's post-reverse-split basis.
    bil=pd.read_csv(a.bil_csv)
    bil["date"]=pd.to_datetime(bil["date"])
    bil=bil.loc[(bil["date"]>=START)&(bil["date"]<=END)].copy()
    if bil["date"].duplicated().any():
        raise RuntimeError("Duplicate BIL dates")
    dist=pd.read_csv(a.bil_distributions)
    dist["date"]=pd.to_datetime(dist["date"])
    dist["ssga_distribution_split_adjusted"]=pd.to_numeric(
        dist["ssga_distribution_split_adjusted"],errors="coerce").fillna(0.0)
    dist_map=dist.groupby("date")["ssga_distribution_split_adjusted"].sum()
    bil=bil.set_index("date").sort_index()
    bil_dist=dist_map.reindex(bil.index).fillna(0.0)
    bil_open=pd.to_numeric(bil["open"],errors="coerce")
    bil_close=pd.to_numeric(bil["close"],errors="coerce")
    if bil_open.isna().any() or bil_close.isna().any() or (bil_open<=0).any() or (bil_close<=0).any():
        raise RuntimeError("Invalid BIL OHLC values")
    close["BIL"]=bil_close.reindex(close.index)
    opn["BIL"]=bil_open.reindex(opn.index)
    bil_distribution=bil_dist.reindex(close.index).fillna(0.0)

    core_dates=close[CORE].dropna().index.intersection(opn[CORE].dropna().index)
    core_dates=core_dates[core_dates <= END]
    # Validate every core asset and BIL on the actual CNN-overlap XNYS calendar.
    cal=xc.get_calendar("XNYS")
    expected=cal.sessions_in_range(START,END)
    expected=pd.DatetimeIndex(expected).tz_localize(None)
    for ticker in CORE:
        observed=pd.DatetimeIndex(raw.loc[(raw.ticker==ticker)&
            (raw.date>=START)&(raw.date<=END),"date"].sort_values().unique())
        missing=expected.difference(observed)
        extra=observed.difference(expected)
        if len(missing) or len(extra):
            raise RuntimeError(f"{ticker} CNN-period calendar mismatch: missing={list(missing[:5])}, extra={list(extra[:5])}")
    observed_bil=pd.DatetimeIndex(bil.index)
    missing_bil=expected.difference(observed_bil)
    extra_bil=observed_bil.difference(expected)
    if len(missing_bil) or len(extra_bil):
        raise RuntimeError(f"BIL CNN-period calendar mismatch: missing={list(missing_bil[:5])}, extra={list(extra_bil[:5])}")
    if START not in core_dates or END not in core_dates:
        raise RuntimeError("CNN overlap endpoints not present in core common calendar")
    test_dates=expected
    if not test_dates.equals(pd.DatetimeIndex(core_dates[(core_dates>=START)&(core_dates<=END)])):
        raise RuntimeError("Core candidate calendar differs from independent XNYS sessions")

    cnn=pd.read_csv(a.cnn_csv)
    required={"Date","Fear Greed","Rating"}
    if not required.issubset(cnn.columns):
        raise RuntimeError(f"CNN CSV schema mismatch: {cnn.columns.tolist()}")
    cnn["Date"]=pd.to_datetime(cnn["Date"],errors="coerce")
    cnn["Fear Greed"]=pd.to_numeric(cnn["Fear Greed"],errors="coerce")
    cnn=cnn.dropna(subset=["Date","Fear Greed"]).sort_values("Date")
    # The source contains a duplicated latest-day row after our fixed test
    # cutoff; restrict to the overlap before enforcing unique dates.
    cnn=cnn.loc[(cnn["Date"]<=END)&(cnn["Date"]>=START)]
    if cnn["Date"].duplicated().any():
        raise RuntimeError("Duplicate CNN observation dates inside the test window")
    cnn=cnn.set_index("Date")
    if cnn.empty or cnn.index.min()>START:
        raise RuntimeError("CNN series does not cover the overlap start")
    if cnn["Fear Greed"].min()<0 or cnn["Fear Greed"].max()>100:
        raise RuntimeError("CNN score outside 0..100")
    cnn_score=cnn["Fear Greed"].reindex(test_dates).ffill()
    if cnn_score.isna().any():
        raise RuntimeError("CNN score unavailable on one or more test sessions")
    cnn_rating=cnn["Rating"].reindex(test_dates).ffill()

    monthly=close[["SPY","XLU"]].resample("ME").last().dropna()
    ratio=monthly["SPY"]/monthly["XLU"]
    in_sample=ratio[ratio.index>=pd.Timestamp("2007-01-01")]
    momentum=in_sample/in_sample.shift(10)-1
    base_signal=momentum.gt(0).where(momentum.notna())
    monthly_rsi=close[["SPY","QQQ"]].resample("ME").last().dropna()
    rsi_spy=wilder_rsi(monthly_rsi["SPY"],14)
    rsi_qqq=wilder_rsi(monthly_rsi["QQQ"],14)
    qqq_leads=(rsi_qqq>rsi_spy).fillna(False)
    bmap=dict(zip(base_signal.index.to_period("M"),base_signal))
    qmap=dict(zip(monthly_rsi.index.to_period("M"),qqq_leads))

    # Build frozen base target allocations across the full common core calendar.
    summaries=[]; daily_outputs=[]; events=[]
    variants=[
        (0.00,"Leading Candidate A — SPY/XLU 10m, IEF/XLP defensive"),
        (1.00,"Challenger 1 — 100% QQQ when QQQ RSI leads"),
        (0.50,"Challenger 2 — 50% QQQ / 50% SPY when QQQ RSI leads"),
        (0.25,"Challenger 3 — 25% QQQ / 75% SPY when QQQ RSI leads"),
    ]
    for q_weight,base_label in variants:
        bw=weights_for_variant(core_dates,bmap,qmap,q_weight).reindex(core_dates)
        # Keep only the common CNN-period sessions after independent validation.
        bw=bw.loc[test_dates]
        base_name=base_label+" — matched base"
        overlay_name=base_label+" — CNN 10% BIL overlay"
        base_summary,base_daily,base_events=simulate(base_name,bw,opn,close,bil_distribution,cnn_score,False)
        over_summary,over_daily,over_events=simulate(overlay_name,bw,opn,close,bil_distribution,cnn_score,True)
        summaries.extend([base_summary,over_summary])
        daily_outputs.extend([base_daily,over_daily])
        if not over_events.empty:
            events.append(over_events)

    summary=pd.DataFrame(summaries)
    # Paired deltas relative to each matched base, with same CNN overlap and dates.
    delta_rows=[]
    for q_weight,base_label in variants:
        b=summary.loc[summary.strategy==base_label+" — matched base"].iloc[0]
        o=summary.loc[summary.strategy==base_label+" — CNN 10% BIL overlay"].iloc[0]
        delta_rows.append({
            "candidate":base_label,
            "base_ending_value":b.ending_value_100k,
            "overlay_ending_value":o.ending_value_100k,
            "ending_value_difference":o.ending_value_100k-b.ending_value_100k,
            "base_CAGR":b.CAGR,"overlay_CAGR":o.CAGR,"CAGR_difference_pp":100*(o.CAGR-b.CAGR),
            "base_max_drawdown":b.max_drawdown,"overlay_max_drawdown":o.max_drawdown,
            "max_drawdown_difference_pp":100*(o.max_drawdown-b.max_drawdown),
            "base_volatility":b.annualized_volatility,"overlay_volatility":o.annualized_volatility,
            "base_Sharpe":b.Sharpe_rf0,"overlay_Sharpe":o.Sharpe_rf0,
            "base_turnover":b.one_way_turnover,"overlay_turnover":o.one_way_turnover,
            "extreme_greed_exits":o.CNN_extreme_greed_exits,
            "neutral_reentries":o.CNN_neutral_reentries,
            "BIL_sessions":o.sessions_with_10pct_BIL_sleeve,
        })
    delta=pd.DataFrame(delta_rows)
    daily=pd.concat(daily_outputs,ignore_index=True)
    event_df=pd.concat(events,ignore_index=True) if events else pd.DataFrame()
    summary.to_csv(os.path.join(a.out,"summary.csv"),index=False)
    delta.to_csv(os.path.join(a.out,"paired_comparison.csv"),index=False)
    daily.to_csv(os.path.join(a.out,"daily_equity_and_weights.csv"),index=False)
    event_df.to_csv(os.path.join(a.out,"overlay_events.csv"),index=False)
    cnn_out=pd.DataFrame({"date":test_dates,"CNN_score":cnn_score.values,"CNN_rating":cnn_rating.values})
    cnn_out.to_csv(os.path.join(a.out,"cnn_aligned_daily.csv"),index=False)

    methodology={
        "experiment":"Independent CNN Fear & Greed 10% BIL overlay on all four frozen candidates",
        "portfolio_overlap_start":str(START.date()),"portfolio_end":str(END.date()),
        "overlap_sessions":len(test_dates),"initial_capital":INITIAL_CAPITAL,
        "transaction_cost_bps_per_traded_side":COST_BPS,
        "CNN_source_url":CNN_URL,"CNN_input_sha256":a.cnn_sha256,
        "CNN_pre_2021_provenance":"Frozen third-party archive from 2011-01-03 through 2021-01-29, compiled from HackingtheMarkets and OpenStockAlert; 2021-02-01 onward is the direct CNN endpoint series.",
        "prices_source_url":PRICE_URL,"prices_input_sha256":a.prices_sha256,
        "BIL_daily_input":"Yahoo Finance BIL daily OHLC downloaded by workflow, auto_adjust=False; Yahoo OHLC is split-adjusted and dividend-excluded",
        "BIL_daily_input_sha256":a.bil_sha256,
        "BIL_official_distribution_input":"User Library BIL_distribution_ledger_reconciled_2026-12-07.csv, including reverse-split adjustment and the documented 2022-03-01 override",
        "BIL_distribution_input_sha256":a.bil_dist_sha256,
        "CNN_raw_first_date":str(cnn.index.min().date()),"CNN_raw_last_date":str(cnn.index.max().date()),
        "CNN_first_available_score":float(cnn["Fear Greed"].iloc[0]),
        "CNN_exit_trigger":"Fear Greed score >=75 (Extreme Greed), signal observed after close, execute next XNYS session open",
        "CNN_reentry_trigger":"Fear Greed score 45 through 55 inclusive (Neutral), only after overlay has previously moved sleeve to BIL; execute next XNYS session open",
        "overlay_allocation":"While active, 10% of portfolio NAV is allocated to BIL and 90% remains invested pro-rata in the candidate's contemporaneous base-model target allocation. On Neutral, restore the 10% sleeve pro-rata to the candidate's then-current base allocation.",
        "state_logic":"One 10% BIL sleeve only; no repeated trims while active; it remains in BIL through Greed, Fear, and Extreme Fear until Neutral is observed.",
        "candidate_rules":"Unmodified monthly SPY/XLU 10-month ratio regime; QQQ RSI sizing candidates use 14-month monthly Wilder RSI leadership. Monthly candidate changes still execute next common XNYS open.",
        "execution":"Gap return uses prior-close effective holdings; base model and CNN overlay target changes execute at current-session open; intraday return uses new target weights. adjusted_open = raw_open * adjusted_close / raw_close. Costs apply to absolute portfolio-weight turnover.",
        "accounting":"Core ETF returns use adjusted-open proxy from canonical Parquet. BIL uses Yahoo split-adjusted, dividend-excluded OHLC plus the reconciled SSGA distribution ledger; distributions are credited to prior-close BIL holders on ex-date before the open. This remains an exploratory mixed-source proxy, not a fully reconciled all-assets explicit-cashflow engine.",
        "data_handling":"CNN observations are carried forward only from the most recent published observation to the next XNYS session; no look-ahead. No missing core/BIL price observations are forward-filled. BIL ex-date cash distributions are sourced from the official SSGA ledger.",
        "price_validation":"All five core ETFs and BIL checked against the independent XNYS calendar for every session from 2011-01-03 through the test end.",
        "variants":[{"candidate":x[1],"qqq_weight_when_leading":x[0]} for x in variants],
        "caveats":["Pre-2021 Fear & Greed observations are reconstructed from third-party historical archives, not direct CNN endpoint observations; scores are used as supplied without interpolation of missing archive dates beyond carrying the last published observation to the next XNYS session.",
                   "Core ETF adjusted-open returns remain a proxy. BIL uses split-adjusted Yahoo OHLC plus the reconciled SSGA distribution ledger; the overall portfolio remains a mixed-source proxy rather than a fully reconciled all-assets explicit-cashflow engine.",
                   "The 10% reduction is applied pro-rata to the candidate's then-current allocation, preserving its relative holdings in the remaining 90%.",
                   "No candidate signal, allocation, or monthly decision rule is modified."]
    }
    with open(os.path.join(a.out,"methodology.json"),"w") as f:
        json.dump(methodology,f,indent=2)
    manifest={}
    for fn in ["summary.csv","paired_comparison.csv","daily_equity_and_weights.csv",
               "overlay_events.csv","cnn_aligned_daily.csv","methodology.json"]:
        path=os.path.join(a.out,fn)
        with open(path,"rb") as f: blob=f.read()
        manifest[fn]={"bytes":len(blob),"sha256":hashlib.sha256(blob).hexdigest()}
    manifest["inputs"]={"prices_sha256":a.prices_sha256,"cnn_sha256":a.cnn_sha256,
        "bil_daily_sha256":a.bil_sha256,"bil_distributions_sha256":a.bil_dist_sha256}
    with open(os.path.join(a.out,"output_hashes.json"),"w") as f:
        json.dump(manifest,f,indent=2)
    print("\nPAIRED OVERLAY COMPARISON\n",delta.to_string(index=False))
    print("\nFULL SUMMARY\n",summary.to_string(index=False))
    print("\nCNN rows:",len(cnn),"first:",cnn.index.min(),"last:",cnn.index.max())
    print("XNYS sessions:",len(test_dates),"Extreme Greed score days:",int((cnn_score>=EXIT_SCORE).sum()),
          "Neutral score days:",int(cnn_score.between(REENTRY_LOW,REENTRY_HIGH).sum()))
if __name__=="__main__":
    main()
