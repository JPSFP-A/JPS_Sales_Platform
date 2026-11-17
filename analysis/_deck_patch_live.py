# -*- coding: utf-8 -*-
# Make the October deck builder read its numbers from the platform instead of typed constants.
s = open('_deck_oct.py', encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
LIVE = r"""
import io, requests, truststore, pandas as pd
truststore.inject_into_ssl()
_env = {}
for _l in io.open(r'C:\Projects\Sales_Platform\analysis\.env', encoding='utf-8'):
    if '=' in _l and not _l.startswith('#'): _k, _v = _l.strip().split('=', 1); _env[_k] = _v.strip('"')
_H = {'apikey': _env['SUPABASE_SERVICE_ROLE_KEY'], 'Authorization': 'Bearer ' + _env['SUPABASE_SERVICE_ROLE_KEY']}
def _get(t, p):
    rows = []; off = 0
    while True:
        r = requests.get(_env['SUPABASE_URL'] + '/rest/v1/' + t, headers={**_H, 'Range-Unit': 'items', 'Range': '%d-%d' % (off, off + 999)}, params=p, timeout=120); r.raise_for_status(); d = r.json(); rows += d
        if len(d) < 1000: break
        off += 1000
    return pd.DataFrame(rows)
_A = json.load(open(r'C:\Projects\Sales_Platform\analysis\_fy27_actuals.json'))
_bud = {(x['rate_class'], x['month']): x['kwh_budget'] / 1e6 for x in requests.get(_env['SUPABASE_URL'] + '/rest/v1/jps_budget_class_month', headers=_H, params={'select': 'rate_class,month,kwh_budget', 'year': 'eq.2026'}, timeout=60).json()}
_cl = {'RT10': 'RT10', 'RT20': 'RT20', 'RT40': 'RT40', 'RT50': 'RT50', 'RT60': 'RT60-ST', 'RT70': 'RT70'}
ACT = {k: _A['2026-10'][v] for k, v in _cl.items()}; BUD = {k: _bud[(v, 10)] for k, v in _cl.items()}
OCT25 = sum(_A['2025-10'][v] for v in _cl.values())
YTD_A = sum(_A['2026-%02d' % m][v] for m in range(1, 11) for v in _cl.values()); YTD_B = sum(_bud[(v, m)] for m in range(1, 11) for v in _cl.values()); YTD_25 = sum(_A['2025-%02d' % m][v] for m in range(1, 11) for v in _cl.values())
COM25 = sum(_A['2025-10'][_cl[k]] for k in ('RT40', 'RT50', 'RT60', 'RT70'))
_act = _get('jps_actuals', {'rate_class': 'in.(RT10,RT20)', 'segment': 'eq.Residential', 'year': 'gte.2025', 'select': 'year,month,rate_class,consumption_bucket,kwh'}); _act['g'] = _act.kwh / 1e6
_res = _act[_act.consumption_bucket != 'Prepaid']
RES_OCT = (_res[(_res.year == 2026) & (_res.month == 10)].g.sum() / _res[(_res.year == 2025) & (_res.month == 10)].g.sum() - 1) * 100
RES_YTD = (_res[(_res.year == 2026) & (_res.month <= 10)].g.sum() / _res[(_res.year == 2025) & (_res.month <= 10)].g.sum() - 1) * 100
_b = _act[(_act.rate_class == 'RT10') & (_act.month == 10) & _act.consumption_bucket.isin(['<150', '150>350', 'Zero', '350>550', '550>750', '750>950', 'over 950'])].copy()
_b['grp'] = _b.consumption_bucket.map(lambda x: 'lo' if x in ('<150', '150>350', 'Zero') else 'hi'); _bt = _b.groupby(['year', 'grp']).g.sum().unstack()
S4['bands'] = [float(_bt.loc[2025, 'lo']), float(_bt.loc[2026, 'lo']), float(_bt.loc[2025, 'hi']), float(_bt.loc[2026, 'hi'])]
"""
rep("S4 = json.load(open(HERE + r'\\_s4.json'))", "S4 = json.load(open(HERE + r'\\_s4.json'))" + LIVE)
# drop the typed October figures
i = s.index("ACT = {'RT10': 108.968"); j = s.index("VAR = {k:")
s = s[:i] + s[j:]
rep("com_25 = 125.667", "com_25 = COM25")
rep("ytd_a, ytd_b, ytd_25 = 2723.702, 2686.430, 2839.182", "ytd_a, ytd_b, ytd_25 = YTD_A, YTD_B, YTD_25")
s = s.replace("289.148", "OCT25")
# slide 1 paragraphs
rep("favorable to budget and 5.1 GWh (1.8%) above prior year.", "favorable to budget and {tot_a - OCT25:,.1f} GWh ({(tot_a / OCT25 - 1) * 100:.1f}%) above prior year.")
rep('setpar(par[1], "YTD sales of 2,723.7 GWh remained +37.3 GWh (+1.4%) favorable to budget, although 115.5 GWh (4.1%) below prior year,', 'setpar(par[1], f"YTD sales of {ytd_a:,.1f} GWh remained +{ytd_a - ytd_b:,.1f} GWh (+{(ytd_a / ytd_b - 1) * 100:.1f}%) favorable to budget, although {ytd_25 - ytd_a:,.1f} GWh ({(1 - ytd_a / ytd_25) * 100:.1f}%) below prior year,')
# slide 4 headline numbers
rep("settext(s4, 18, '+4.7%')", "settext(s4, 18, f'+{RES_OCT:.1f}%')")
rep("settext(s4, 37, f'{MINUS}3.0%')", "settext(s4, 37, f'{MINUS}{abs(RES_YTD):.1f}%')")
rep("October residential consumption increased 4.7% YoY,", "October residential consumption increased {RES_OCT:.1f}% YoY,")
open('_deck_oct.py', 'w', encoding='utf-8').write(s); print('deck builder now reads live data')
