"""Position-level cashflow accounting primitives for the independent audit."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Mapping
import math

DEFAULT_FEE_RATE = 5.0 / 10_000.0

@dataclass
class RebalanceResult:
    shares: dict[str, float]
    cash: float
    gross_buys: float
    gross_sells: float
    fees: float
    pretrade_investable_nav: float
    posttrade_investable_nav: float
    gross_turnover_pct: float
    one_way_turnover_pct: float


def nav(shares: Mapping[str, float], prices: Mapping[str, float],
        cash: float = 0.0, receivables: float = 0.0) -> float:
    return sum(shares.get(t, 0.0) * prices[t] for t in prices) + cash + receivables


def initial_purchase(capital: float, ticker: str, open_price: float,
                     fee_rate: float = DEFAULT_FEE_RATE):
    """Invest all capital in one ETF; fee is deducted from contributed capital."""
    if capital < 0 or open_price <= 0 or fee_rate < 0:
        raise ValueError("Invalid initial purchase inputs")
    notional = capital / (1.0 + fee_rate)
    fee = capital - notional
    shares = notional / open_price
    return {ticker: shares}, 0.0, fee, notional


def rebalance_at_open(shares: Mapping[str, float], cash: float,
                      open_prices: Mapping[str, float],
                      target_weights: Mapping[str, float],
                      fee_rate: float = DEFAULT_FEE_RATE,
                      tolerance: float = 1e-12,
                      max_iter: int = 1000) -> RebalanceResult:
    """Rebalance investable holdings at open, charging fee on gross buys+sells.

    Dividend receivables are intentionally excluded from this function and
    remain separate until their payable date. The cash argument is available
    cash only. Target weights must sum to one.
    """
    tickers = sorted(set(open_prices) | set(target_weights) | set(shares))
    if any(t not in open_prices for t in tickers):
        raise ValueError("Missing open price for a held or target ticker")
    if any(open_prices[t] <= 0 for t in tickers):
        raise ValueError("Open prices must be positive")
    if any(target_weights.get(t, 0.0) < -1e-12 for t in tickers):
        raise ValueError("Negative target weight")
    if not math.isclose(sum(target_weights.values()), 1.0, abs_tol=1e-10):
        raise ValueError("Target weights must sum to one")
    current_values = {t: shares.get(t, 0.0) * open_prices[t] for t in tickers}
    pre_nav = sum(current_values.values()) + cash
    post_nav = pre_nav
    for _ in range(max_iter):
        target_values = {t: target_weights.get(t, 0.0) * post_nav for t in tickers}
        trades = {t: target_values[t] - current_values[t] for t in tickers}
        gross = sum(abs(v) for v in trades.values())
        new_post_nav = pre_nav - fee_rate * gross
        if abs(new_post_nav - post_nav) <= tolerance:
            post_nav = new_post_nav
            break
        post_nav = new_post_nav
    else:
        raise RuntimeError("Rebalance cost solver did not converge")
    target_values = {t: target_weights.get(t, 0.0) * post_nav for t in tickers}
    trades = {t: target_values[t] - current_values[t] for t in tickers}
    buys = sum(v for v in trades.values() if v > 0)
    sells = -sum(v for v in trades.values() if v < 0)
    fees = fee_rate * (buys + sells)
    new_shares = {t: target_values[t] / open_prices[t] for t in tickers}
    ending_cash = cash + sells - buys - fees
    # Tiny floating-point residual is left as cash and exposed in the result.
    gross = buys + sells
    return RebalanceResult(
        shares=new_shares, cash=ending_cash, gross_buys=buys,
        gross_sells=sells, fees=fees, pretrade_investable_nav=pre_nav,
        posttrade_investable_nav=pre_nav-fees,
        gross_turnover_pct=(gross/pre_nav if pre_nav else 0.0),
        one_way_turnover_pct=(gross/(2*pre_nav) if pre_nav else 0.0)
    )


def accrue_distribution(shares_at_prior_close: float, amount_per_share: float) -> float:
    """Accrue ex-date receivable based on shares held at prior close."""
    if shares_at_prior_close < 0 or amount_per_share < 0:
        raise ValueError("Shares and distribution must be nonnegative")
    return shares_at_prior_close * amount_per_share


def pay_and_reinvest(cash_received: float, target_weights: Mapping[str, float],
                     close_prices: Mapping[str, float],
                     fee_rate: float = DEFAULT_FEE_RATE):
    """Reinvest a payable-date cash distribution at that close into current target.

    The 5-bps fee is charged on the purchase notional. Fractional shares are
    retained. Returns (shares_bought, cash_left, fee, purchase_notional).
    """
    if cash_received < 0 or fee_rate < 0:
        raise ValueError("Invalid cash or fee")
    if not math.isclose(sum(target_weights.values()), 1.0, abs_tol=1e-10):
        raise ValueError("Target weights must sum to one")
    purchase_notional = cash_received / (1.0 + fee_rate)
    fee = cash_received - purchase_notional
    bought = {}
    for ticker, weight in target_weights.items():
        if ticker not in close_prices or close_prices[ticker] <= 0:
            raise ValueError(f"Missing or invalid close price for {ticker}")
        bought[ticker] = purchase_notional * weight / close_prices[ticker]
    return bought, 0.0, fee, purchase_notional


def apply_split(shares: float, split_ratio: float) -> float:
    """Apply a split to as-traded share counts; e.g. 2.0 for a 2-for-1 split."""
    if shares < 0 or split_ratio <= 0:
        raise ValueError("Invalid shares or split ratio")
    return shares * split_ratio


def total_return_index(close_prices, distributions):
    """Sequential ex-date total-return index from split-adjusted closes.

    close_prices and distributions are ordered equal-length sequences on the
    same split-adjusted per-share basis. The first index value is 100.
    """
    if len(close_prices) != len(distributions) or len(close_prices) == 0:
        raise ValueError("Price and distribution sequences must be equal and nonempty")
    if any(p <= 0 for p in close_prices) or any(d < 0 for d in distributions):
        raise ValueError("Invalid price or distribution")
    out = [100.0]
    for i in range(1, len(close_prices)):
        out.append(out[-1] * (close_prices[i] + distributions[i]) / close_prices[i-1])
    return out
