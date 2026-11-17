# -*- coding: utf-8 -*-
# Residential is RT10 only: slide 4 headline on RT10 (prepaid included, as on slide 3); bands and parish stay on RT10 postpaid (billed monthly).
d = open('_deck_oct.py', encoding='utf-8').read()
def rep(s, a, b):
    assert s.count(a) == 1, a[:70]; return s.replace(a, b)
d = rep(d, "_res = _act[_act.consumption_bucket != 'Prepaid']\nRES_OCT = (_res[(_res.year == 2026) & (_res.month == 10)].g.sum() / _res[(_res.year == 2025) & (_res.month == 10)].g.sum() - 1) * 100\nRES_YTD = (_res[(_res.year == 2026) & (_res.month <= 10)].g.sum() / _res[(_res.year == 2025) & (_res.month <= 10)].g.sum() - 1) * 100",
        "RES_OCT = (_A['2026-10']['RT10'] / _A['2025-10']['RT10'] - 1) * 100\nRES_YTD = (sum(_A['2026-%02d' % m]['RT10'] for m in range(1, 11)) / sum(_A['2025-%02d' % m]['RT10'] for m in range(1, 11)) - 1) * 100")
d = rep(d, "settext(s4, 16, 'OCTOBER RESIDENTIAL SALES')", "settext(s4, 16, 'OCTOBER RESIDENTIAL (RT10) SALES')")
d = rep(d, "settext(s4, 37, f'{MINUS}{abs(RES_YTD):.1f}%')", "settext(s4, 37, f'{MINUS}{abs(RES_YTD):.1f}%'); settext(s4, 33, 'YTD RESIDENTIAL (RT10) SALES')")
d = rep(d, "settext(s4, 123, 'Billed-monthly residential demand: Jan\\u2013Oct 2026 vs Jan\\u2013Oct 2025')", "settext(s4, 123, 'RT10 billed-monthly (postpaid) demand: Jan\\u2013Oct 2026 vs Jan\\u2013Oct 2025')")
d = rep(d, "settext(s4, 77, 'RT10 October consumption by monthly-usage band (GWh)')", "settext(s4, 77, 'RT10 postpaid October consumption by monthly-usage band (GWh)')")
d = d.replace("October residential consumption increased {RES_OCT:.1f}% YoY,", "October residential (RT10) consumption increased {RES_OCT:.1f}% YoY,")
d = d.replace("sales slides updated v5.pptx'", "sales slides updated v6.pptx'")
open('_deck_oct.py', 'w', encoding='utf-8').write(d)
w = open('_slide4_workbook.py', encoding='utf-8').read()
# monthly sheet: RT10 only, prepaid included
i = w.index("# ---------------- monthly residential ----------------"); j = w.index("# ---------------- bands ----------------")
NEW = r"""# ---------------- monthly residential ----------------
w = wb.active; w.title = 'Residential monthly'
w['A1'] = 'Residential (RT10) billed sales by month, GWh'; w['A1'].font = Font(bold=True, size=13)
w['A2'] = 'Source: jps_actuals, rate class RT10, every bucket including prepaid. Residential means RT10 only; this ties to Rate 10 on the sales slide and the earnings sheet.'
head(w, 4, ['Month', 'RT10 2025', 'RT10 2026', 'Change GWh', 'Change %', 'of which prepaid 2025', 'of which prepaid 2026'])
r10 = act[act.rate_class == 'RT10']
def m(y, mo, prepaid=None):
    x = r10[(r10.year == y) & (r10.month == mo)]
    if prepaid is True: x = x[x.consumption_bucket == 'Prepaid']
    return round(float(x.g.sum()), 4)
for i, mo in enumerate(MON, 1):
    r = 4 + i
    for j, v in enumerate([mo, m(2025, i), m(2026, i), f'=C{r}-B{r}', f'=D{r}/B{r}', m(2025, i, True), m(2026, i, True)], 1): w.cell(r, j, v)
    for c in (2, 3, 4, 6, 7): w.cell(r, c).number_format = '#,##0.00;[Red]-#,##0.00'
    w.cell(r, 5).number_format = '0.0%;[Red]-0.0%'
for row, lab, (a, b) in ((15, 'January to September', (5, 13)), (16, 'January to October (YTD)', (5, 14)), (17, 'October', (14, 14))):
    w.cell(row, 1, lab).font = B
    for c in (2, 3, 6, 7): L = get_column_letter(c); w.cell(row, c, f'=SUM({L}{a}:{L}{b})').number_format = '#,##0.00'
    w.cell(row, 4, f'=C{row}-B{row}').number_format = '#,##0.00;[Red]-#,##0.00'; w.cell(row, 5, f'=D{row}/B{row}').number_format = '0.0%;[Red]-0.0%'
    for c in range(1, 8): w.cell(row, c).font = B
w['A19'] = 'Slide: October residential (RT10) sales versus October 2025 (cell E17). YTD residential (RT10) versus January to October 2025 (cell E16).'
w['A20'] = 'The bands and the parish chart on the slide use RT10 postpaid (billed monthly), so they exclude the prepaid columns shown here.'
w.column_dimensions['A'].width = 26
for c in 'BCDEFG': w.column_dimensions[c].width = 15
"""
w = w[:i] + NEW + w[j:]
w = w.replace("""\"='Residential monthly'!I17\"""", """\"='Residential monthly'!E17\"""").replace("""\"='Residential monthly'!I16\"""", """\"='Residential monthly'!E16\"""")
w = w.replace("'Residential monthly, I17'", "'Residential monthly, E17'").replace("'Residential monthly, I16'", "'Residential monthly, E16'")
w = w.replace("('October residential sales, versus October 2025'", "('October residential (RT10) sales, versus October 2025'").replace("'RT10 plus RT20 residential, prepaid excluded, October 2026 against October 2025'", "'RT10 all buckets including prepaid, October 2026 against October 2025'").replace("'The same basis, January to October both years'", "'The same basis, January to October both years'")
i = w.index("for i, t in enumerate(['Three things to know about the basis.'"); j = w.index("w.column_dimensions['A'].width = 54")
w = w[:i] + """for i, t in enumerate(['Definition: residential is RT10 only.',
                       '1. The headline is RT10 including prepaid, so it ties to Rate 10 on the sales slide and to the earnings sheet.',
                       '2. The bands and the parish chart are RT10 postpaid (billed monthly), the basis of the September slide. Bands leave out the negative bucket (credits and net exporters), which reproduces the September bands to within 0.2 GWh; the parish chart reproduces September exactly.',
                       '3. RT20 is SME on the sales slide and is not part of residential here, including the RT20 customers tagged Residential in the platform (about 20 GWh a month).',
                       '4. The parish table does not yet carry the October credits, EV44 and PR rows loaded into the RT10 buckets, so RT10 postpaid in the bands is a little above the parish table total for October.']):
    w.cell(n + i, 1, t).font = B if i == 0 else Font()
""" + w[j:]
w = w.replace("Residential_Build_v2.xlsx'", "Residential_Build_v3.xlsx'")
open('_slide4_workbook.py', 'w', encoding='utf-8').write(w); print('patched')
