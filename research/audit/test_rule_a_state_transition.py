import sys
import unittest
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit_backtest_explicit_cashflow_portable import run_one, TICKERS

class RuleAStateTransitionTests(unittest.TestCase):
    def test_same_state_signals_do_not_rebalance_and_transition_does(self):
        dates = pd.to_datetime(["2007-01-03", "2007-11-29", "2007-11-30", "2007-12-03", "2008-01-02", "2008-02-01"])
        open_rows, close_rows = [], []
        for i, dt in enumerate(dates):
            op = {}
            cl = {}
            for ticker in TICKERS:
                base = 100.0 + i * (2.0 if ticker == "SPY" else 1.0)
                op[ticker] = base
                cl[ticker] = base + (0.5 if i % 2 else -0.25)
            open_rows.append(op)
            close_rows.append(cl)
        prices = {
            "open": pd.DataFrame(open_rows, index=dates, columns=TICKERS),
            "close": pd.DataFrame(close_rows, index=dates, columns=TICKERS),
        }
        empty = pd.DataFrame(columns=["ex_date", "payable_date", "amount"])
        ledgers = {ticker: empty.copy() for ticker in TICKERS}
        signals = pd.DataFrame([
            {"execution_date": pd.Timestamp("2007-12-03"), "base_risk_on": True, "QQQ_leads_SPY": False},
            {"execution_date": pd.Timestamp("2008-01-02"), "base_risk_on": True, "QQQ_leads_SPY": False},
            {"execution_date": pd.Timestamp("2008-02-01"), "base_risk_on": True, "QQQ_leads_SPY": True},
        ])
        summary, daily, trades, distribution_events = run_one(prices, ledgers, signals, overlay=True)
        rebalance_dates = set(pd.to_datetime(trades.loc[trades.event == "REBALANCE", "date"]))
        self.assertNotIn(pd.Timestamp("2007-12-03"), rebalance_dates)
        self.assertNotIn(pd.Timestamp("2008-01-02"), rebalance_dates)
        self.assertIn(pd.Timestamp("2008-02-01"), rebalance_dates)
        self.assertEqual(summary["allocation_state_changes"], 1)
        self.assertEqual(summary["open_rebalance_events"], 1)
        state = daily.set_index("date")["target_state"]
        self.assertEqual(state.loc[pd.Timestamp("2007-12-03")], "SPY")
        self.assertEqual(state.loc[pd.Timestamp("2008-01-02")], "SPY")
        self.assertEqual(state.loc[pd.Timestamp("2008-02-01")], "QQQ")

if __name__ == "__main__":
    unittest.main(verbosity=2)
