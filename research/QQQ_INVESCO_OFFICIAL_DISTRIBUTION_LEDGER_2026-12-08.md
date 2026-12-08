# QQQ Invesco Official Distribution Ledger — 2026-12-08

## Retrieval status

The corrected GitHub Actions workflow succeeded on two manual dispatches. The inspected latest run was #4 (48076306870), artifact 16173488564 (qqq-invesco-official-distribution-audit). The prior HTTP 406 failure was resolved by using an identifying non-browser User-Agent, the Invesco site Referer, and query-parameter rotation after a 406 response.

## Source and coverage

- Issuer: Invesco public product catalog and distribution API.
- Fund: Invesco QQQ Trust, Series 1.
- CUSIP: 46090E103.
- Ledger coverage: 89 distribution rows, 2003-12-24 through 2026-09-21.
- All 89 ex-dates are unique and chronologically ordered. No missing ex-dates, amounts, record dates, or pay dates.
- Amounts are USD per share and are preserved as reported by the issuer.

## Integrity hashes

| File | SHA-256 |
|---|---|
| Artifact ZIP | 069c6f0e91068810da42e14b862b8e0d2da684f12af34d24f2ee6104348900bc |
| Normalized CSV | c10b971789727aba9001831e3c053b16d6b6b7d4811574226914a6cad69cfd05 |
| Raw issuer JSON | 25807607a7def041ee754a1ba9bce47cad78197213ad115095226712cd9a9ea7 |
| Manifest | fd41ba12ad247a6c0bb68464c3c1ac5233d794a31a4d135bf21d2679c08c4132 |

## Reconciliation caveat

The 2023-12-27 distribution is $0.21584 per share. The issuer response reports ordinary income as zero and leaves short-term capital gain, long-term capital gain, return of capital, and liquidation classification blank. Preserve the total distribution amount, but do not infer a tax category. This classification needs separate reconciliation before final cashflow accounting is considered fully audited.

## Preservation

The CSV, raw JSON, manifest, and ZIP artifact have been uploaded to the ChatGPT Library under /Investment_Research/. The corresponding workflow artifact remains in GitHub Actions with its normal retention period.

## Next step

Retrieve the SPY issuer ledger from State Street's public historical-distributions endpoint. A schema-preserving probe has been committed in research/spy_ssga_distribution_probe.py with manual workflow .github/workflows/spy_ssga_distribution_probe.yml. It has not yet been run. Do not normalize the SPY response until its raw schema is inspected.
