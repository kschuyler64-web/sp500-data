import sys
import unittest
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit_backtest_explicit_cashflow_portable import run_one, TICKERS, rebalance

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
        initial_rows = trades[trades.event == "INITIAL_PURCHASE"]
        self.assertAlmostEqual(initial_rows.fee.sum(), 0.0005 * initial_rows.notional.sum(), places=8)
        rebalance_rows = trades[trades.event == "REBALANCE"]
        self.assertAlmostEqual(rebalance_rows.fee.sum(), 0.0005 * rebalance_rows.notional.sum(), places=8)
        state = daily.set_index("date")["target_state"]
        self.assertEqual(state.loc[pd.Timestamp("2007-12-03")], "SPY")
        self.assertEqual(state.loc[pd.Timestamp("2008-01-02")], "SPY")
        self.assertEqual(state.loc[pd.Timestamp("2008-02-01")], "QQQ")


    def test_payable_date_on_transition_day_settles_after_open_and_reinvests_at_close(self):
        dates = pd.to_datetime(["2007-01-03", "2007-11-29", "2007-11-30", "2007-12-03"])
        open_rows, close_rows = [], []
        for i, dt in enumerate(dates):
            op = {}
            cl = {}
            for ticker in TICKERS:
                base = 100.0 + (i * 0.5)
                op[ticker] = base
                cl[ticker] = base
            open_rows.append(op)
            close_rows.append(cl)
        prices = {
            "open": pd.DataFrame(open_rows, index=dates, columns=TICKERS),
            "close": pd.DataFrame(close_rows, index=dates, columns=TICKERS),
        }
        ledgers = {ticker: pd.DataFrame(columns=["ex_date", "payable_date", "amount"]) for ticker in TICKERS}
        ledgers["SPY"] = pd.DataFrame([{
            "ex_date": pd.Timestamp("2007-11-30"),
            "payable_date": pd.Timestamp("2007-12-03"),
            "amount": 1.0,
        }])
        signals = pd.DataFrame([{
            "execution_date": pd.Timestamp("2007-12-03"),
            "base_risk_on": False,
            "QQQ_leads_SPY": False,
        }])
        summary, daily, trades, events = run_one(prices, ledgers, signals, overlay=True)
        dec3 = daily.set_index("date").loc[pd.Timestamp("2007-12-03")]
        # The ex-date receivable is recognized, but it cannot fund the open rebalance.
        initial_notional = 100000.0 / (1.0 + 5.0 / 10000.0)
        initial_spy_shares = initial_notional / 100.0
        open_prices = prices["open"].loc[pd.Timestamp("2007-12-03")].to_dict()
        expected = rebalance(
            {"SPY": initial_spy_shares, "QQQ": 0.0, "IEF": 0.0, "XLU": 0.0, "XLP": 0.0},
            0.0, open_prices, {"SPY": 0.0, "QQQ": 0.0, "IEF": 0.75, "XLP": 0.25}
        )
        expected_gross = expected[2] + expected[3]
        rebalance_rows = trades[(trades.date == pd.Timestamp("2007-12-03")) & (trades.event == "REBALANCE")]
        actual_gross = rebalance_rows.notional.sum()
        self.assertAlmostEqual(actual_gross, expected_gross, places=6)
        self.assertGreater(dec3.dividends_paid, 0.0)
        self.assertGreater(dec3.reinvestment_fee_today, 0.0)
        self.assertAlmostEqual(dec3.dividends_paid, initial_spy_shares, places=6)
        event = events[(events.ticker == "SPY") & (events.ex_date == pd.Timestamp("2007-11-30"))].iloc[0]
        self.assertAlmostEqual(event.receivable, initial_spy_shares, places=6)
        self.assertEqual(pd.Timestamp(event.paid_session), pd.Timestamp("2007-12-03"))
        reinvest_rows = trades[(trades.date == pd.Timestamp("2007-12-03")) & (trades.event == "DIVIDEND_REINVESTMENT")]
        self.assertEqual(set(reinvest_rows.ticker), {"IEF", "XLP"})
        self.assertAlmostEqual(reinvest_rows.fee.sum(), 0.0005 * reinvest_rows.notional.sum(), places=8)
        self.assertAlmostEqual(rebalance_rows.fee.sum(), 0.0005 * rebalance_rows.notional.sum(), places=8)

if __name__ == "__main__":
    unittest.main(verbosity=2)
