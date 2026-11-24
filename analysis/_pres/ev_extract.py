# -*- coding: utf-8 -*-
# EV44 (EV charging tariff) by month from the billing extracts: kWh, revenue, accounts, parish and site start dates. January 2024 to September 2026.
import csv, io, json, collections, datetime
csv.field_size_limit(10 ** 9)
HERE = r'C:\Projects\Sales_Platform\analysis'
MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
num = lambda s: float(s) if s not in ('', None) else 0.0
out = {}
for y in (2024, 2025, 2026):
    for m in range(1, 13):
        if y == 2026 and m > 9: break
        f = HERE + r'\%s %02d.csv' % (MON[m - 1], y - 2000)
        rd = csv.reader(io.open(f, encoding='utf-8', errors='replace')); h = next(rd); ix = {n: i for i, n in enumerate(h)}
        a = ix['Srat_Code']; kw = ix['net_kwh_billed_consump']; rv = ix['net_revenue']; pa = ix['Parish']; ed = ix['established_date']; cb = ix['cust_billed']; ac = ix['Cust_Code']; pm = ix['Prem_Code']
        k = 0.0; r = 0.0; n = 0; par = collections.Counter(); parkwh = collections.Counter(); sites = set(); eds = []; rt10 = 0.0
        for row in rd:
            if len(row) < 40: continue
            if row[a] == 'EV44':
                kk = num(row[kw]); k += kk; r += num(row[rv]); par[row[pa]] += 1; parkwh[row[pa]] += kk; sites.add((row[ac], row[pm]));
                if kk > 0: n += 1
                eds.append(row[ed])
        out['%d-%02d' % (y, m)] = {'kwh': k, 'rev': r, 'rows': sum(par.values()), 'active': n, 'parish': dict(par), 'parish_kwh': dict(parkwh), 'est': eds}
        print('%d-%02d' % (y, m), round(k), round(r), sum(par.values()), n, flush=True)
json.dump(out, open(HERE + r'\_pres\ev44_raw.json', 'w'))
