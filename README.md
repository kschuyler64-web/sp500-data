# S&P 500 + ETF Historical Dataset

Free, reproducible, point-in-time S&P 500 history: who was in the index on
every trading day since **1970**, with a price for every one of them on every
day, plus ETFs. No paid data vendor.

> **Read this first.** Two tiers, checked differently (details in the
> verification log):
> - **1996 to today** — every member priced on every day, every close and
>   dividend cross-checked against CRSP and at least one vendor or archive,
>   membership matched to S&P's own announcements.
> - **1970–1995** — membership from CRSP's own S&P 500 list and prices from
>   CRSP (no free vendor carries the companies that disappeared before
>   1996). Checked against the published S&P 500 (the index rebuilt from
>   these members tracks it within ~3–5 basis points a day), against CRSP's
>   own returns, and against Yahoo for the 174 survivors. No
>   open/high/low/volume.
>
> **Every member-day from 1970 to 2024 is compared with CRSP's daily total
> return** (`tools/full_crsp_check.py`, published as `full_check_*` files).
> Disagreements over 0.5pp go to the published S&P 500's own daily return,
> which decides when the member is big enough. Results:
> - 99.990% of 6,943,082 member-days are within 0.5pp. The 669 that are not are
>   listed in `full_check_flagged.csv`.
> - Where the index can judge, it never sides with CRSP against this data: 12 runs
>   favour ours, and the other 333 are too small or too close to call (mostly
>   1995–2004 fractional-price closes, where CRSP and the vendors print
>   different eighths).
> - Dividends are tested by each label-year's summed difference: 100 of the 28,710
>   label-years drift more than 0.1pp, each listed in `full_check_drift.csv`.
>
> **Two files to use in any backtest:**
> - `no_trade_days.csv` lists the 3,019 member-days that are not trades:
>   halts, suspensions and CRSP's missing days, carried at the prior close
>   (source `carried-patch`). Don't trade on them. Don't read their zero
>   return as a calm day: a low-volatility screen would otherwise pick a
>   suspended stock.
> - `exit_gaps.csv` lists removals whose last member day was not a trade:
>   SVB and Signature Bank 2023, HealthSouth 2003 and five 1970s companies.
>   A holder could not sell at that close. Book the next trade instead:
>   SVB −99.6% and Signature −99.8% on 3/28/2023.

## What you have

| | |
|---|---|
| Rows | 12,285,625 |
| Tickers | 1,895 (1,742 that were ever index members) |
| Prices | 1968-01-02 → today (nightly) |
| Membership | 1970-01-02 → today, 500-505 members every day |
| Size | 235 MB (Parquet) |

`data/prices.parquet` — one tidy table (`close` is as its `source` stores it — Yahoo's is split-adjusted, Tiingo's, WIKI's and CRSP's are as traded — so use `adj_close`, split+dividend adjusted, for returns): `date, ticker, open, high, low, close, volume, adj_close, dividends, stock_splits, source`

## Run it

```bash
pip install yfinance pandas pyarrow duckdb

python build_universe.py     # ticker universe + point-in-time membership
python bridge_membership.py  # extend membership 2019 -> today, normalize renames
python fetch_prices.py       # pull raw OHLCV + corporate actions (resumable)
python fetch_delisted_tiingo.py   # optional: recover delisted names (needs free key)
python compute_adjusted.py   # derive our own adjusted prices
python verify.py             # 8 independent data-quality checks
python build_db.py           # load into DuckDB (local)
python load_motherduck.py    # or push to MotherDuck (online, free tier)
```

`fetch_prices.py` is resumable and incremental — re-running only fetches what's
missing. A full cold backfill takes ~20 minutes. A nightly update takes seconds.

## Three things that will bite you (and what was done about them)

**1. Survivorship bias.** 1,742 companies have been in the S&P 500 since 1970;
503 are in it today. A "current members" dataset silently deletes the rest and
will flatter every backtest you run.

*Handled:* `membership_intervals.parquet` holds [start, end) spans per label
(dead companies carry a `-YYYYMM` suffix), and every member has a price on
every day it was a member — the dead ones recovered from Tiingo, Quandl's WIKI
file, archives and, for most of them, CRSP. The `v_sp500` view joins prices to
those spans.

**2. Yahoo's `Adj Close` is unstable.** It gets silently restated every time a
new dividend posts, so last month's snapshot won't reproduce today.

*Handled:* we store raw OHLCV plus a separate corporate-actions record and
derive `adj_close` ourselves in `compute_adjusted.py`. Same inputs always give
the same outputs — your backtests become reproducible.

**3. Ticker recycling.** When a company is acquired or delisted, its symbol gets
reassigned to an unrelated company. Example found in this data: **STI** was
SunTrust Banks, an S&P 500 bank that merged into Truist in 2019. Yahoo purged
SunTrust's history, and STI now returns a ~$6 microcap with data starting 2022.
Join that to the membership table and you're backtesting the wrong company
entirely — silently, with no error.

*Handled:* check 7 in `verify.py` flags any ticker whose price history begins
after it left the index. **17 found**, listed in `data/recycled_tickers.csv`.
Exclude them from point-in-time work.

## Verification (`verify.py`)

1. **Split spot-checks** — AAPL 7:1 and 4:1, NVDA 10:1, TSLA 5:1, AMZN/GOOGL 20:1
2. **Cross-source** — Stooq vs Yahoo adjusted returns
3. **Calendar** — duplicate, weekend, and missing rows
4. **Outliers** — >25% daily moves with no matching corporate action
5. **Continuity** — gaps longer than 10 calendar days
6. **Index reconstruction** — equal-weight large-cap basket vs SPY
7. **Recycled tickers** — symbol reassignment detection
8. **Adjustment reconciliation** — our derived total return vs Yahoo's

Every check reports PASS, FAIL or UNVERIFIED. A check that cannot run
(source unreachable, sample missing) is UNVERIFIED and never counted as a pass.

### Why check 8 exists

The first build had a bug: Yahoo's `Close` column is *already* split-adjusted,
so dividing by the split ratio again double-counted it. SPY and XOM looked
perfect (no splits since 2005) while AAPL was off by 56x. The damage it did to
check 6 is the real lesson — the 20-name basket showed 18.33% CAGR against
SPY's 14.08%. Over 4% a year of pure phantom alpha, from a data bug. After the
fix: 14.18% vs 14.08%, correlation 0.91.

## Known limitations — read before trusting a backtest

- Before 1996 the data rests on CRSP; 1996 onward was verified day by day
  against several sources.
- 2025 and 2026 are not in the CRSP check (free CRSP file ends Dec 2024).
  Twelve acquired companies in 2025–26 (about 2,000 member-days) rest on
  Tiingo alone; NYSE-listed member dividends lack a second source in the
  documented period.
- Dividends use total-return convention `(close + dividend) / previous close - 1`.
- Membership 2019 onward is replayed from Wikipedia's change log; treat this
  provenance as a caveat, not as equivalent to S&P announcement records.
- Most ETFs do not go back 25 years. Splicing index history before inception
  is a modeling choice.
- yfinance is an unofficial scraper and may be throttled or changed.

## Online access

MotherDuck and GitHub Releases provide hosted data access. The public release
can be queried directly with DuckDB; see upstream documentation for details.

## Querying

```python
import duckdb
con = duckdb.connect('data/market.duckdb')
con.sql("SELECT * FROM v_sp500 WHERE date = '2008-09-15'").df()
```

## Project research continuity (user fork)

This repository is also the permanent code and research-continuity location
for the user's S&P 500 Leading Candidate A project. The active baseline is
**not** the historical S&P 500 moving-average example above. Read these files
before any user-directed investment research:

1. [Project source of truth](research/PROJECT_SOURCE_OF_TRUTH.md)
2. [Complete project handoff](research/PROJECT_HANDOFF_PROMPT_2026-12-07.md)
3. [Data sources and workaround register](research/DATA_WORKAROUND_REGISTER.md)
4. [Continuity log](research/CONTINUITY_LOG.md)

The frozen Leading Candidate A is monthly SPY/XLU adjusted-close ratio momentum
with a 10-completed-month lookback: 100% SPY when the ratio rises; 75% IEF /
25% XLP otherwise; execute at the next common-session open. Do not alter the
baseline or revive archived GDELT/sentiment research without explicit user
instruction. Update the research records after each substantive session.
