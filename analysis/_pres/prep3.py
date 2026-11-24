# -*- coding: utf-8 -*-
# Puts the deck on the AOP basis: FY2026 expected 3,299.7 to FY2027 AOP 3,439.5, from the September detail report (the August forecast, updated for the September close).
# Actuals stay at September 2026; October to December 2026 and all of 2027 come from the register that the AOP is held at.
import json, re, html, os
H = r'C:\Projects\Sales_Platform\analysis'; P = H + r'\_pres'
d = json.load(open(P + r'\pres_data.json'))
CL = ['RT10', 'RT20', 'RT40', 'RT50', 'RT60-ST', 'RT70']
t = open(H + r'\_driver_report_detail_sep2026.html', encoding='utf-8', errors='ignore').read()
cl = lambda c: html.unescape(re.sub(r'<[^>]+>', '', c)).strip().replace('\u2212', '-').replace('\u2013', '-')
def tables(chunk): return [[[cl(c) for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', r, re.S)] for r in re.findall(r'<tr[^>]*>(.*?)</tr>', tb, re.S)] for tb in re.findall(r'<table[^>]*>(.*?)</table>', chunk, re.S)]
secs = {}
for m in re.finditer(r'<h2>(.*?)</h2>(.*?)(?=<h2>|$)', t, re.S): secs[cl(m.group(1))] = m.group(2)
sec = lambda p: [v for k, v in secs.items() if k.startswith(p)][0]
num = lambda s: float(re.sub(r'[^0-9.\-]', '', s.replace(',', '')) or 0)
a = {}
# ---- section 1: class outlook and Caribbean Cement
t1 = tables(sec('1. Three-Year'))
a['class'] = {r[0].split()[0]: {'fy25': num(r[1]), 'fy26': num(r[2]), 'fy27': num(r[4]), 'fy28': num(r[6])} for r in t1[0][1:] if r[0] != 'Total'}
tot = [r for r in t1[0] if r[0] == 'Total'][0]; a['total'] = {'fy25': num(tot[1]), 'fy26': num(tot[2]), 'fy27': num(tot[4]), 'fy28': num(tot[6])}
a['carib'] = {'fy26': num(t1[1][1][1]), 'fy27': num(t1[1][1][2]), 'fy28': num(t1[1][1][4]), 'oth26': num(t1[1][2][1]), 'oth27': num(t1[1][2][2]), 'oth28': num(t1[1][2][4])}
# ---- section 2: drivers and sub-drivers
rows = tables(sec('2. FY2026'))[0]
steps = []; cur = None
for r in rows[1:]:
    if len(r) < 4: continue
    if r[0] and r[0] != 'Total movement': cur = {'driver': r[0], 'gwh': num(r[3]), 'sub': []}; steps.append(cur)
    elif r[1] and cur is not None: cur['sub'].append({'n': r[1], 'cls': r[2], 'gwh': num(r[3]) if re.search(r'\d', r[3]) else None, 'why': r[4] if len(r) > 4 else ''})
a['drivers'] = steps
# ---- 4.4 RT10 bands, July on July
for tb in tables(sec('4. New Load')):
    if tb[0] and tb[0][0].startswith('Consumption band') and 'Customers Jul-25' in tb[0][1]:
        a['bands'] = [{'b': r[0], 'c25': num(r[1]), 'c26': num(r[2]), 'chg': num(r[3]), 'kpc': (num(r[4]) if len(r) > 4 and r[4] else None), 'kchg': (r[5] if len(r) > 5 else '')} for r in tb[1:]]; break
# ---- 7 solar table
s7 = tables(sec('7. Solar'))[0]
a['solar'] = {'months': s7[0][1:], 'cust': [num(x) for x in s7[1][1:]], 'mwh': [num(x) for x in s7[2][1:]], 'cred': [num(x) for x in s7[3][1:]]}
# ---- 8 industry and 9 defection
a['industry'] = [{'n': r[0], 'accts': num(r[1]), 'y26': (num(r[2]) if re.search(r'\d', r[2]) else None), 'y27': (num(r[3]) if re.search(r'\d', r[3]) else None), 'chg': num(r[4])} for r in tables(sec('8. Commercial'))[0][1:] if len(r) >= 5]
a['def'] = [{'n': r[0], 'c': r[1], 'y26': num(r[2]), 'y27': num(r[3]), 'chg': num(r[4]), 'why': r[5]} for r in tables(sec('9. Commercial'))[0][1:] if len(r) >= 6 and not r[0].startswith('Total')]
# ---- monthly register: 2026 expected (LE) and 2027 AOP by class
src = open(H + r'\_build_wb_v2.py', encoding='utf-8').read(); ns = {}
for name in ('m26', 'm27', 'm28'):
    i = src.index(name + ' = {'); j = src.index(chr(10) + '}' + chr(10), i) + 3; exec(src[i:j], ns)
G = 1e6
reg = {y: {c: [v / G for v in ns['m%d' % (y - 2000)][c]] for c in CL} for y in (2026, 2027, 2028)}
a['reg_tot'] = {str(y): sum(sum(reg[y][c]) for c in CL) for y in reg}
a['fy'] = {'y25': a['total']['fy25'], 'y26': 3299.7, 'y27': 3439.5, 'y28': 3514.7}
json.dump(a, open(P + r'\aop.json', 'w'))
# overwrite 2026 Oct to Dec and all of 2027 in the deck series with the register
ytd_plat = sum(sum(d['cls'][c]['y26'][:9]) for c in CL); q4reg = sum(sum(reg[2026][c][9:12]) for c in CL); kq = (3299.7 - ytd_plat) / q4reg
for c in CL:
    for i in range(9, 12): d['cls'][c]['y26'][i] = reg[2026][c][i] * kq
    d['cls'][c]['y27'] = reg[2027][c]
d['tot']['y26'] = [sum(d['cls'][c]['y26'][i] for c in CL) for i in range(12)]; d['tot']['y27'] = [sum(d['cls'][c]['y27'][i] for c in CL) for i in range(12)]
d['fy'] = {k: sum(d['tot'][k]) for k in d['tot']}; d['fy_cls'] = {c: {k: sum(d['cls'][c][k]) for k in ('y25', 'y26', 'y27')} for c in CL}
d['aop'] = a; d['fy26_out'] = 3299.7
d['held'] = {c: sum(reg[2027][c]) for c in CL}; d['le'] = {c: sum(reg[2026][c]) for c in CL}
json.dump(d, open(P + r'\pres_data_aop.json', 'w'))
print('register totals', {k: round(v, 1) for k, v in a['reg_tot'].items()}, 'deck FY', {k: round(v, 1) for k, v in d['fy'].items()})
print('class', {c: (v['fy26'], v['fy27']) for c, v in a['class'].items()}, a['total'], a['carib'])
print('drivers', [(s['driver'][:22], s['gwh'], len(s['sub'])) for s in steps])
print('bands', [(b['b'], b['c25'], b['c26']) for b in a.get('bands', [])][:3], 'solar', a['solar']['cust'], 'ind', len(a['industry']), 'def', [(x['n'][:10], x['chg']) for x in a['def']])
