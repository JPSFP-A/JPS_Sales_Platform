# -*- coding: utf-8 -*-
# How the numbers on the October "Residential Demand & Recovery" slide are built, from the platform tables.
import io, requests, truststore, pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
truststore.inject_into_ssl()
HERE = r'C:\Projects\Sales_Platform\analysis'
env = {}
for l in io.open(HERE + r'\.env', encoding='utf-8'):
    if '=' in l and not l.startswith('#'): k, v = l.strip().split('=', 1); env[k] = v.strip('"')
H = {'apikey': env['SUPABASE_SERVICE_ROLE_KEY'], 'Authorization': 'Bearer ' + env['SUPABASE_SERVICE_ROLE_KEY']}
def get(t, p):
    rows = []; off = 0
    while True:
        r = requests.get(env['SUPABASE_URL'] + '/rest/v1/' + t, headers={**H, 'Range-Unit': 'items', 'Range': '%d-%d' % (off, off + 999)}, params=p, timeout=120); r.raise_for_status(); d = r.json(); rows += d
        if len(d) < 1000: break
        off += 1000
    return pd.DataFrame(rows)
act = get('jps_actuals', {'rate_class': 'in.(RT10,RT20)', 'segment': 'eq.Residential', 'year': 'gte.2025', 'select': 'year,month,rate_class,consumption_bucket,kwh'}); act['g'] = act.kwh / 1e6
par = get('jps_res_parish', {'select': 'year,month,parish,segment,kwh', 'year': 'gte.2025', 'segment': 'eq.Postpaid'}); par['g'] = par.kwh / 1e6
MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct']
hf = Font(bold=True, color='FFFFFF'); fill = PatternFill('solid', fgColor='062552'); B = Font(bold=True)
def head(ws, r, vals):
    for i, v in enumerate(vals, 1):
        c = ws.cell(r, i, v); c.font = hf; c.fill = fill; c.alignment = Alignment(wrap_text=True, vertical='center')
wb = Workbook()
# ---------------- monthly residential ----------------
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
# ---------------- bands ----------------
w = wb.create_sheet('RT10 bands October')
w['A1'] = 'RT10 consumption by monthly-usage band, October, GWh'; w['A1'].font = Font(bold=True, size=13)
w['A2'] = 'Source: jps_actuals, RT10 bucket rows for October. Below 350 kWh is the under-150, 150 to 350 and zero buckets; 350+ is the four upper buckets. The negative bucket (credits and net exporters) and prepaid are left out, as on the September slide.'
head(w, 4, ['Bucket', 'Group on slide', 'October 2025', 'October 2026'])
order = [('<150', 'Below 350 kWh'), ('150>350', 'Below 350 kWh'), ('Zero', 'Below 350 kWh'), ('350>550', '350+ kWh'), ('550>750', '350+ kWh'), ('750>950', '350+ kWh'), ('over 950', '350+ kWh'), ('<Zero', 'Excluded: negative bucket'), ('Prepaid', 'Excluded: prepaid')]
rt10 = act[(act.rate_class == 'RT10') & (act.month == 10)]
for i, (b, g) in enumerate(order):
    r = 5 + i; w.cell(r, 1, b); w.cell(r, 2, g)
    for j, y in ((3, 2025), (4, 2026)): c = w.cell(r, j, round(float(rt10[(rt10.year == y) & (rt10.consumption_bucket == b)].g.sum()), 4)); c.number_format = '#,##0.000;[Red]-#,##0.000'
r0 = 5 + len(order) + 1
for k, (lab, grp) in enumerate((('Below 350 kWh', 'Below 350 kWh'), ('350+ kWh', '350+ kWh'))):
    r = r0 + k; w.cell(r, 1, lab).font = B
    for j in (3, 4): L = get_column_letter(j); c = w.cell(r, j, f'=SUMIF($B$5:$B${4 + len(order)},"{grp}",{L}$5:{L}${4 + len(order)})'); c.number_format = '#,##0.00'; c.font = B
head(w, r0 + 3, ['', 'Change GWh', 'Change %'])
for k, lab in enumerate(('Below 350 kWh', '350+ kWh')):
    r = r0 + 4 + k; src = r0 + k; w.cell(r, 1, lab).font = B; w.cell(r, 2, f'=D{src}-C{src}').number_format = '#,##0.00;[Red]-#,##0.00'; w.cell(r, 3, f'=D{src}/C{src}-1').number_format = '0.0%;[Red]-0.0%'
w.cell(r0 + 7, 1, 'Slide: below 350 kWh 70.0 to 69.1 GWh (-0.9 GWh, -1.3%); 350+ kWh 33.6 to 37.5 GWh (+4.0 GWh, +11.8%).')
w.column_dimensions['A'].width = 18; w.column_dimensions['B'].width = 28
for c in 'CD': w.column_dimensions[c].width = 16
# ---------------- parish ----------------
w = wb.create_sheet('Parish YTD')
w['A1'] = 'Postpaid residential demand by parish, January to October, GWh'; w['A1'].font = Font(bold=True, size=13)
w['A2'] = 'Source: jps_res_parish, segment Postpaid (billed monthly, prepaid excluded). The eight parishes on the slide are marked; the rest are shown for completeness.'
head(w, 4, ['Parish', 'Jan-Oct 2025', 'Jan-Oct 2026', 'Change GWh', 'Change %', 'On slide'])
SLIDE = ['Westmoreland', 'St. Elizabeth', 'Hanover', 'Trelawny', 'St. James', 'Manchester', 'St. Catherine', 'St. Thomas']
x = par[par.month <= 10].groupby(['parish', 'year']).g.sum().unstack().fillna(0)
x = x.reindex(sorted(x.index, key=lambda p: (0 if p in SLIDE else 1, SLIDE.index(p) if p in SLIDE else 0, p)))
for i, (pg, row) in enumerate(x.iterrows()):
    r = 5 + i; w.cell(r, 1, pg); w.cell(r, 2, round(float(row[2025]), 4)); w.cell(r, 3, round(float(row[2026]), 4)); w.cell(r, 4, f'=C{r}-B{r}'); w.cell(r, 5, f'=IF(B{r}=0,"",D{r}/B{r})'); w.cell(r, 6, 'Yes' if pg in SLIDE else '')
    for c in (2, 3, 4): w.cell(r, c).number_format = '#,##0.00;[Red]-#,##0.00'
    w.cell(r, 5).number_format = '0.0%;[Red]-0.0%'
rt = 5 + len(x); w.cell(rt, 1, 'Total').font = B
for c in (2, 3, 4): L = get_column_letter(c); w.cell(rt, c, f'=SUM({L}5:{L}{rt - 1})').number_format = '#,##0.00;[Red]-#,##0.00'; w.cell(rt, c).font = B
w.cell(rt, 5, f'=D{rt}/B{rt}').number_format = '0.0%;[Red]-0.0%'
w.column_dimensions['A'].width = 18
for c in 'BCDEF': w.column_dimensions[c].width = 14
# ---------------- summary ----------------
w = wb.create_sheet('Slide numbers', 0)
w['A1'] = 'October 2026 slide "Residential Demand & Recovery": where each number comes from'; w['A1'].font = Font(bold=True, size=13)
head(w, 3, ['On the slide', 'Value', 'How it is built', 'Where'])
rows = [('October residential (RT10) sales, versus October 2025', "='Residential monthly'!E17", 'RT10 all buckets including prepaid, October 2026 against October 2025', 'Residential monthly, E17', '0.0%'),
        ('YTD residential sales, versus January to October 2025', "='Residential monthly'!E16", 'The same basis, January to October both years', 'Residential monthly, E16', '0.0%'),
        ('RT10 higher-usage bands (350+ kWh), October volume YoY', "='RT10 bands October'!C%d" % (r0 + 5), 'RT10 buckets above 350 kWh, October 2026 against October 2025', 'RT10 bands October', '0.0%'),
        ('Below 350 kWh, October GWh 2026', "='RT10 bands October'!D%d" % r0, 'Under-150, 150 to 350 and zero buckets', 'RT10 bands October', '#,##0.0'),
        ('Below 350 kWh, October GWh 2025', "='RT10 bands October'!C%d" % r0, 'Same buckets, last year', 'RT10 bands October', '#,##0.0'),
        ('350+ kWh, October GWh 2026', "='RT10 bands October'!D%d" % (r0 + 1), 'Four upper buckets', 'RT10 bands October', '#,##0.0'),
        ('350+ kWh, October GWh 2025', "='RT10 bands October'!C%d" % (r0 + 1), 'Same buckets, last year', 'RT10 bands October', '#,##0.0'),
        ('Westmoreland YTD', "='Parish YTD'!E5", 'Postpaid residential, January to October 2026 against 2025', 'Parish YTD, row 5', '0.0%'),
        ('St. Elizabeth YTD', "='Parish YTD'!E6", 'Same', 'Parish YTD, row 6', '0.0%'), ('Hanover YTD', "='Parish YTD'!E7", 'Same', 'Parish YTD, row 7', '0.0%'), ('Trelawny YTD', "='Parish YTD'!E8", 'Same', 'Parish YTD, row 8', '0.0%'),
        ('St. James YTD', "='Parish YTD'!E9", 'Same', 'Parish YTD, row 9', '0.0%'), ('Manchester YTD', "='Parish YTD'!E10", 'Same', 'Parish YTD, row 10', '0.0%'), ('St. Catherine YTD', "='Parish YTD'!E11", 'Same', 'Parish YTD, row 11', '0.0%'), ('St. Thomas YTD', "='Parish YTD'!E12", 'Same', 'Parish YTD, row 12', '0.0%')]
for i, (a, f, hw, wh, fmt) in enumerate(rows):
    r = 4 + i; w.cell(r, 1, a); c = w.cell(r, 2, f); c.number_format = fmt; w.cell(r, 3, hw); w.cell(r, 4, wh)
n = 4 + len(rows) + 1
for i, t in enumerate(['Definition: residential is RT10 only.',
                       '1. The headline is RT10 including prepaid, so it ties to Rate 10 on the sales slide and to the earnings sheet.',
                       '2. The bands and the parish chart are RT10 postpaid (billed monthly), the basis of the September slide. Bands leave out the negative bucket (credits and net exporters), which reproduces the September bands to within 0.2 GWh; the parish chart reproduces September exactly.',
                       '3. RT20 is SME on the sales slide and is not part of residential here, including the RT20 customers tagged Residential in the platform (about 20 GWh a month).',
                       '4. The parish table does not yet carry the October credits, EV44 and PR rows loaded into the RT10 buckets, so RT10 postpaid in the bands is a little above the parish table total for October.']):
    w.cell(n + i, 1, t).font = B if i == 0 else Font()
w.column_dimensions['A'].width = 54; w.column_dimensions['B'].width = 12; w.column_dimensions['C'].width = 70; w.column_dimensions['D'].width = 26
wb.save(HERE + r'\_deliverables_Nov2026\JPS_Oct2026_Slide4_Residential_Build_v3.xlsx'); print('saved')
