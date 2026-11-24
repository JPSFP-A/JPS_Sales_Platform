def rep(s, a, b, n=1):
    assert a in s, a[:90]; return s.replace(a, b, n)
t = open('slides2.js', encoding='utf-8').read()
a = "RT50 excluding it is ${f1(D.fy_cls.RT50.y26 - D.carib_fc.fy27 / 1e6 * 0 - (D.carib_fc.ytd26 + D.carib_fc.nov26 + D.carib_fc.dec26) / 1e6)} to ${f1(D.fy_cls.RT50.y27 - D.carib_fc.fy27 / 1e6)} GWh."
assert a in t
t = t.replace(a, "RT50 excluding it is ' + f1(D.fy_cls.RT50.y26 - (D.carib_fc.ytd26 + D.carib_fc.nov26 + D.carib_fc.dec26) / 1e6) + ' to ' + f1(D.fy_cls.RT50.y27 - D.carib_fc.fy27 / 1e6) + ' GWh.")
i = t.index("'Basis: platform actuals to October 2026"); j = t.index("');", i) + 1
t = t[:i] + "'Basis: platform actuals to September 2026, with 2024 and 2025 for comparison. FY2026 outlook 3,284.5 GWh and FY2027 from the November 2026 forecast run and driver report. News items are search summaries, to be opened before quoting outside the company.'" + t[j:]
t = t.replace("'MBJ 5 GWh at customer level'", "'about 6 GWh'")
open('slides2.js', 'w', encoding='utf-8').write(t)
print('ok')
