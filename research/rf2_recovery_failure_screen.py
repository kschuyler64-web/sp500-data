#!/usr/bin/env python3
"""Explicit-cashflow RF2 recovery-failure challenger on frozen client-ready A/B."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
sys.path.insert(0,str(ROOT/"audit"))
import combined_cnn_extreme_fear_dgs10_half_bil_ablation as model
import audit.client_ready_ab_bil_explicit_cashflow_v1 as engine

CORE=engine.CORE
ALL=engine.ALL
RF2_VARIANTS=["CONTROL","RF2_A","RF2_B","RF2_C"]

def sha256(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda:f.read(8*1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def load_breadth(path,dates):
    b=pd.read_csv(path,parse_dates=["date"]).set_index("date").sort_index()
    if b.index.duplicated().any(): raise ValueError("Duplicate breadth dates")
    b=b.reindex(dates)
    required=["pct_above_50d","coverage_price_flag","coverage_50d_flag",
              "calendar_verified","membership_mode"]
    if b[required].isna().any().any(): raise ValueError("Missing breadth rows/quality fields on price calendar")
    if not (b.coverage_price_flag.astype(bool)&b.coverage_50d_flag.astype(bool)&
            b.calendar_verified.astype(bool)&b.membership_mode.eq("point-in-time")).all():
        raise ValueError("Breadth quality/membership validation failed")
    if b.pct_above_50d.isna().any(): raise ValueError("Missing 50-day breadth values")
    return b

def rf2_flags(rawclose,breadth):
    spy=rawclose.SPY.astype(float)
    sma5=spy.rolling(5,min_periods=5).mean()
    sma20=spy.rolling(20,min_periods=20).mean()
    below5=spy<sma5
    below20=spy<sma20
    down=(breadth.pct_above_50d.diff()<0).astype(int)
    breadth_weak=down.rolling(5,min_periods=5).sum()>=3
    return pd.DataFrame({
      "sma5":sma5,"sma20":sma20,"pct_above_50d":breadth.pct_above_50d,
      "breadth_down_days_5":down.rolling(5,min_periods=5).sum(),
      "breadth_weak_3of5":breadth_weak,
      "rf2_a":below5&below5.shift(1,fill_value=False)&breadth_weak,
      "rf2_b":below20&breadth_weak,
      "rf2_c":below20&below20.shift(1,fill_value=False)&below20.shift(2,fill_value=False)&breadth_weak
    },index=spy.index)

def build_base_rf2(dates,rawopen,rawclose,daily_dgs,daily_fg,base_map,qqq_map,
                   yield_map,model_name,flags,variant):
    vol20=rawclose.SPY.pct_change().rolling(20).std(ddof=1)*np.sqrt(252)
    vol_gate=(vol20<vol20.shift(3)).fillna(False)
    current={"SPY":1.0,"XLU":0.0,"QQQ":0.0,"IEF":0.0,"XLP":0.0,"BIL":0.0}
    state="MONTHLY_RISK_ON";base_risk_on=True
    saved=None;entry_fill=None;armed=True;running_low=np.inf;rearm_ref=None
    pending_entry=False;pending_exit=False;exit_signal_close=None
    pending_entry_assisted=False;pending_exit_reason=None;pending_exit_signal_date=None
    rows=[];events=[];unconfirmed=0
    for i,day in enumerate(dates):
        prev=dates[i-1] if i else None
        desired=None
        if i and day.to_period("M")!=prev.to_period("M"):
            period=prev.to_period("M")
            if period in base_map:
                base_risk_on=base_map[period]
                if base_risk_on:
                    qlead=qqq_map.get(period,False)
                    desired=({"SPY":0.0,"XLU":0.0,"QQQ":1.0,"IEF":0.0,"XLP":0.0,"BIL":0.0}
                      if model_name=="B" and qlead else
                      {"SPY":1.0,"XLU":0.0,"QQQ":0.0,"IEF":0.0,"XLP":0.0,"BIL":0.0})
                    state="MONTHLY_RISK_ON";saved=None;entry_fill=None
                    armed=True;running_low=np.inf;rearm_ref=None
                    pending_entry=False;pending_exit=False;exit_signal_close=None
                    pending_entry_assisted=False;pending_exit_reason=None;pending_exit_signal_date=None
                elif state not in ("EARLY_ACTIVE","EARLY_ENTRY_PENDING","EXIT_PENDING"):
                    use_bil=bool(yield_map.get(period,False))
                    desired={"SPY":0.0,"XLU":0.0,"QQQ":0.0,
                      "IEF":0.75,"XLP":0.25,"BIL":0.0}
                    state="DEFENSIVE"
        if pending_entry and state=="EARLY_ENTRY_PENDING":
            saved=current.copy()
            desired={k:0.5*saved.get(k,0.0) for k in ALL}
            desired["SPY"]=desired.get("SPY",0.0)+0.5
            entry_fill=float(rawopen.loc[day,"SPY"])
            state="EARLY_ACTIVE";pending_entry=False
            events.append({"date":day.date().isoformat(),"event":"EARLY_ENTRY","model":model_name,
              "variant":variant,"sentiment_assisted":False,"entry_fill":entry_fill,
              "saved_weights":json.dumps(saved,sort_keys=True)})
        if pending_exit and state=="EXIT_PENDING":
            desired=saved.copy()
            state="DEFENSIVE";armed=False;rearm_ref=exit_signal_close
            running_low=np.inf;saved=None;entry_fill=None
            pending_exit=False
            reason=pending_exit_reason or "BUFFERED_REVERSAL"
            events.append({"date":day.date().isoformat(),"event":reason,"model":model_name,
              "variant":variant,"signal_date":str(pending_exit_signal_date.date()) if pending_exit_signal_date is not None else None,
              "signal_close":exit_signal_close,"rearm_reference":rearm_ref})
            exit_signal_close=None;pending_exit_reason=None;pending_exit_signal_date=None
        if desired is not None: current=desired.copy()
        flag_col={"RF2_A":"rf2_a","RF2_B":"rf2_b","RF2_C":"rf2_c"}.get(variant)
        row={"date":day,"state":state,"base_risk_on":base_risk_on,
          "vol20":float(vol20.loc[day]) if pd.notna(vol20.loc[day]) else np.nan,
          "vol20_declining_3d":bool(vol_gate.loc[day]),
          "yield10_asof":float(daily_dgs.loc[day,"yield10"]),
          "yield10_change_13w_pp":float(daily_dgs.loc[day,"change_13w_pp"]) if pd.notna(daily_dgs.loc[day,"change_13w_pp"]) else np.nan,
          "yield_rising_13w":bool(daily_dgs.loc[day,"yield_rising_13w"]) if pd.notna(daily_dgs.loc[day,"yield_rising_13w"]) else False,
          "fear_greed_score":daily_fg.loc[day,"score"],
          "fear_greed_obs_date":daily_fg.loc[day,"obs_date"],
          "fear_greed_assist_available":bool(daily_fg.loc[day,"assist_available"]),
          "entry_fill":entry_fill if entry_fill is not None else np.nan,
          "running_low":running_low if np.isfinite(running_low) else np.nan,
          "pct_above_50d":float(flags.loc[day,"pct_above_50d"]),
          "breadth_down_days_5":int(flags.loc[day,"breadth_down_days_5"]) if pd.notna(flags.loc[day,"breadth_down_days_5"]) else np.nan,
          "breadth_weak_3of5":bool(flags.loc[day,"breadth_weak_3of5"]),
          "rf2_signal":bool(flags.loc[day,flag_col]) if flag_col else False}
        row.update({f"{k}_weight":current.get(k,0.0) for k in ALL})
        rows.append(row)
        if i==len(dates)-1: continue
        close_spy=float(rawclose.loc[day,"SPY"])
        if not base_risk_on and state=="DEFENSIVE" and not pending_entry and not pending_exit:
            if not armed and close_spy<rearm_ref:
                running_low=close_spy;armed=True
            if armed:
                running_low=min(running_low,close_spy)
                rebound=close_spy>=running_low*1.04
                if rebound:
                    fg_score=daily_fg.loc[day,"score"]
                    if bool(vol_gate.loc[day]):
                        pending_entry=True
                    else:
                        unconfirmed+=1
        elif state=="EARLY_ACTIVE" and not pending_exit:
            # Existing 1% reversal always has priority over RF2 on the same close.
            if close_spy<entry_fill*0.99:
                pending_exit=True;state="EXIT_PENDING";exit_signal_close=close_spy
                pending_exit_reason="BUFFERED_REVERSAL";pending_exit_signal_date=day
            elif flag_col and bool(flags.loc[day,flag_col]):
                pending_exit=True;state="EXIT_PENDING";exit_signal_close=close_spy
                pending_exit_reason=variant+"_EXIT";pending_exit_signal_date=day
    base=pd.DataFrame(rows).set_index("date")
    return base,pd.DataFrame(events),unconfirmed

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--parquet",required=True);ap.add_argument("--dgs10",required=True)
    ap.add_argument("--cnn-csv",required=True);ap.add_argument("--bil-csv",required=True)
    ap.add_argument("--bil-screen-ledger",required=True);ap.add_argument("--bil-cashflow-ledger",required=True)
    ap.add_argument("--core-distributions",required=True);ap.add_argument("--breadth",required=True)
    ap.add_argument("--out",required=True)
    a=ap.parse_args();out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    loaded=model.load_inputs(a.parquet,a.dgs10,a.cnn_csv,a.bil_csv,a.bil_screen_ledger,
                             str(engine.START.date()),str(engine.END.date()))
    raw,dates,core_open,core_close,rawopen,rawclose,close_all,bil_open,bil_close,bil_dist,daily_dgs,dgs,daily_fg,fg=loaded
    breadth=load_breadth(a.breadth,dates)
    flags=rf2_flags(rawclose,breadth)
    base_map,qqq_map,monthly,ratio_change,rs_spy,rs_qqq=model.monthly_signals(close_all)
    yield_map=model.build_yield_map(dates,base_map,daily_dgs)
    ledgers=engine.load_cashflow_ledgers(a.core_distributions,a.bil_cashflow_ledger,dates)
    summaries=[];daily=[];events_all=[];trades_all=[];entitlements_all=[];payable_status_all=[];corrections=[]
    for m in ["A","B"]:
      for variant in RF2_VARIANTS:
        base,events,unconfirmed=build_base_rf2(dates,rawopen,rawclose,daily_dgs,daily_fg,
          base_map,qqq_map,yield_map,m,flags,variant)
        summary,d,trades,entitlements,receivables=engine.simulate_explicit(
          m,variant,base,rawopen,rawclose,bil_open,bil_close,ledgers,override_mode="0.022")
        summary["early_entries"]=int((events.event=="EARLY_ENTRY").sum()) if len(events) else 0
        summary["rf2_exits"]=int(events.event.isin(["RF2_A_EXIT","RF2_B_EXIT","RF2_C_EXIT"]).sum()) if len(events) else 0
        summary["buffered_reversal_exits"]=int((events.event=="BUFFERED_REVERSAL").sum()) if len(events) else 0
        summary["rearm_events"]=int(summary["buffered_reversal_exits"]+summary["rf2_exits"])
        summary["unconfirmed_entry_signals"]=int(unconfirmed)
        summaries.append(summary)
        d["rf2_variant"]=variant;daily.append(d)
        trades["model"]=m;trades["variant"]=variant;trades_all.append(trades)
        entitlements["model"]=m;entitlements["variant"]=variant;entitlements_all.append(entitlements)
        if len(receivables):
            payable_status_all.append(pd.DataFrame(receivables).assign(model=m,variant=variant))
        trades["model"]=m;trades["variant"]=variant;trades_all.append(trades)
        entitlements["model"]=m;entitlements["variant"]=variant;entitlements_all.append(entitlements)
        if len(receivables):
            pd.DataFrame(receivables).assign(model=m,variant=variant).pipe(payable_status_all.append)
        if len(events):
            events["rf2_variant"]=variant;events_all.append(events)
        for name,p,t in engine.EVENTS:
            p=pd.Timestamp(p);t=pd.Timestamp(t)
            if p in d.date.values and t in d.date.values:
                q=d.set_index("date");z=q.loc[p:t,"equity"]
                corrections.append({"model":m,"variant":variant,"event":name,
                  "peak_to_trough_return":float(q.loc[t,"equity"]/q.loc[p,"equity"]-1),
                  "worst_drawdown_in_window":float((z/z.cummax()-1).min())})
    summary_df=pd.DataFrame(summaries)
    paired=[]
    for m in ["A","B"]:
        ctrl=summary_df[(summary_df.model==m)&(summary_df.variant=="CONTROL")].iloc[0]
        for variant in ["RF2_A","RF2_B","RF2_C"]:
            x=summary_df[(summary_df.model==m)&(summary_df.variant==variant)].iloc[0]
            paired.append({"model":m,"variant":variant,
              "ending_value_change":float(x.ending_value-ctrl.ending_value),
              "ending_value_change_pct":float(x.ending_value/ctrl.ending_value-1),
              "CAGR_change_pp":100*(x.CAGR-ctrl.CAGR),
              "max_drawdown_change_pp":100*(x.max_drawdown-ctrl.max_drawdown),
              "Sharpe_change":float(x.Sharpe_rf0-ctrl.Sharpe_rf0),
              "turnover_change":float(x.gross_turnover-ctrl.gross_turnover),
              "fees_change":float(x.fees_total-ctrl.fees_total),
              "rf2_exits":int(x.rf2_exits)})
    summary_df.to_csv(out/"summary.csv",index=False)
    pd.DataFrame(paired).to_csv(out/"paired_vs_control.csv",index=False)
    pd.concat(daily,ignore_index=True).to_csv(out/"daily_portfolio_ledger.csv",index=False)
    pd.concat(trades_all,ignore_index=True).to_csv(out/"trade_and_event_ledger.csv",index=False)
    pd.concat(entitlements_all,ignore_index=True).to_csv(out/"distribution_entitlement_ledger.csv",index=False)
    if payable_status_all: pd.concat(payable_status_all,ignore_index=True).to_csv(out/"distribution_payable_status_ledger.csv",index=False)
    pd.concat(trades_all,ignore_index=True).to_csv(out/"trade_and_event_ledger.csv",index=False)
    pd.concat(entitlements_all,ignore_index=True).to_csv(out/"distribution_entitlement_ledger.csv",index=False)
    if payable_status_all: pd.concat(payable_status_all,ignore_index=True).to_csv(out/"distribution_payable_status_ledger.csv",index=False)
    pd.concat(events_all,ignore_index=True).to_csv(out/"events.csv",index=False)
    pd.DataFrame(corrections).to_csv(out/"correction_windows.csv",index=False)
    breadth.to_csv(out/"matched_50d_breadth.csv")
    flags.to_csv(out/"rf2_daily_signal_flags.csv")
    manifest={"screen":"RF2 recovery-failure overlay on client-ready A/B",
      "period":{"start":str(dates[0].date()),"end":str(dates[-1].date()),"sessions":len(dates)},
      "price_sha256":sha256(a.parquet),"breadth_sha256":sha256(a.breadth),
      "dgs10_sha256":sha256(a.dgs10),"cnn_sha256":sha256(a.cnn_csv),
      "bil_ohlc_sha256":sha256(a.bil_csv),"bil_cashflow_sha256":sha256(a.bil_cashflow_ledger),
      "core_distribution_sha256":sha256(a.core_distributions),
      "method":"Exact client-ready A/B CONTROL state machine plus fixed RF2 overlay. RF2 only during EARLY_ACTIVE. Existing 1% reversal has priority. RF2 restores exact saved allocation at next open and reuses fresh-lower-close rearm. Explicit position/share/cash/receivable accounting; 5 bps per traded side.",
      "variants":{"RF2_A":"SPY below 5d SMA for 2 consecutive closes AND 50d breadth falls on >=3 of prior 5 sessions",
        "RF2_B":"SPY below 20d SMA AND 50d breadth falls on >=3 of prior 5 sessions",
        "RF2_C":"SPY below 20d SMA for 3 consecutive closes AND 50d breadth falls on >=3 of prior 5 sessions"},
      "breadth_quality":"point-in-time membership, SPY calendar, >=95% price and 50d history coverage, exact matched price parquet",
      "baseline":"CONTROL only; no CNN fear assist and no DGS10/BIL challenger",
      "limitations":["Yahoo/FRED/CNN history and canonical data archive may be revised; pinned hashes preserve this test snapshot.",
        "RF2 persistence values are preregistered operational definitions because historical discussion did not fix thresholds.",
        "No baseline candidate is changed."]}
    manifest["outputs"]={p.name:{"bytes":p.stat().st_size,"sha256":sha256(p)}
      for p in out.iterdir() if p.is_file() and p.name!="run_manifest.json"}
    (out/"run_manifest.json").write_text(json.dumps(manifest,indent=2))
    print(summary_df.to_string(index=False))
    print(pd.DataFrame(paired).to_string(index=False))
if __name__=="__main__": main()
