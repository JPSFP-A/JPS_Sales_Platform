# -*- coding: utf-8 -*-
# EV44 meter multiplier and billing adjustments by account and month, January 2025 to September 2026.
import csv, io, json, collections
csv.field_size_limit(10 ** 9)
H = r'C:\Projects\Sales_Platform\analysis'
MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
num = lambda s: float(str(s).replace(',', '')) if s not in ('', None) else 0.0
months = ['%d-%02d' % (y, m) for y in (2025, 2026) for m in range(1, 13) if not (y == 2026 and m > 9)]
mult = collections.defaultdict(dict); adj = collections.defaultdict(dict); kwh = collections.defaultdict(dict); est = {}
for mo in months:
    y, m = int(mo[:4]), int(mo[5:])
    rd = csv.reader(io.open(H + r'\%s %02d.csv' % (MON[m - 1], y - 2000), encoding='utf-8', errors='replace')); h = next(rd); ix = {n: i for i, n in enumerate(h)}
    for row in rd:
        if len(row) < 40 or row[ix['Srat_Code']] != 'EV44': continue
        k = row[ix['Cust_Code']] + '-' + row[ix['Prem_Code']]
        mult[k][mo] = row[ix['multilpier']]; adj[k][mo] = num(row[ix['kwh_billed_consump_adj']]); kwh[k][mo] = num(row[ix['net_kwh_billed_consump']]); est[k] = row[ix['established_date']]
ch = {}
print('accounts whose multiplier changed')
for k, v in mult.items():
    seq = [(mo, v[mo]) for mo in months if mo in v]
    vals = [x[1] for x in seq]
    if len(set(vals)) > 1:
        first = [mo for i, (mo, x) in enumerate(seq) if i and x != seq[i - 1][1]]
        print(k, est[k], 'mult by month', ''.join(sorted(set(vals))), 'changes at', first, 'kWh before/after', [round(kwh[k].get(first[0], 0)) if first else None])
        ch[k] = first
print('accounts by multiplier in Sep 2026', collections.Counter(v.get('2026-09') for v in mult.values()))
big = [(k, [round(adj[k].get(mo, 0)) for mo in months[-12:]]) for k in adj if any(abs(x) > 0 for x in adj[k].values())]
print('accounts with kWh adjustments', len(big)); [print(b) for b in big[:6]]
json.dump({'mult': mult, 'adj': adj, 'kwh': kwh}, open(H + r'\_pres\ev_mult.json', 'w'))
# like-for-like: kWh from accounts whose multiplier never changed
tot = {mo: sum(v.get(mo, 0) for k, v in kwh.items()) for mo in months}; stable = {mo: sum(v.get(mo, 0) for k, v in kwh.items() if k not in ch) for mo in months}
print('month total stable-multiplier accounts')
for mo in months: print(mo, round(tot[mo]), round(stable[mo]))
