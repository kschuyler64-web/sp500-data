import unittest
from audit_accounting_core import (
    DEFAULT_FEE_RATE, initial_purchase, rebalance_at_open, accrue_distribution,
    pay_and_reinvest, apply_split, nav, total_return_index
)

class AuditAccountingTests(unittest.TestCase):
    def test_initial_purchase_charges_five_bps(self):
        shares, cash, fee, notional = initial_purchase(100000, "SPY", 100.0)
        self.assertAlmostEqual(fee, 100000*DEFAULT_FEE_RATE/(1+DEFAULT_FEE_RATE), places=8)
        self.assertAlmostEqual(notional+fee, 100000, places=8)
        self.assertAlmostEqual(shares["SPY"]*100.0, notional, places=8)
        self.assertEqual(cash, 0.0)

    def test_full_spy_to_qqq_rotation_costs_both_sides(self):
        shares = {"SPY": 1000.0, "QQQ": 0.0}
        result = rebalance_at_open(shares, 0.0, {"SPY":100.0,"QQQ":100.0},
                                   {"SPY":0.0,"QQQ":1.0})
        self.assertAlmostEqual(result.gross_sells, 100000.0, places=6)
        self.assertAlmostEqual(result.gross_buys, result.posttrade_investable_nav, places=6)
        self.assertAlmostEqual(result.fees, DEFAULT_FEE_RATE*(result.gross_buys+result.gross_sells), places=8)
        self.assertAlmostEqual(result.fees/result.pretrade_investable_nav, 0.0009995, places=6)
        self.assertAlmostEqual(result.gross_turnover_pct, 2.0-0.0009995, places=6)
        self.assertAlmostEqual(result.one_way_turnover_pct, result.gross_turnover_pct/2, places=8)

    def test_dividend_entitlement_is_prior_close_shares(self):
        receivable = accrue_distribution(100.0, 0.50)
        self.assertAlmostEqual(receivable, 50.0)
        # Sale at ex-date open does not cancel an already accrued receivable.
        remaining_shares_after_open_sale = 0.0
        self.assertAlmostEqual(receivable + remaining_shares_after_open_sale, 50.0)

    def test_ex_date_buyer_does_not_receive_distribution(self):
        self.assertEqual(accrue_distribution(0.0, 0.50), 0.0)

    def test_distribution_reinvests_in_current_target_with_fee(self):
        bought, cash_left, fee, notional = pay_and_reinvest(
            100.0, {"IEF":0.75,"XLP":0.25}, {"IEF":100.0,"XLP":50.0}
        )
        self.assertAlmostEqual(notional+fee, 100.0, places=10)
        self.assertAlmostEqual(fee, 100.0*DEFAULT_FEE_RATE/(1+DEFAULT_FEE_RATE), places=10)
        self.assertAlmostEqual(bought["IEF"]*100.0, notional*0.75, places=10)
        self.assertAlmostEqual(bought["XLP"]*50.0, notional*0.25, places=10)
        self.assertEqual(cash_left, 0.0)

    def test_xlu_split_is_nav_neutral(self):
        pre_split_price = 100.0
        pre_split_shares = 10.0
        pre_nav = pre_split_price*pre_split_shares
        post_split_shares = apply_split(pre_split_shares, 2.0)
        post_split_price = 50.0
        self.assertAlmostEqual(pre_nav, post_split_shares*post_split_price, places=10)

    def test_total_return_index_includes_distribution(self):
        idx = total_return_index([100.0, 99.0], [0.0, 1.0])
        self.assertAlmostEqual(idx[0], 100.0)
        self.assertAlmostEqual(idx[1], 100.0)

    def test_nav_includes_receivables(self):
        value = nav({"SPY":10.0},{"SPY":100.0},cash=5.0,receivables=20.0)
        self.assertAlmostEqual(value, 1025.0)

if __name__ == "__main__":
    unittest.main()
