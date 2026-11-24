# -*- coding: utf-8 -*-
# RT10 postpaid kWh and customers by parish, April to September 2024 and 2025, from the billing extracts.
import csv, io, json, collections
csv.field_size_limit(10 ** 9)
HERE = r'C:\Projects\Sales_Platform\analysis'
MON = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
def num(s):
    try: return float(str(s).replace(',', '')) if s not in ('', None) else 0.0
    except ValueError: return 0.0
out = {}
for y in (2024, 2025):
    for m in range(4, 10):
        f = HERE + r'\%s %02d.csv' % (MON[m - 1], y - 2000)
        rd = csv.reader(io.open(f, encoding='utf-8', errors='replace')); h = next(rd); ix = {n: i for i, n in enumerate(h)}
        a = ix['Srat_Code']; kw = ix['net_kwh_billed_consump']; pa = ix['Parish']; cb = ix['cust_billed']
        d = collections.defaultdict(lambda: [0.0, 0])
        for row in rd:
            if len(row) < 40 or row[a] not in ('RT10', 'NB10', 'EV44', 'PR10', 'PC10', 'RT11'): continue
            k = num(row[kw])
            if row[cb] == '1' and k > 0: x = d[row[pa]]; x[0] += k; x[1] += 1
        out['%d-%02d' % (y, m)] = {p: v for p, v in d.items()}; print(y, m, len(d), flush=True)
json.dump(out, open(HERE + r'\_pres\par_raw.json', 'w'))
