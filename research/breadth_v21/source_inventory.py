#!/usr/bin/env python3
"""Inventory primary and supplemental source labels in the published Parquet."""
import argparse
import csv
import duckdb

p = argparse.ArgumentParser()
p.add_argument('--prices', required=True)
p.add_argument('--output', required=True)
p.add_argument('--priority', default='')
p.add_argument('--github-output', default='')
a = p.parse_args()
con = duckdb.connect()
rows = con.execute("""
  SELECT upper(trim(CAST(ticker AS VARCHAR))) ticker,
         trim(CAST(source AS VARCHAR)) source,
         COUNT(*) source_rows
  FROM read_parquet(?)
  GROUP BY 1,2 ORDER BY 1,2
""", [a.prices]).fetchall()
base = []
for ticker, source, count in rows:
    supplemental = source.endswith(('-patch', '-splice')) or source == 'carried-patch'
    if not supplemental:
        base.append((ticker, source, count))
with open(a.output, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['ticker','source','source_rows','source_class'])
    for ticker, source, count in rows:
        cls = 'supplemental' if source.endswith(('-patch','-splice')) or source == 'carried-patch' else 'primary_candidate'
        w.writerow([ticker, source, count, cls])
per_ticker = {}
for ticker, source, count in base:
    per_ticker.setdefault(ticker, set()).add(source)
multiple = {t: s for t, s in per_ticker.items() if len(s) > 1}
observed = sorted({s for _,s,_ in base})
priority = [x.strip() for x in a.priority.split(',') if x.strip()]
ready = True
reason = 'Each ticker has exactly one primary source; no priority list needed.'
if priority:
    missing = sorted(set(observed) - set(priority))
    extra = sorted(set(priority) - set(observed))
    if len(priority) != len(set(priority)) or missing or extra:
        ready = False
        reason = f'Priority list must include each observed primary source exactly once. Missing={missing}; extra={extra}; duplicates={len(priority)!=len(set(priority))}.'
elif multiple:
    ready = False
    reason = f'{len(multiple)} tickers have multiple primary sources. Review source_inventory.csv and rerun with an explicit source_priority input.'
print(f'Primary source labels: {observed}')
print(f'Tickers with multiple primary sources: {len(multiple)}')
print(reason)
if a.github_output:
    with open(a.github_output, 'a', encoding='utf-8') as f:
        f.write(f'ready={str(ready).lower()}\n')
        f.write('reason<<EOF\n'+reason+'\nEOF\n')
if not ready:
    print('Breadth calculation intentionally skipped; source selection must be explicit.')
