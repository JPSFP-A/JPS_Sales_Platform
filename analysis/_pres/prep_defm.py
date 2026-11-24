# Adds the monthly billed GWh (Jan 2024 to Sep 2026) of the documented defecting customers to the deck data.
# Source: jps_actuals, all accounts of each customer (defection_monthly.json, pulled with analysis/_cust/db.py).
import json, os
P = r'C:\Projects\Sales_Platform\analysis\_pres'
m = json.load(open(os.path.join(P, 'defection_monthly.json')))
for f in ('pres_data.json', 'pres_data_aop.json'):
    path = os.path.join(P, f)
    d = json.load(open(path)); d['defm'] = m
    json.dump(d, open(path, 'w'))
print({k: len(v) for k, v in m.items()})
