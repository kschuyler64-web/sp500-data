# NAAIM Exposure Index Data Availability Assessment — 2026-12-17

## Decision

**DATA-BLOCKED — NOT TESTED.** NAAIM is a relevant professional-manager positioning series, but its full historical data are now subscription-only for non-members. The public page is delayed by three months and exposes only a limited recent table, not the 20+ year point-in-time history needed for the preregistered historical screen. No paid subscription or third-party data purchase is authorized.

## What the series measures

NAAIM members who are active investment managers report their firm's U.S. equity exposure each Wednesday, on a scale from -200% (leveraged short) to +200% (leveraged long). The index is the average of submitted exposures. NAAIM cautions that the participant count is relatively small and that a single composite exposure number can hide different strategies within an advisory firm.

Official source: https://naaim.org/programs/naaim-exposure-index/

## Access constraints

- NAAIM's official page states that public-page data are delayed by three months.
- Subscribers receive current weekly values and more than 20 years of historical data.
- Current NAAIM members continue to receive complimentary password-protected access; non-members must purchase an annual subscription.
- NAAIM's FAQ states that API access is also subscription-based.
- The public embedded table was accessible without login, but it contained only a limited delayed recent history (approximately 2.5 years), insufficient for the fixed training/holdout design. The public chart iframe did not expose a downloadable full-history dataset.
- No account credentials, paid subscription, or third-party paid API were used.

Sources:
- NAAIM Exposure Index page: https://naaim.org/programs/naaim-exposure-index/
- NAAIM Exposure Index FAQ: https://naaim.org/programs/naaim-exposure-index/faqs/

## Research disposition

Do not use the limited public delayed table for a historical predictive screen; it would create an inadequate sample and likely bias the test toward recent market regimes. Do not infer the missing historical observations from charts or third-party snippets. If the user later supplies a lawful full-history export or authorizes a paid source, reassess the data gate before modeling.

Status remains **DATA-BLOCKED / NOT TESTED**. No change to Leading Candidate A or B.
