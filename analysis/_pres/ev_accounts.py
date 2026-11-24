# -*- coding: utf-8 -*-
# EV44 by account and month, January 2025 to September 2026, from the billing extracts.
import csv, io, json, collections
csv.field_size_limit(10 ** 9)
H = r'C:\Projects\Sales_Platform\analysis'
MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
num = lambda s: float(str(s).replace(',', '')) if s not in ('', None) else 0.0
acc = collections.defaultdict(dict); meta = {}; cols = None
for y in (2025, 2026):
    for m in range(1, 13):
        if y == 2026 and m > 9: break
        f = H + r'\%s %02d.csv' % (MON[m - 1], y - 2000)
        rd = csv.reader(io.open(f, encoding='utf-8', errors='replace')); h = next(rd); ix = {n: i for i, n in enumerate(h)}
        if cols is None: cols = h
        a = ix['Srat_Code']; kw = ix['net_kwh_billed_consump']; rv = ix['net_revenue']; cc = ix['Cust_Code']; pm = ix['Prem_Code']; pa = ix['Parish']
        for row in rd:
            if len(row) < 40 or row[a] != 'EV44': continue
            k = row[cc] + '-' + row[pm]; acc[k]['%d-%02d' % (y, m)] = [num(row[kw]), num(row[rv])]
            meta[k] = {'parish': row[pa], 'row': dict(zip(h, row))} if k not in meta else meta[k]
json.dump({'acc': acc, 'meta': {k: {'parish': v['parish']} for k, v in meta.items()}, 'cols': cols}, open(H + r'\_pres\ev_accounts.json', 'w'))
print(len(acc), 'accounts')
months = ['%d-%02d' % (y, m) for y in (2025, 2026) for m in range(1, 13) if not (y == 2026 and m > 9)]
tot = {mo: sum(v.get(mo, [0])[0] for v in acc.values()) for mo in months}
print('Dec25', round(tot['2025-12']), 'Jan26', round(tot['2026-01']))
mv = sorted(acc.items(), key=lambda kv: -(kv[1].get('2026-01', [0])[0] - kv[1].get('2025-12', [0])[0]))
print('biggest Dec to Jan movers')
for k, v in mv[:8]: print(k, meta[k]['parish'], [round(v.get(mo, [0])[0]) for mo in ('2025-10', '2025-11', '2025-12', '2026-01', '2026-02', '2026-06', '2026-09')])
mv2 = sorted(acc.items(), key=lambda kv: -(kv[1].get('2026-09', [0])[0]))
print('largest in Sep 2026')
for k, v in mv2[:10]: print(k, meta[k]['parish'], [round(v.get(mo, [0])[0]) for mo in ('2025-09', '2025-12', '2026-01', '2026-03', '2026-06', '2026-09')])
