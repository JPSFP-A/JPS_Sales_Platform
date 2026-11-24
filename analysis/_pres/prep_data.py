# -*- coding: utf-8 -*-
# Data for the 2027 sales presentation. Everything is read from the saved forecast run, the actuals file and the parish table; nothing is typed in except the bridge cells read from the driver report and the AOP slide.
import json, pickle, re, html
H = r'C:\Projects\Sales_Platform\analysis'
CL = ['RT10', 'RT20', 'RT40', 'RT50', 'RT60-ST', 'RT70']
A = json.load(open(H + r'\_fy27_actuals.json')); R = json.load(open(H + r'\_fy27_result.json')); N = json.load(open(H + r'\_cust\_novdec_outlook.json'))
mon = lambda y, m: '%d-%02d' % (y, m)
def ser(y, c): return [A[mon(y, m)][c] if mon(y, m) in A else None for m in range(1, 13)]
d = {}
d['months'] = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
cls = {}
for c in CL:
    s25, s26 = ser(2025, c), ser(2026, c)
    s26 = [v if v is not None else N[c][i - 10] for i, v in enumerate(s26)]   # Nov and Dec 2026 from the bottom-up outlook
    cls[c] = {'y25': s25, 'y26': s26, 'y27': R['f27'][c]}
d['cls'] = cls
tot = lambda k: [sum(cls[c][k][i] for c in CL) for i in range(12)]
d['tot'] = {k: tot(k) for k in ('y25', 'y26', 'y27')}
d['fy'] = {k: sum(d['tot'][k]) for k in d['tot']}
d['fy_cls'] = {c: {k: sum(cls[c][k]) for k in ('y25', 'y26', 'y27')} for c in CL}
d['held'] = R['held']; d['le'] = R['le']
# parish heat map: RT10, all segments, year on year by month; Portmore sits in St Catherine, KSAN and KSAS are Kingston and St Andrew
import pandas as pd
df = pickle.load(open(H + r'\_deck\_resparish.pkl', 'rb'))
df = df[(df.rate_class == 'RT10') & (df.parish != 'UNMAPPED')].copy()
reg = {'Portmore': 'St. Catherine', 'St. Catherine': 'St. Catherine', 'KSAN': 'Kingston & St Andrew', 'KSAS': 'Kingston & St Andrew'}
df['region'] = df.parish.map(lambda p: reg.get(p, p))
g = df.groupby(['region', 'year', 'month']).kwh.sum() / 1e6
par = {}
for r in sorted(df.region.unique()):
    yoy = []
    for m in range(1, 11):
        a, b = g.get((r, 2026, m)), g.get((r, 2025, m))
        yoy.append(None if a is None or b is None or b == 0 else round((a / b - 1) * 100, 2))
    ytd26 = sum(g.get((r, 2026, m), 0) for m in range(1, 11)); ytd25 = sum(g.get((r, 2025, m), 0) for m in range(1, 11))
    par[r] = {'yoy': yoy, 'ytd': round((ytd26 / ytd25 - 1) * 100, 2), 'gwh26': round(ytd26, 2), 'gwh25': round(ytd25, 2)}
d['parish'] = par
# the bridge: from the driver report (section 2, by rate class), GWh
t = open(H + r'\JPS_Sales_Forecast_Driver_Report_Nov2026.html', encoding='utf-8').read()
m = re.search(r'<h3>By rate class</h3><table>(.*?)</table>', t, re.S)
rows = [[html.unescape(re.sub(r'<[^>]+>', '', c)).strip().replace('\u2212', '-').replace('\u2014', '0') for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', r, re.S)] for r in re.findall(r'<tr>(.*?)</tr>', m.group(1), re.S)]
heads = rows[0][1:-1]
d['drivers'] = heads
d['bridge'] = {CL[i]: {h: float(v) for h, v in zip(heads, rows[i + 1][1:-1])} for i in range(6)}
d['bridge_total'] = {CL[i]: float(rows[i + 1][-1]) for i in range(6)}

d['fy26_out'] = sum(R['fy26'].values())
def tab(sec_prefix):
    m = re.search(r'<h2>' + re.escape(sec_prefix) + r'.*?</h2>(.*?)(?=<h2>|$)', t, re.S)
    tb = re.search(r'<table>(.*?)</table>', m.group(1), re.S).group(1)
    return [[html.unescape(re.sub(r'<[^>]+>', '', c)).strip().replace('−', '-') for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', r, re.S)] for r in re.findall(r'<tr[^>]*>(.*?)</tr>', tb, re.S)]
dr = tab('9. Commercial Defection')
d['def'] = [{'n': r[0], 'c': r[1].split()[0], 'y26': float(r[2]), 'y27': float(r[3]), 'chg': float(r[4]), 'why': r[6]} for r in dr[1:] if r[0] != 'Total']
hr = tab('10. Storm Recovery')
d['hotels'] = [{'c': r[0], 'n': int(r[1]), 'y26': float(r[2]), 'y27': float(r[3]), 'chg': float(r[4].replace('+', '')), 'y28': float(r[5])} for r in hr[1:] if r[0] != 'Total']
wr = tab('6. Temperature')
d['anom'] = [float(x) for x in wr[1][1:13]]; d['loadpct'] = [float(x) for x in wr[2][1:13]]
json.dump(d, open(H + r'\_pres\pres_data.json', 'w'))
print('fy26_out', round(d['fy26_out'], 1), 'def rows', len(d['def']), sum(x['chg'] for x in d['def']), 'hotels', len(d['hotels']), 'anom', d['anom'][:3], d['loadpct'][:3])

print('FY', {k: round(v, 1) for k, v in d['fy'].items()})
print('fy_cls', {c: {k: round(v, 1) for k, v in d['fy_cls'][c].items()} for c in CL})
print('held', {k: round(v, 1) for k, v in d['held'].items()}, 'sum', round(sum(d['held'].values()), 1))
print('parish', {k: (v['ytd'], v['yoy'][-1]) for k, v in par.items()})
print('bridge total', round(sum(d['bridge_total'].values()), 1), 'drivers', heads)

# ---- extra tables for the deck ----
d['fy26_out'] = sum(R['fy26'].values())
def tab(sec_prefix):
    mm = re.search(r'<h2>' + re.escape(sec_prefix) + r'.*?</h2>(.*?)(?=<h2>|$)', t, re.S)
    tb = re.search(r'<table>(.*?)</table>', mm.group(1), re.S).group(1)
    return [[html.unescape(re.sub(r'<[^>]+>', '', c)).strip().replace('−', '-') for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', r, re.S)] for r in re.findall(r'<tr[^>]*>(.*?)</tr>', tb, re.S)]
dr = [r for r in tab('9. Commercial Defection') if len(r) >= 7]
d['def'] = [{'n': r[0], 'c': r[1].split()[0], 'y26': float(r[2]), 'y27': float(r[3]), 'chg': float(r[4]), 'why': r[6]} for r in dr[1:] if r[0] != 'Total']
hr = [r for r in tab('10. Storm Recovery') if len(r) >= 7]
d['hotels'] = [{'c': r[0], 'n': int(r[1]), 'y26': float(r[2]), 'y27': float(r[3]), 'chg': float(r[4].replace('+', '')), 'y28': float(r[5])} for r in hr[1:] if r[0] != 'Total']
wr = tab('6. Temperature')
d['anom'] = [float(x) for x in wr[1][1:13]]; d['loadpct'] = [float(x) for x in wr[2][1:13]]
json.dump(d, open(H + r'\_pres\pres_data.json', 'w'))
print('fy26_out', round(d['fy26_out'], 1), 'def', len(d['def']), round(sum(x['chg'] for x in d['def']), 1), 'hotels', len(d['hotels']), d['anom'][:3], d['loadpct'][:3])

tr = [r for r in hr if r[0] == 'Total'][0]
d['hotels_tot'] = {'n': int(tr[1]), 'y26': float(tr[2]), 'y27': float(tr[3]), 'chg': float(tr[4].replace('+', '')), 'y28': float(tr[5])}
json.dump(d, open(H + r'\_pres\pres_data.json', 'w')); print('hotels_tot', d['hotels_tot'])

m2 = re.search(r'<h2>2\. FY2026 to FY2027.*?</h2>(.*?)(?=<h3>By rate class|<h2>)', t, re.S)
d['drvtot'] = {}
for r in re.findall(r'<tr>(.*?)</tr>', m2.group(1), re.S):
    c = [html.unescape(re.sub(r'<[^>]+>', '', x)).strip() for x in re.findall(r'<td[^>]*>(.*?)</td>', r, re.S)]
    if len(c) >= 3 and re.match(r'^[+−-]?\d', c[2]) and 'sub' not in r[:40]:
        d['drvtot'][c[0]] = float(c[2].replace('−', '-'))
json.dump(d, open(H + r'\_pres\pres_data.json', 'w')); print('drvtot', d['drvtot'].get('Hotel recovery'), len(d['drvtot']))
