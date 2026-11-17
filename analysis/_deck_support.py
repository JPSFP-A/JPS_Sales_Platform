# -*- coding: utf-8 -*-
# One workbook that supports every number on slides 1, 3 and 4 of the October 2026 corporate performance deck (v6).
import io, json, shutil, requests, truststore, pandas as pd
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from pptx import Presentation
truststore.inject_into_ssl()
HERE = r'C:\Projects\Sales_Platform\analysis'; D = HERE + r'\_deliverables_Nov2026'
SRC = D + r'\JPS_Oct2026_Slide4_Residential_Build_v3.xlsx'; OUT = D + r'\JPS_Oct2026_Deck_Support.xlsx'
DECK = D + r'\October 2026 Corporate Performance Report - sales slides updated v6.pptx'
env = {}
for l in io.open(HERE + r'\.env', encoding='utf-8'):
    if '=' in l and not l.startswith('#'): k, v = l.strip().split('=', 1); env[k] = v.strip('"')
H = {'apikey': env['SUPABASE_SERVICE_ROLE_KEY'], 'Authorization': 'Bearer ' + env['SUPABASE_SERVICE_ROLE_KEY']}
A = json.load(open(HERE + r'\_fy27_actuals.json'))
bud = {(x['rate_class'], x['month']): x['kwh_budget'] / 1e6 for x in requests.get(env['SUPABASE_URL'] + '/rest/v1/jps_budget_class_month', headers=H, params={'select': 'rate_class,month,kwh_budget', 'year': 'eq.2026'}, timeout=60).json()}
SHEET = {'RT10': 108869.1, 'RT20': 60864.9, 'RT40': 70661.5, 'RT50': 30886.1, 'RT60-ST': 3416.0, 'RT70': 19423.6}
CL = [('Rate 10', 'RT10'), ('Rate 20', 'RT20'), ('Rate 40', 'RT40'), ('Rate 50', 'RT50'), ('Rate 60', 'RT60-ST'), ('Rate 70', 'RT70')]
act = lambda y, ms, c: sum(A['%d-%02d' % (y, m)][c] for m in ms)
hf = Font(bold=True, color='FFFFFF'); fill = PatternFill('solid', fgColor='062552'); B = Font(bold=True)
def head(ws, r, vals):
    for i, v in enumerate(vals, 1):
        c = ws.cell(r, i, v); c.font = hf; c.fill = fill; c.alignment = Alignment(wrap_text=True, vertical='center')
wb = openpyxl.load_workbook(SRC)
wb['Slide numbers'].title = 'Slide 4 numbers'
# ---------------- class data ----------------
w = wb.create_sheet('Class data', 0)
w['A1'] = 'Billed sales by rate class, GWh (platform, prepaid and EV44 included)'; w['A1'].font = Font(bold=True, size=13)
w['A2'] = 'Actuals: jps_actuals through the class monthly aggregate. Budget: jps_budget_class_month. Earnings sheet: ESHEET 10-26, row 10 (MWh, shown in GWh).'
head(w, 4, ['Rate class', 'Oct 2026 actual', 'Oct 2026 budget', 'Oct 2025', 'YTD Oct 2026 actual', 'YTD Oct 2026 budget', 'YTD Oct 2025', 'YTD Sep 2026 actual', 'YTD Sep 2026 budget', 'Earnings sheet Oct 2026', 'Platform less sheet'])
for i, (lab, k) in enumerate(CL):
    r = 5 + i
    vals = [lab, round(A['2026-10'][k], 4), round(bud[(k, 10)], 4), round(A['2025-10'][k], 4), round(act(2026, range(1, 11), k), 4), round(sum(bud[(k, m)] for m in range(1, 11)), 4), round(act(2025, range(1, 11), k), 4),
            round(act(2026, range(1, 10), k), 4), round(sum(bud[(k, m)] for m in range(1, 10)), 4), round(SHEET[k] / 1000, 4), f'=B{r}-J{r}']
    for j, v in enumerate(vals, 1): w.cell(r, j, v)
for r, lab, a, b in ((11, 'Total Commercial (Rates 40 to 70)', 7, 10), (12, 'Total (all rates)', 5, 10)):
    w.cell(r, 1, lab).font = B
    for c in range(2, 12):
        L = get_column_letter(c); f = f'=SUM({L}{a}:{L}{b})' if r == 11 else f'={L}5+{L}6+{L}11'
        w.cell(r, c, f).font = B
for r in range(5, 13):
    for c in range(2, 12): w.cell(r, c).number_format = '#,##0.000;[Red]-#,##0.000'
w.column_dimensions['A'].width = 32
for c in range(2, 12): w.column_dimensions[get_column_letter(c)].width = 14
# ---------------- hotels ----------------
m_ = json.load(open(HERE + r'\_cust\pull_oct.json')); ac = pd.DataFrame(m_['act'])[['year', 'month', 'jps_ac', 'kwh']]; ac = ac[ac.jps_ac.astype(str).str.len() > 0].copy(); ac['kwh'] = ac.kwh.astype(float)
o = pd.read_pickle(HERE + r'\_cust\oct26_rows.pkl'); o = o[o.jps_ac.fillna('').astype(str).str.len() > 0][['year', 'month', 'jps_ac', 'kwh']]
ac = pd.concat([ac[~((ac.year == 2026) & (ac.month == 10))], o]); KA = pd.read_pickle(HERE + r'\_cust\kam_fy27_accounts.pkl'); hot = set(KA.index[KA.hotel == True])
h = ac[ac.jps_ac.isin(hot)].copy(); h['g'] = h.kwh / 1e6
w = wb.create_sheet('Hotels')
w['A1'] = 'Hotel consumption, all rate classes, GWh'; w['A1'].font = Font(bold=True, size=13)
w['A2'] = f'Source: account rows in jps_actuals for the {len(hot)} accounts flagged as hotels or motels (casino hotels excluded) in the account forecast file. Bills are by account, so RT40, RT50 and RT70 hotels are all in.'
head(w, 4, ['Month', '2025', '2026', 'Change GWh', 'Change %'])
MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct']
for i, mo in enumerate(MON, 1):
    r = 4 + i; a25 = round(float(h[(h.year == 2025) & (h.month == i)].g.sum()), 4); a26 = round(float(h[(h.year == 2026) & (h.month == i)].g.sum()), 4)
    for j, v in enumerate([mo, a25, a26, f'=C{r}-B{r}', f'=D{r}/B{r}'], 1): w.cell(r, j, v)
    for c in (2, 3, 4): w.cell(r, c).number_format = '#,##0.00;[Red]-#,##0.00'
    w.cell(r, 5).number_format = '0.0%;[Red]-0.0%'
for r, lab, a, b in ((16, 'October', 14, 14), (17, 'January to October (YTD)', 5, 14), (18, 'September', 13, 13), (19, 'January to September', 5, 13)):
    w.cell(r, 1, lab).font = B
    for c in (2, 3): L = get_column_letter(c); w.cell(r, c, f'=SUM({L}{a}:{L}{b})').number_format = '#,##0.00'
    w.cell(r, 4, f'=C{r}-B{r}').number_format = '#,##0.00;[Red]-#,##0.00'; w.cell(r, 5, f'=D{r}/B{r}').number_format = '0.0%;[Red]-0.0%'
    for c in range(1, 6): w.cell(r, c).font = B
w['A21'] = 'Slide 3: hotel consumption 19% below prior year in October (E16) and approximately 25% YTD (E17 is -24.6%; the September slide wording is kept).'
w.column_dimensions['A'].width = 28
for c in 'BCDE': w.column_dimensions[c].width = 14
# ---------------- account items ----------------
w = wb.create_sheet('Account items')
w['A1'] = 'Account items quoted in the slide 3 narrative'; w['A1'].font = Font(bold=True, size=13)
w['A2'] = 'Source: the October and September billing extracts (Oct 26.csv, Sep 26.csv), one row per account.'
head(w, 4, ['Account', 'Month', 'Gross kWh', 'Consumption adjustment kWh', 'Net kWh', 'What it supports'])
rows = [('Alcoa Mins Of Ja Ltd (Jamalco), 100185-607213, RT76', 'Sep 2026', 615886.86, 0, '=C5+D5', 'September grid billing before the October credit'),
        ('Alcoa Mins Of Ja Ltd (Jamalco), 100185-607213, RT76', 'Oct 2026', 2265188.15, -2005781.6, '=C6+D6', 'Slide 3: Jamalco billed 0.3 GWh net after a 2.0 GWh billing credit'),
        ('Caribbean Maritime University, 809539-657061, RT40', 'Oct 2026', 0, -96235.2, '=C7+D7', 'Slide 3: RT40 included a 0.1 GWh credit adjustment (96 MWh)')]
for i, row in enumerate(rows):
    for j, v in enumerate(row, 1):
        c = w.cell(5 + i, j, v)
        if j in (3, 4, 5): c.number_format = '#,##0;[Red]-#,##0'
w.column_dimensions['A'].width = 56; w.column_dimensions['B'].width = 10; w.column_dimensions['F'].width = 70
for c in 'CDE': w.column_dimensions[c].width = 18
# ---------------- slide texts from the deck ----------------
p = Presentation(DECK); S = {i + 1: p.slides[i] for i in range(len(p.slides))}
def t(s, sid): return next(x for x in S[s].shapes if x.shape_id == sid).text_frame.text.replace('\n', ' ')
# ---------------- slide 3 ----------------
w = wb.create_sheet('Slide 3 numbers', 1)
w['A1'] = 'Slide 3, Sales Performance October 2026: every number and how it is built'; w['A1'].font = Font(bold=True, size=13)
head(w, 3, ['Item', 'Shown on the slide', 'Value (GWh unless stated)', 'How it is built', 'Where'])
C = "'Class data'!"
items = [
 ('Full month billed sales', t(3, 24), f'={C}B12', 'Sum of the six rate classes, October 2026', 'Class data B12'),
 ('  versus budget', t(3, 26), f'={C}B12-{C}C12', 'Actual less budget', 'Class data B12, C12'),
 ('  versus budget, %', t(3, 28), f'={C}B12/{C}C12-1', 'Variance over budget', 'Class data'),
 ('  versus October 2025', t(3, 30), f'={C}B12-{C}D12', 'Actual less October 2025', 'Class data B12, D12'),
 ('  versus October 2025, %', t(3, 32), f'={C}B12/{C}D12-1', 'Variance over October 2025', 'Class data'),
 ('Commercial sales (Rates 40 to 70)', t(3, 38), f'={C}B11', 'Rates 40, 50, 60 and 70', 'Class data B11'),
 ('  versus budget', t(3, 40), f'={C}B11-{C}C11', 'Actual less budget', 'Class data'),
 ('  versus budget, %', t(3, 42), f'={C}B11/{C}C11-1', '', 'Class data'),
 ('  versus October 2025', t(3, 44), f'={C}B11-{C}D11', '', 'Class data'),
 ('  versus October 2025, %', t(3, 46), f'={C}B11/{C}D11-1', '', 'Class data'),
 ('YTD sales (January to October)', t(3, 52), f'={C}E12', 'Sum of January to October actuals', 'Class data E12'),
 ('  versus budget', t(3, 54), f'={C}E12-{C}F12', '', 'Class data'),
 ('  versus budget, %', t(3, 56), f'={C}E12/{C}F12-1', '', 'Class data'),
 ('  versus January to October 2025', t(3, 58), f'={C}E12-{C}G12', '', 'Class data'),
 ('  versus January to October 2025, %', t(3, 60), f'={C}E12/{C}G12-1', '', 'Class data'),
 ('Bridge: 2026 budget', '292.70', f'={C}C12', 'October budget', 'Class data C12'),
 ('Bridge: Residential', '5.86', f'={C}B5-{C}C5', 'Rate 10 actual less budget', 'Class data row 5'),
 ('Bridge: SME', '5.27', f'={C}B6-{C}C6', 'Rate 20 actual less budget', 'Class data row 6'),
 ('Bridge: Commercial', '-9.72', f'={C}B11-{C}C11', 'Rates 40 to 70 actual less budget', 'Class data row 11'),
 ('Bridge: 2026 actual', '294.12', f'={C}B12', 'Budget plus the three steps', 'Class data B12'),
 ('Rate-class variance: RT10', '5.86', f'={C}B5-{C}C5', 'Actual less budget', 'Class data'),
 ('Rate-class variance: RT20', '5.27', f'={C}B6-{C}C6', '', 'Class data'),
 ('Rate-class variance: RT40', '-2.89', f'={C}B7-{C}C7', '', 'Class data'),
 ('Rate-class variance: RT50', '-2.88', f'={C}B8-{C}C8', '', 'Class data'),
 ('Rate-class variance: RT60', '0.20', f'={C}B9-{C}C9', '', 'Class data'),
 ('Rate-class variance: RT70', '-4.15', f'={C}B10-{C}C10', '', 'Class data'),
 ('Narrative: residential and SME above budget', '+11.1', f'=({C}B5-{C}C5)+({C}B6-{C}C6)', 'Rate 10 plus Rate 20 variance', 'Class data'),
 ('Narrative: RT70 adverse MTD', '-4.1', f'={C}B10-{C}C10', '', 'Class data'),
 ('Narrative: Jamalco net billed after credit', '0.3', "='Account items'!E6/1000000", 'Gross 2.265 less 2.006 credit', 'Account items'),
 ('Narrative: Jamalco billing credit', '2.0', "=-'Account items'!D6/1000000", '', 'Account items'),
 ('Narrative: RT40 adverse MTD', '-2.9', f'={C}B7-{C}C7', '', 'Class data'),
 ('Narrative: RT50 adverse MTD', '-2.9', f'={C}B8-{C}C8', '', 'Class data'),
 ('Narrative: RT50 to budget, %', '-8.5%', f'=({C}B8-{C}C8)/{C}C8', 'Variance over budget', 'Class data'),
 ('Narrative: hotel consumption versus prior year, October', '19% below', "=Hotels!E16", 'Hotel accounts, October 2026 against October 2025', 'Hotels E16'),
 ('Narrative: RT40 credit at Caribbean Maritime University', '0.1', "=-'Account items'!D7/1000000", '96 MWh', 'Account items'),
 ('Highlights: RT70 YTD favorable', '+17.0', f'={C}E10-{C}F10', 'YTD actual less YTD budget', 'Class data'),
 ('Highlights: RT70 YTD favorable in September', '+21.2', f'={C}H10-{C}I10', 'January to September actual less budget', 'Class data'),
 ('Highlights: RT40 YTD adverse', '-18.0', f'={C}E7-{C}F7', '', 'Class data'),
 ('Highlights: RT50 YTD adverse', '-17.4', f'={C}E8-{C}F8', '', 'Class data'),
 ('Highlights: hotel consumption YTD versus prior year', 'approximately 25%', '=Hotels!E17', 'Hotel accounts, January to October', 'Hotels E17'),
]
for i, (a, b, f, hw, wh) in enumerate(items):
    r = 4 + i; w.cell(r, 1, a); w.cell(r, 2, b); c = w.cell(r, 3, f); w.cell(r, 4, hw); w.cell(r, 5, wh)
    c.number_format = '0.0%;[Red]-0.0%' if (('%' in a) or ('hotel consumption' in a.lower())) else '#,##0.00;[Red]-#,##0.00'
w.column_dimensions['A'].width = 52; w.column_dimensions['B'].width = 38; w.column_dimensions['C'].width = 18; w.column_dimensions['D'].width = 46; w.column_dimensions['E'].width = 22
# ---------------- slide 1 ----------------
w = wb.create_sheet('Slide 1 numbers', 2)
w['A1'] = 'Slide 1, Executive Summary: the two sales paragraphs'; w['A1'].font = Font(bold=True, size=13)
w['A2'] = 'The non-fuel revenue, EBITDA and net income paragraphs on slide 1 were not changed and are still the September figures.'
head(w, 4, ['Number in the paragraph', 'Value', 'How it is built', 'Where'])
s1 = [('October billed sales (GWh)', f'={C}B12', 'Total October 2026', 'Class data B12'), ('  favorable to budget (GWh)', f'={C}B12-{C}C12', 'Actual less budget', 'Class data'), ('  favorable to budget (%)', f'={C}B12/{C}C12-1', '', 'Class data'),
      ('  above prior year (GWh)', f'={C}B12-{C}D12', 'Actual less October 2025', 'Class data'), ('  above prior year (%)', f'={C}B12/{C}D12-1', '', 'Class data'),
      ('YTD sales (GWh)', f'={C}E12', 'January to October', 'Class data E12'), ('  favorable to budget (GWh)', f'={C}E12-{C}F12', '', 'Class data'), ('  favorable to budget (%)', f'={C}E12/{C}F12-1', '', 'Class data'),
      ('  below prior year (GWh)', f'={C}G12-{C}E12', 'YTD 2025 less YTD 2026', 'Class data'), ('  below prior year (%)', f'=1-{C}E12/{C}G12', '', 'Class data')]
for i, (a, f, hw, wh) in enumerate(s1):
    r = 5 + i; w.cell(r, 1, a); c = w.cell(r, 2, f); w.cell(r, 3, hw); w.cell(r, 4, wh); c.number_format = '0.0%' if '%' in a else '#,##0.00'
w.column_dimensions['A'].width = 40; w.column_dimensions['B'].width = 16; w.column_dimensions['C'].width = 34; w.column_dimensions['D'].width = 20
w['A17'] = 'Text of the paragraphs as they appear on the slide:'; w['A17'].font = B
w['A18'] = t(1, 4)[:1300]; w['A18'].alignment = Alignment(wrap_text=True, vertical='top'); w.merge_cells('A18:D24')
# ---------------- notes / order ----------------
n = wb.create_sheet('Read me', 0)
n['A1'] = 'October 2026 corporate performance deck: support for the sales slides (slides 1, 3 and 4)'; n['A1'].font = Font(bold=True, size=14)
for i, tx in enumerate(['Every number on slides 3 and 4 and the two sales paragraphs on slide 1 is traced to a cell in this workbook.',
                        'Class data: billed sales by rate class, October and YTD, with the earnings sheet as the check. Platform and earnings sheet agree in every class.',
                        'Slide 3 numbers and Slide 1 numbers: formulas over Class data, with the text as shown on the slide beside each value.',
                        'Slide 4 numbers, Residential monthly, RT10 bands October and Parish YTD: the residential slide. Residential means RT10 only.',
                        'Hotels and Account items: the hotel percentages and the Jamalco and Caribbean Maritime University items quoted in the slide 3 text.',
                        'Basis: platform actuals (jps_actuals), the platform budget table, the earnings sheet ESHEET 10-26 as the check. Slides 2, 5 and 6 are not covered: they are still the September financials.']):
    n.cell(3 + i, 1, tx)
n.column_dimensions['A'].width = 150
wb.save(OUT); print('saved', OUT)
