from pathlib import Path
import hashlib
import duckdb
import pandas as pd
import numpy as np

END_CLAIM = pd.Timestamp("2026-09-01")
END_LATEST = pd.Timestamp("2026-12-28")

def rsi_wilder(close, period):
    delta = close.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.ewm(alpha=1 / period, adjust=False, min_periods=period).mean()
    avg_loss = loss.ewm(alpha=1 / period, adjust=False, min_periods=period).mean()
    rs = avg_gain / avg_loss
    return 100 - 100 / (1 + rs)

def main():
    price_path = Path("research_input/prices.parquet")
    nfci_path = Path("research_input/NFCI.csv")
    out = Path("research_output/qqq_rsi_nfci_claim_test")
    out.mkdir(parents=True, exist_ok=True)

    con = duckdb.connect()
    prices = con.execute("""
        SELECT CAST(date AS DATE) AS date,
               CAST(open AS DOUBLE) AS open,
               CAST(close AS DOUBLE) AS close,
               CAST(adj_close AS DOUBLE) AS adj_close
        FROM read_parquet(?)
        WHERE upper(ticker) = 'QQQ' AND lower(source) = 'yahoo'
        ORDER BY date
    """, [str(price_path)]).df()
    if prices.empty:
        raise RuntimeError("No QQQ Yahoo rows found.")
    prices["date"] = pd.to_datetime(prices["date"])
    if prices["date"].duplicated().any():
        raise RuntimeError("Duplicate QQQ dates.")
    prices = prices.set_index("date").sort_index()
    prices["adj_open"] = prices["open"] * prices["adj_close"] / prices["close"]
    prices["open_to_open"] = prices["adj_open"].pct_change().fillna(0)

    nfci = pd.read_csv(nfci_path)
    date_col = next(c for c in nfci.columns if c.lower() in ("observation_date", "date"))
    nfci["obs_date"] = pd.to_datetime(nfci[date_col], errors="coerce")
    nfci["nfci"] = pd.to_numeric(nfci["NFCI"], errors="coerce")
    nfci = nfci.dropna(subset=["obs_date", "nfci"]).sort_values("obs_date")
    nfci["available_date"] = nfci["obs_date"] + pd.Timedelta(days=6)
    nfci["nfci_sma50w"] = nfci["nfci"].rolling(50, min_periods=50).mean()

    # Map only already-released weekly observations onto each QQQ session.
    daily = pd.merge_asof(
        pd.DataFrame({"date": prices.index}).sort_values("date"),
        nfci[["available_date", "nfci", "nfci_sma50w"]].sort_values("available_date"),
        left_on="date", right_on="available_date", direction="backward"
    ).set_index("date")
    # 50 trading-session SMA of the latest released weekly NFCI, carried forward.
    daily["nfci_sma50d"] = daily["nfci"].rolling(50, min_periods=50).mean()
    daily["rsi14"] = rsi_wilder(prices["adj_close"], 14)
    daily["rsi2"] = rsi_wilder(prices["adj_close"], 2)

    signals = {
        "RSI14_LT40_OR_NFCI_LT_SMA50W": daily["rsi14"].lt(40) | daily["nfci"].lt(daily["nfci_sma50w"]),
        "RSI14_LT40_OR_NFCI_LT_SMA50D": daily["rsi14"].lt(40) | daily["nfci"].lt(daily["nfci_sma50d"]),
        "RSI2_LT40_OR_NFCI_LT_SMA50W": daily["rsi2"].lt(40) | daily["nfci"].lt(daily["nfci_sma50w"]),
        "NFCI_LT_SMA50W_ONLY": daily["nfci"].lt(daily["nfci_sma50w"]),
        "RSI14_LT40_ONLY": daily["rsi14"].lt(40),
        "QQQ_BUY_HOLD": pd.Series(True, index=prices.index),
    }

    summary = []
    daily_frames = []
    for name, signal in signals.items():
        signal = signal.reindex(prices.index).fillna(False)
        # A close signal becomes the position at the next session's open.
        position = signal.shift(1).fillna(False).astype(bool)
        if name == "QQQ_BUY_HOLD":
            position.iloc[0] = True
        previous = position.shift(1).fillna(False).astype(bool)
        transition = position.ne(previous)
        if name == "QQQ_BUY_HOLD":
            transition.iloc[0] = True  # initial purchase
        fee = transition.astype(float) * 0.0005
        # open_to_open at row t is the return from open(t-1) to open(t).
        # A signal observed at close(t-2) enters at open(t-1), so its
        # position earns the open(t-1)-to-open(t) return recorded at row t.
        position_earning_return = position.shift(1).fillna(False).astype(bool)
        # Return row t spans open(t-1) to open(t); position and fee must
        # therefore be those in force/paid at open(t-1). The first row is
        # the initial investment date and records any initial purchase fee.
        fee_for_interval = fee.shift(1).fillna(fee.iloc[0])
        strategy_return = position_earning_return.astype(float) * prices["open_to_open"] - fee_for_interval
        if name != "QQQ_BUY_HOLD":
            strategy_return.iloc[0] = 0.0
        wealth = 10000 * (1 + strategy_return).cumprod()

        for cutoff_label, cutoff in (("advertised_cutoff", END_CLAIM), ("latest", END_LATEST)):
            mask = prices.index <= cutoff
            if not mask.any():
                continue
            w = wealth.loc[mask]
            r = strategy_return.loc[mask]
            p = position.loc[mask]
            years = (w.index[-1] - w.index[0]).days / 365.25
            drawdown = w / w.cummax() - 1
            volatility = r.iloc[1:].std(ddof=1)
            summary.append({
                "strategy": name, "period": cutoff_label, "through": str(w.index[-1].date()),
                "ending_10000": float(w.iloc[-1]),
                "CAGR": float((w.iloc[-1] / 10000) ** (1 / years) - 1),
                "max_drawdown": float(drawdown.min()),
                "Sharpe_rf0": float(r.iloc[1:].mean() / volatility * np.sqrt(252)) if volatility > 0 else np.nan,
                "time_in_market": float(p.mean()),
                "position_transitions": int(transition.loc[mask].sum()),
                "total_fees_fractional_sum": float(fee.loc[mask].sum()),
            })

        daily_frames.append(pd.DataFrame({
            "date": prices.index, "strategy": name,
            "signal_at_close": signal.to_numpy(),
            "position_at_open_next_session": position.to_numpy(),
            "position_earning_open_to_open_return": position_earning_return.to_numpy(),
            "open_to_open_return": prices["open_to_open"].to_numpy(),
            "strategy_return": strategy_return.to_numpy(),
            "fee_at_open": fee.to_numpy(),
            "fee_charged_for_return_interval": fee_for_interval.to_numpy(),
            "adjusted_open": prices["adj_open"].to_numpy(),
            "adjusted_close": prices["adj_close"].to_numpy(),
            "rsi14": daily["rsi14"].to_numpy(), "rsi2": daily["rsi2"].to_numpy(),
            "nfci": daily["nfci"].to_numpy(),
            "nfci_sma50w": daily["nfci_sma50w"].to_numpy(),
            "nfci_sma50d": daily["nfci_sma50d"].to_numpy(),
        }))

    pd.DataFrame(summary).to_csv(out / "summary.csv", index=False)
    pd.concat(daily_frames, ignore_index=True).to_csv(out / "daily_signals_positions_returns.csv", index=False)
    nfci.to_csv(out / "nfci_release_and_sma_inputs.csv", index=False)
    manifest = pd.DataFrame([{
        "price_sha256": hashlib.sha256(price_path.read_bytes()).hexdigest(),
        "nfci_sha256": hashlib.sha256(nfci_path.read_bytes()).hexdigest(),
        "price_first_date": str(prices.index.min().date()),
        "price_last_date": str(prices.index.max().date()),
        "nfci_latest_observation": str(nfci["obs_date"].max().date()),
        "execution": "signal after close; position changes at next session adjusted open; open-to-open holding returns",
        "cash_return": 0.0, "transaction_cost_per_transition": 0.0005
    }])
    manifest.to_csv(out / "input_manifest.csv", index=False)
    (out / "methodology.md").write_text("""# QQQ RSI/NFCI preliminary screen — corrected execution accounting

- RSI uses Wilder smoothing on QQQ adjusted close, periods 14 or 2, threshold strictly below 40.
- NFCI weekly observations become available conservatively on observation date + 6 calendar days.
- 50-week SMA uses 50 weekly NFCI observations.
- 50-day SMA uses 50 QQQ trading sessions of the latest released weekly NFCI carried forward.
- Signals are calculated after the session close and applied at the next session adjusted open.
- Position returns are adjusted-open to adjusted-open; transitions incur 5 bps at the execution open.
- Cash earns 0%. This is a zero-yield baseline, not a claim about actual brokerage cash yield.
- NFCI uses latest-history FRED data, not ALFRED point-in-time vintages; revisions remain an unresolved limitation.
- The advertiser's precise RSI and SMA conventions are unknown; this is a sensitivity screen, not exact replication.
""")
    print(pd.DataFrame(summary).to_string(index=False))
    print(manifest.to_string(index=False))

if __name__ == "__main__":
    main()
