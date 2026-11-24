# -*- coding: utf-8 -*-
# Q2 (April to June) 2024 against 2025 from the billing extracts: kWh by account and group, and RT10 customers.
import csv, io, json, collections
csv.field_size_limit(10 ** 9)
HERE = r'C:\Projects\Sales_Platform\analysis'
MON = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
def num(s):
    try: return float(str(s).replace(',', '')) if s not in ('', None) else 0.0
    except ValueError: return 0.0
def grp(s):
    if s in ('RT10', 'NB10', 'EV44', 'PR10', 'PC10', 'RT11'): return 'RT10'
    if s.startswith(('RT2', 'NB20')): return 'RT20'
    if s.startswith(('RT4', 'NB40')): return 'RT40'
    if s.startswith('RT5'): return 'RT50'
    if s.startswith('RT6'): return 'RT60'
    if s.startswith('RT7'): return 'RT70'
    return 'OTHER'
acc = collections.defaultdict(lambda: {'g': '', 'k': {}})
res = {}
for y in (2024, 2025):
    for m in (7, 8, 9):
        f = HERE + r'\%s %02d.csv' % (MON[m - 1], y - 2000)
        rd = csv.reader(io.open(f, encoding='utf-8', errors='replace')); h = next(rd); ix = {n: i for i, n in enumerate(h)}
        a = ix['Srat_Code']; kw = ix['net_kwh_billed_consump']; cc = ix['Cust_Code']; pc = ix['Prem_Code']; cb = ix['cust_billed']; nm = ix['Name']
        n10 = 0; k10 = 0.0; c10 = 0
        for row in rd:
            if len(row) < 40: continue
            g = grp(row[a]); k = num(row[kw]); key = row[cc] + '-' + row[pc]
            if g != 'RT10':
                x = acc[key]; x['g'] = g; x['n'] = row[nm]; x['k']['%d-%02d' % (y, m)] = x['k'].get('%d-%02d' % (y, m), 0) + k
            else:
                if row[cb] == '1' and k > 0: c10 += 1; k10 += k
        res['%d-%02d' % (y, m)] = {'rt10_customers': c10, 'rt10_kwh': k10}
        print(y, m, c10, round(k10 / 1e6, 2), flush=True)
json.dump({'acc': acc, 'res': res}, open(HERE + r'\_pres\q3_raw.json', 'w'))
print('done')
