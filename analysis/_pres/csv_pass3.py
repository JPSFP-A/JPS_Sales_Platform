# -*- coding: utf-8 -*-
# Third pass over the billing extracts, January to September 2024 to 2026: hospitality (hotel-flag accounts billed on RT40 to RT70) and Alcoa, by class, so slide 5 can break them out.
# Hospitality and Alcoa use the same account sets as the industry slide (names starting ALCOA, hotel flag from the KAM account file).
import csv, io, json, collections, pickle
csv.field_size_limit(10 ** 9)
H = r'C:\Projects\Sales_Platform\analysis'; P = H + r'\_pres'
MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep']
pkl = pickle.load(open(H + r'\_cust\kam_fy27_accounts.pkl', 'rb'))
db = json.load(open(P + r'\db_pull.json')); acc = db['acc']; nm = db['name']; rc = db['rc']
hot = pkl['hotel'].to_dict()
HOT = {a for a in acc if hot.get(a)}
ALC = {a for a in acc if nm.get(a, '').upper().startswith('ALCOA')}
print('hotel accounts', len(HOT), 'alcoa', sorted((a, nm[a], rc[a]) for a in ALC))
def num(s):
    try: return float(str(s).replace(',', '')) if s not in ('', None) else 0.0
    except ValueError: return 0.0
out = {}
for y in (2024, 2025, 2026):
    for m in range(1, 10):
        f = H + r'\%s %02d.csv' % (MON[m - 1], y - 2000)
        rd = csv.reader(io.open(f, encoding='utf-8', errors='replace')); h = next(rd); ix = {n: i for i, n in enumerate(h)}
        kw = ix['net_kwh_billed_consump']; cc = ix['Cust_Code']; pc = ix['Prem_Code']
        hs = collections.Counter(); al = collections.Counter(); hn = set()
        for row in rd:
            if len(row) < 40: continue
            a = row[cc] + '-' + row[pc]
            if a in HOT: hs[a] += num(row[kw])
            if a in ALC: al[a] += num(row[kw])
        out['%d-%02d' % (y, m)] = {'hot': dict(hs), 'alc': dict(al)}
        print(y, m, round(sum(hs.values()) / 1e6, 2), round(sum(al.values()) / 1e6, 2), flush=True)
json.dump({'out': out, 'rc': {a: rc[a] for a in HOT | ALC}, 'nm': {a: nm[a] for a in ALC}}, open(P + r'\pass3_raw.json', 'w'))
# cross-check 2025 and 2026 against the database pull
for y in (2025, 2026):
    c = sum(sum(out['%d-%02d' % (y, m)]['hot'].values()) for m in range(1, 10)); d = sum(acc[a].get('%d-%02d' % (y, m), 0) for a in HOT for m in range(1, 10))
    ca = sum(sum(out['%d-%02d' % (y, m)]['alc'].values()) for m in range(1, 10)); da = sum(acc[a].get('%d-%02d' % (y, m), 0) for a in ALC for m in range(1, 10))
    print('check', y, 'hotels csv', round(c / 1e6, 2), 'db', round(d / 1e6, 2), 'alcoa csv', round(ca / 1e6, 2), 'db', round(da / 1e6, 2))
