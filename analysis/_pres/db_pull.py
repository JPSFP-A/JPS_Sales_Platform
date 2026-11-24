# -*- coding: utf-8 -*-
# RT10 consumption bands and commercial account kWh by month, January 2025 to September 2026, from jps_actuals.
import io, json, requests, truststore, collections
truststore.inject_into_ssl()
env = {}
for l in io.open(r'C:\Projects\Sales_Platform\analysis\.env', encoding='utf-8'):
    if '=' in l and not l.startswith('#'): k, v = l.strip().split('=', 1); env[k] = v.strip('"')
H = {'apikey': env['SUPABASE_SERVICE_ROLE_KEY'], 'Authorization': 'Bearer ' + env['SUPABASE_SERVICE_ROLE_KEY']}
U = env['SUPABASE_URL'] + '/rest/v1/jps_actuals'
bands = {}; acc = collections.defaultdict(dict); nm = {}; rc = {}
for y in (2025, 2026):
    for m in range(1, 10 if y == 2026 else 13):
        key = '%d-%02d' % (y, m)
        r = requests.get(U, headers=H, params={'select': 'consumption_bucket,kwh,customer_count', 'year': 'eq.%d' % y, 'month': 'eq.%d' % m, 'rate_class': 'eq.RT10', 'parish': 'eq.ALL'}, timeout=120).json()
        bands[key] = {x['consumption_bucket']: [x['kwh'] or 0, x['customer_count'] or 0] for x in r}
        for cls in ('RT40', 'RT50', 'RT60-ST', 'RT70'):
            off = 0
            while True:
                r = requests.get(U, headers=H, params={'select': 'jps_ac,name,kwh', 'year': 'eq.%d' % y, 'month': 'eq.%d' % m, 'rate_class': 'eq.' + cls, 'order': 'id', 'limit': '1000', 'offset': str(off)}, timeout=120).json()
                for x in r:
                    a = x['jps_ac']; acc[a][key] = acc[a].get(key, 0) + (x['kwh'] or 0); nm[a] = x['name']; rc[a] = cls
                if len(r) < 1000: break
                off += 1000
        print(key, len(acc), flush=True)
json.dump({'bands': bands, 'acc': acc, 'name': nm, 'rc': rc}, open(r'C:\Projects\Sales_Platform\analysis\_pres\db_pull.json', 'w'))
