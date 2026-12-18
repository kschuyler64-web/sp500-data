# XLP 2009-12-18 Distribution Reconciliation Note — 2026-12-18

## Finding

The previously flagged XLP distribution mismatch is now strongly resolved in favor of the issuer amount.

- Ex-date: 2009-12-18.
- Issuer/State Street historical ledger: $0.171410 per share.
- Yahoo amount in the project's price/distribution reconciliation: $0.249000 per share.
- Difference: $0.077590 per share.
- The project's official distribution ledger marks the State Street/SSGA workbook as the source and records $0.171410.

## Independent cross-checks

1. State Street's official SPDR Dividend Distributions page links the official historical distributions XLSX and explains the ex-date, record-date, and payable-date fields: https://www.ssga.com/us/en/individual/resources/documents/etf-dividend-distributions
2. MutualFund.com dividend history lists XLP's 2009-12-18 payout as $0.1714: https://www.mutualfund.com/etf/xlp/dividends
3. MoneyDJ's XLP distribution history lists the 2009-12-18 payout as $0.171410: https://www.moneydj.com/etf/ea/et050000.djhtm?etfid=xlp
4. Twelve Data lists $0.1714 for the same ex-date: https://twelvedata.com/markets/159104/etf/nyse/xlp/historical-data/dividends
5. ChartExchange, Dividend.com, and Slickcharts show values near $0.249, consistent with the discrepant Yahoo amount rather than the issuer amount.

The three independent records matching the exact issuer amount, together with the repository's issuer-sourced ledger, make $0.171410 the defensible distribution input. The $0.249 Yahoo event should be treated as a secondary-source discrepancy, not as the issuer's declared distribution.

## Portfolio implications

- Do not add the extra $0.077590 to XLP distribution cashflows.
- Retain the issuer-sourced $0.171410 amount in the normalized official ledger.
- The exploratory Yahoo auto-adjusted OHLC test may still embed the larger Yahoo adjustment in its historical adjusted-price series. Therefore its historical return figures are not fully reconciled to the official cashflow ledger.
- For the canonical Market Switch challenger, use split-adjusted market OHLC plus explicit issuer distribution entitlements/payments, or another internally consistent method that avoids double counting.
- Reconcile the XLP ex-date price adjustment as well as the cash distribution before treating the 2009 event as fully closed.

## Scope and caution

This resolves the distribution amount with high confidence, but it does not independently certify every historical XLP OHLC observation or prove the Yahoo adjusted price series is otherwise correct. It is a targeted repair to one known event.

