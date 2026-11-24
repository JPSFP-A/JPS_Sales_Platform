# -*- coding: utf-8 -*-
# Adds hospitality and Alcoa, January to September 2024 to 2026 (from csv_pass3.py), to the deck data for the three-year slide.
import json
P = r'C:\Projects\Sales_Platform\analysis\_pres'
r = json.load(open(P + r'\pass3_raw.json'))['out']
d = json.load(open(P + r'\pres_data_aop.json'))
ytd = lambda k, y: sum(sum(r['%d-%02d' % (y, m)][k].values()) for m in range(1, 10)) / 1e6
d['brk'] = {k: {'y24': ytd(k, 2024), 'y25': ytd(k, 2025), 'y26': ytd(k, 2026)} for k in ('hot', 'alc')}
json.dump(d, open(P + r'\pres_data_aop.json', 'w'))
T = {y: sum(d['tot'][y][:9]) for y in ('y24', 'y25', 'y26')}; CB = {y: sum(d['carib']['%d-%02d' % (int(y[1:]) + 2000, m)] for m in range(1, 10)) for y in T}
for y in T:
    oth = T[y] - d['brk']['hot'][y] - d['brk']['alc'][y] - CB[y]; print(y, 'total', round(T[y], 1), 'hot', round(d['brk']['hot'][y], 1), 'alc', round(d['brk']['alc'][y], 1), 'carib', round(CB[y], 1), 'other', round(oth, 1))
for k, nm in (('hot', 'hospitality'), ('alc', 'alcoa')):
    b = d['brk'][k]; print(nm, 'chg 26v25', round(b['y26'] - b['y25'], 1), round((b['y26'] / b['y25'] - 1) * 100, 1), '25v24', round((b['y25'] / b['y24'] - 1) * 100, 1))
o = {y: T[y] - d['brk']['hot'][y] - d['brk']['alc'][y] - CB[y] for y in T}
print('other 25v24', round((o['y25'] / o['y24'] - 1) * 100, 1), '26v25', round((o['y26'] / o['y25'] - 1) * 100, 1), 'total chg', round(T['y26'] - T['y25'], 1))
