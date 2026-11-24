import sys, json, collections
sys.path.insert(0, r'C:\Projects\Sales_Platform\analysis\_cust')
from db import fetch
acc = collections.defaultdict(lambda: collections.defaultdict(float)); nm = {}; rc = {}
for cls in ('RT40', 'RT50', 'RT60-ST', 'RT70'):
    rows = fetch('jps_actuals', f'select=jps_ac,name,rate_class,year,month,kwh&rate_class=eq.{cls}&year=gte.2024&month=lte.9&order=id')
    for r in rows:
        k = r['jps_ac']; acc[k]['%d' % r['year']] += r['kwh'] or 0; nm[k] = r['name']; rc[k] = cls
    print(cls, len(rows), flush=True)
json.dump({'acc': acc, 'name': nm, 'rc': rc}, open(r'C:\Projects\Sales_Platform\analysis\_pres\comm_ytd_2024_26.json', 'w'))
print('done')
