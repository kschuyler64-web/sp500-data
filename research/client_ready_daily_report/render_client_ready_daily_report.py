from pathlib import Path
import json
O=Path("output")
s=json.loads((O/"daily_allocation_summary.json").read_text())
def pct(x,dec=2):
    return "n/a" if x is None else f"{x*100:.{dec}f}%"
def weights(w):
    names=["SPY","QQQ","IEF","XLP"]
    return " / ".join(f"{k} {w.get(k,0)*100:.1f}%" for k in names if w.get(k,0)>1e-10) or "100% cash"
def candidate_block(label,key):
    c=s["candidates"][key]
    low="n/a" if c["running_low"] is None else f"{c['running_low']:.2f}"
    return "\n".join([
      f"### {label}",
      f"- Model state at latest close: **{c['state_at_latest_close']}**",
      f"- Candidate A monthly regime: **{'Risk-on' if c['base_risk_on'] else 'Defensive'}**",
      f"- Model target at the December 14 close: **{weights(c['current_close_target'])}**",
      f"- Pending next-session action: **{c['pending_action']}**",
      f"- Target after the next-session open action: **{weights(c['next_open_target'])}**",
      f"- SPY running low during current defensive phase: **{low}**",
      f"- SPY rebound from that low: **{pct(c['rebound_pct'])}**",
      f"- Recent early-entry events: {json.dumps(c['event_counts'],sort_keys=True)}"
    ])
lines=[
"# Daily Allocation Report — Client-Ready Candidates A and B","",
f"**Prepared:** {s['report_date']}  ",
f"**Latest completed market session:** {s['data_through']}  ",
f"**Next eligible execution session:** {s['next_session']}  ",
"**Status:** Model status report only; not a brokerage instruction or evidence of actual holdings.","",
"## Executive status","",
f"- Latest completed monthly signal: **{s['last_completed_month_end']}**.",
f"- Candidate A SPY/XLU 10-month ratio change: **{pct(s['spy_xlu_ratio_change_10m'],4)}**.",
f"- Candidate A regime: **{'Risk-on' if s['candidate_a_risk_on'] else 'Defensive'}**.",
f"- Candidate B 14-month monthly Wilder RSI: SPY **{s['rsi14_monthly_wilder_spy']:.2f}**, QQQ **{s['rsi14_monthly_wilder_qqq']:.2f}**; QQQ leadership: **{'Yes' if s['qqq_rsi_leads_spy'] else 'No'}**.",
f"- Latest SPY annualized 20-session realized volatility: **{pct(s['vol20_latest'])}**; value three sessions earlier: **{pct(s['vol20_3_sessions_prior'])}**; volatility gate: **{'TRUE' if s['vol20_declining_3d_latest'] else 'FALSE'}**.","",
"## Account holdings versus model targets","",
"**Last confirmed account holdings: UNKNOWN.** No brokerage position export or user-confirmed holdings snapshot was available. The model weights below are not actual holdings and do not confirm that any trade was placed or filled.","",
"## Latest completed monthly signals","",
f"- SPY/XLU adjusted-close ratio on {s['last_completed_month_end']}: **{s['spy_xlu_ratio']:.8f}**.",
f"- Ratio ten completed months earlier ({s['prior_comparison_month_end']}): **{s['spy_xlu_ratio_10m_prior']:.8f}**.",
f"- Ten-month ratio change: **{pct(s['spy_xlu_ratio_change_10m'],4)}**. Strictly positive means risk-on; zero or negative means defensive.",
f"- Candidate B overlay: QQQ RSI **{s['rsi14_monthly_wilder_qqq']:.4f}** versus SPY RSI **{s['rsi14_monthly_wilder_spy']:.4f}**. QQQ must be strictly higher to replace SPY during risk-on; it is **{'leading' if s['qqq_rsi_leads_spy'] else 'not leading'}**.","",
"## Candidate allocations","",
candidate_block("Client-Ready Candidate A","A"),"",
candidate_block("Client-Ready Candidate B","B"),"",
"## Rules applied","",
"- Candidate A base regime: month-end SPY adjusted-close / XLU adjusted-close ratio compared with its value ten completed months earlier. Risk-on = 100% SPY; defensive = 75% IEF / 25% XLP.",
"- Candidate B: same Candidate A regime. During risk-on only, 14-month monthly Wilder RSI(QQQ) strictly greater than RSI(SPY) switches the equity holding to 100% QQQ; otherwise 100% SPY. Defensive allocation remains 75% IEF / 25% XLP.",
"- Both client-ready versions include the 4% SPY rebound-from-running-low early-entry trigger, the vol20_declining_3d completed-close gate, and 1% buffered reversal. Early entry is 50% SPY plus 50% of the exact saved pre-entry holdings. A failed entry restores those saved holdings at the next eligible open. Rearming requires a fresh lower close. Monday suspension is OFF.",
"- Signals are evaluated on completed closes and implemented at the next eligible common XNYS session open. Assumed transaction cost remains 5 basis points per traded side.","",
"## Data provenance and limitations","",
f"- Upstream dataset: {s['price_source']}.",
f"- Latest daily SPY close: **{s['spy_close_latest']:.4f}**.",
f"- SPY, XLU, QQQ, IEF, and XLP all use Yahoo source rows in this snapshot and all end on {s['data_through']}.",
f"- Frozen input prices.parquet SHA-256: {s['source_snapshot_sha256']}.",
"- This run recalculates current signals and daily state-machine targets. It does not calculate portfolio NAV, fees, shares, tax lots, or trade quantities.",
"- The 5 bps per-side cost is a modeling assumption, not a brokerage fee quote. No spread, slippage, taxes, or market impact are estimated.",
"- No brokerage connection or order submission is involved. Actual holdings and execution status remain unknown.",
"- The candidates have not been approved as live client strategies. Historical performance remains in-sample and is not a guarantee of future results.","",
"## Calculation files","",
"- daily_allocation_summary.json — current signal and target summary.",
"- candidate_A_daily_state.csv / candidate_B_daily_state.csv — daily state and weights through the latest session.",
"- candidate_A_events.csv / candidate_B_events.csv — entry, exit, rearm, and monthly override events.",
"- source_coverage.csv — selected ETF source dates and row counts.",
"- source_manifest.json — rule settings, source provenance, and limitations."
]
(O/"CLIENT_READY_DAILY_ALLOCATION_REPORT.md").write_text("\n".join(lines)+"\n")
