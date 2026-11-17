# -*- coding: utf-8 -*-
# October 2026 Corporate Performance Report: the sales slides (1 sales paragraphs, 3 and 4) updated to the platform numbers.
import copy, json, shutil
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_TICK_LABEL_POSITION, XL_TICK_MARK
from pptx.dml.color import RGBColor
from pptx.util import Pt, Emu
from lxml import etree
HERE = r'C:\Projects\Sales_Platform\analysis\_deck'
SRC = HERE + r'\orig.pptx'; OUT = r'C:\Projects\Sales_Platform\analysis\_deliverables_Nov2026\October 2026 Corporate Performance Report - sales slides updated v6.pptx'
S4 = json.load(open(HERE + r'\_s4.json'))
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
RES_OCT = (_A['2026-10']['RT10'] / _A['2025-10']['RT10'] - 1) * 100
RES_YTD = (sum(_A['2026-%02d' % m]['RT10'] for m in range(1, 11)) / sum(_A['2025-%02d' % m]['RT10'] for m in range(1, 11)) - 1) * 100
_b = _act[(_act.rate_class == 'RT10') & (_act.month == 10) & _act.consumption_bucket.isin(['<150', '150>350', 'Zero', '350>550', '550>750', '750>950', 'over 950'])].copy()
_b['grp'] = _b.consumption_bucket.map(lambda x: 'lo' if x in ('<150', '150>350', 'Zero') else 'hi'); _bt = _b.groupby(['year', 'grp']).g.sum().unstack()
S4['bands'] = [float(_bt.loc[2025, 'lo']), float(_bt.loc[2026, 'lo']), float(_bt.loc[2025, 'hi']), float(_bt.loc[2026, 'hi'])]

# ---- October figures (GWh), platform basis; budget from jps_budget_class_month ----
VAR = {k: ACT[k] - BUD[k] for k in ACT}
tot_a, tot_b = sum(ACT.values()), sum(BUD.values())
MINUS = '\u2212'
def sg(x, d=1, plus=True): return (('+' if x >= 0 and plus else '') if round(x, d) >= 0 else MINUS) + f'{abs(x):,.{d}f}'
def pc(x, d=1): return sg(x, d) + '%'
p = Presentation(SRC)

def rgb(h): return RGBColor.from_string(h)
def inner_layout(chart):
    pa = chart._chartSpace.chart.plotArea; ns = 'http://schemas.openxmlformats.org/drawingml/2006/chart'
    for e in pa.findall('{%s}layout' % ns): pa.remove(e)
    lay = etree.fromstring('<c:layout xmlns:c="%s"><c:manualLayout><c:layoutTarget val="inner"/><c:xMode val="edge"/><c:yMode val="edge"/><c:x val="0"/><c:y val="0"/><c:w val="1"/><c:h val="1"/></c:manualLayout></c:layout>' % ns)
    pa.insert(0, lay)
def style_font(f, size, bold=False, color='17263B'):
    f.size = Pt(size); f.bold = bold; f.name = 'Arial'; f.color.rgb = rgb(color)
def replace_with_chart(slide, old_ids, gf_args):
    tree = slide.shapes._spTree; pos = None
    for sid in old_ids:
        el = shp(slide, sid)._element
        if pos is None: pos = list(tree).index(el)
        tree.remove(el)
    gf = slide.shapes.add_chart(*gf_args); tree.remove(gf._element); tree.insert(pos, gf._element); return gf.chart

def shp(s, sid): return next(x for x in s.shapes if x.shape_id == sid)
def settext(s, sid, text):
    par = shp(s, sid).text_frame.paragraphs[0]; r0 = par.runs[0]; r0.text = text
    for r in par.runs[1:]: r._r.getparent().remove(r._r)
def setpar(par, text, keep_first=False):
    runs = par.runs; i = 1 if keep_first else 0; runs[i].text = text
    for r in runs[i + 1:]: r._r.getparent().remove(r._r)
def restyle(dst, src):   # copy fill, outline and text colour of a reference badge
    d, s_ = dst._element, src._element
    sp_d, sp_s = d.spPr, s_.spPr
    for tag in ('a:solidFill', 'a:ln'):
        for e in sp_d.findall('{http://schemas.openxmlformats.org/drawingml/2006/main}' + tag[2:]): sp_d.remove(e)
        for e in sp_s.findall('{http://schemas.openxmlformats.org/drawingml/2006/main}' + tag[2:]): sp_d.append(copy.deepcopy(e))
    rs, rd = src.text_frame.paragraphs[0].runs[0]._r, dst.text_frame.paragraphs[0].runs[0]._r
    new = copy.deepcopy(rs.rPr); old = rd.rPr
    if old is not None: rd.remove(old)
    rd.insert(0, new)
# ================= slide 1 =================
s1 = p.slides[0]; par = shp(s1, 4).text_frame.paragraphs
setpar(par[0], f"October billed sales of {tot_a:,.1f} GWh was {tot_a - tot_b:,.1f} GWh ({(tot_a / tot_b - 1) * 100:.1f}%) favorable to budget and {tot_a - OCT25:,.1f} GWh ({(tot_a / OCT25 - 1) * 100:.1f}%) above prior year. Higher residential and SME consumption more than offset lower commercial volumes, primarily associated with Jamalco's transition to self-generation and continued recovery in hotel demand following Hurricane Melissa.", keep_first=True)
setpar(par[1], f"YTD sales of {YTD_A:,.1f} GWh remained +{YTD_A - YTD_B:,.1f} GWh (+{(YTD_A / YTD_B - 1) * 100:.1f}%) favorable to budget, although {YTD_25 - YTD_A:,.1f} GWh ({(1 - YTD_A / YTD_25) * 100:.1f}%) below prior year, primarily due to lower commercial demand and incomplete demand recovery across western parishes following Hurricane Melissa.")
# ================= slide 3 =================
s3 = p.slides[2]
settext(s3, 14, 'Sales Performance \u2013 October 2026')
settext(s3, 10, 'October sales above budget as residential and SME gains offset commercial shortfalls; YTD favorable.')
settext(s3, 12, 'Residential and SME volumes remained above budget, while industrial self-generation and slower hotel recovery kept commercial sales below budget.')
com_a = sum(ACT[k] for k in ('RT40', 'RT50', 'RT60', 'RT70')); com_b = sum(BUD[k] for k in ('RT40', 'RT50', 'RT60', 'RT70')); com_25 = COM25
red, green = shp(s3, 60), shp(s3, 56)
ORIG_RED = {28, 32, 42, 46, 60}   # badges that were red on the September slide
def badge(sid, val, text):
    settext(s3, sid, text)
    if (sid in ORIG_RED) and val >= 0: restyle(shp(s3, sid), green)
    elif (sid not in ORIG_RED) and val < 0: restyle(shp(s3, sid), red)
settext(s3, 24, f'{tot_a:,.1f} GWh'); settext(s3, 26, f'{sg(tot_a - tot_b)} GWh vs Budget'); badge(28, tot_a - tot_b, pc((tot_a / tot_b - 1) * 100))
settext(s3, 30, f'{sg(tot_a - OCT25)} GWh vs October 2025'); badge(32, tot_a - OCT25, pc((tot_a / OCT25 - 1) * 100))
settext(s3, 38, f'{com_a:,.1f} GWh'); settext(s3, 40, f'{sg(com_a - com_b)} GWh vs Budget'); badge(42, com_a - com_b, pc((com_a / com_b - 1) * 100))
settext(s3, 44, f'{sg(com_a - com_25)} GWh vs October 2025'); badge(46, com_a - com_25, pc((com_a / com_25 - 1) * 100))
ytd_a, ytd_b, ytd_25 = YTD_A, YTD_B, YTD_25
settext(s3, 52, f'{ytd_a:,.1f} GWh'); settext(s3, 54, f'{sg(ytd_a - ytd_b)} GWh vs Budget'); badge(56, ytd_a - ytd_b, pc((ytd_a / ytd_b - 1) * 100))
settext(s3, 58, f'{sg(ytd_a - ytd_25)} GWh vs Jan-Oct 2025'); badge(60, ytd_a - ytd_25, pc((ytd_a / ytd_25 - 1) * 100))
for sid, t in ((64, 'OCTOBER SALES BRIDGE'), (70, 'OCTOBER RATE-CLASS VARIANCE')): settext(s3, sid, t)
# narrative
nar = shp(s3, 78).text_frame.paragraphs
setpar(nar[0], 'OCTOBER PERFORMANCE')
setpar(nar[2], f'October billed sales were {sg(tot_a - tot_b)} GWh ({pc((tot_a / tot_b - 1) * 100)}) favorable to budget, as +{VAR["RT10"] + VAR["RT20"]:.1f} GWh of residential and SME volumes more than offset a {sg(com_a - com_b)} GWh ({pc((com_a / com_b - 1) * 100)}) commercial shortfall.')
setpar(nar[4], f"RT70 was {sg(VAR['RT70'])} GWh adverse MTD. Jamalco billed 0.3 GWh net after a 2.0 GWh billing credit, consistent with a sustained reduction in grid purchases following its transition to self-generation.")
setpar(nar[6], f"RT40 and RT50 were {sg(VAR['RT40'])} GWh each adverse MTD. RT50 was {pc(VAR['RT50'] / BUD['RT50'] * 100)} to budget with hotel consumption still 19% below prior year; RT40 included a {MINUS}0.1 GWh credit at Caribbean Maritime University.")
setpar(nar[11], f'YTD sales remained {sg(ytd_a - ytd_b)} GWh ({pc((ytd_a / ytd_b - 1) * 100)}) favorable to budget, but {sg(ytd_a - ytd_25)} GWh ({pc((ytd_a / ytd_25 - 1) * 100)}) below prior year, with Hurricane Melissa recovery and reduced industrial grid consumption continuing to influence performance.')
setpar(nar[13], "RT70 remained +17.0 GWh favorable YTD, down from +21.2 GWh in September as Jamalco's transition to self-generation takes effect; the favorable position is expected to narrow further over the remainder of 2026.")
setpar(nar[15], f'RT40 and RT50 were {MINUS}18.0 GWh and {MINUS}17.4 GWh adverse YTD, respectively. Hotel consumption was 19% below prior year in October, compared with approximately 25% YTD, indicating continued recovery.')
# rate-class chart
ch = shp(s3, 74).chart; cd = CategoryChartData(); cd.categories = ['RT10', 'RT20', 'RT40', 'RT50', 'RT60', 'RT70']; cd.add_series('Variance', [round(VAR[k], 2) for k in ('RT10', 'RT20', 'RT40', 'RT50', 'RT60', 'RT70')]); ch.replace_data(cd)
# bridge: native, editable stacked column chart (an invisible base carries the floating bars; a transparent series carries the labels)
old = shp(s3, 80); L, T, W, Hh = old.left, old.top, old.width, old.height
NAVY, BLUE = '062552', '00A0DA'
cats = ['2026 Budget', 'Residential', 'SME', 'Commercial', '2026 Actual']
d_res, d_sme, d_com = VAR['RT10'], VAR['RT20'], com_a - com_b
lvl1 = tot_b + d_res; lvl2 = lvl1 + d_sme
cd = CategoryChartData(); cd.categories = cats
cd.add_series('Base', [None, round(tot_b, 2), round(lvl1, 2), round(lvl2 + d_com, 2), None])
cd.add_series('Total', [round(tot_b, 2), None, None, None, round(tot_a, 2)])
cd.add_series('Increase', [None, round(d_res, 2), round(d_sme, 2), None, None])
cd.add_series('Decrease', [None, None, None, round(-d_com, 2), None])
cd.add_series('Label', [None, 22, 22, 22, None])
ch = replace_with_chart(s3, [80], (XL_CHART_TYPE.COLUMN_STACKED, L, T, W, Hh, cd))
ch.has_legend = False; ch.has_title = False; ch.font.size = Pt(9); ch.font.name = 'Arial'
plot = ch.plots[0]; plot.gap_width = 45; plot.overlap = 100
va = ch.value_axis; va.visible = False; va.has_major_gridlines = False; va.minimum_scale = 0; va.maximum_scale = round(tot_b * 1.12)
ca = ch.category_axis; ca.tick_labels.font.size = Pt(9); ca.tick_labels.font.name = 'Arial'; ca.tick_labels.font.color.rgb = rgb('333333'); ca.format.line.color.rgb = rgb('000000'); ca.major_tick_mark = XL_TICK_MARK.NONE
sers = {se.name: se for se in plot.series}
sers['Base'].format.fill.background(); sers['Base'].format.line.fill.background()
for nm, col in (('Total', NAVY), ('Increase', BLUE), ('Decrease', NAVY)):
    sers[nm].format.fill.solid(); sers[nm].format.fill.fore_color.rgb = rgb(col)
sers['Label'].format.fill.background(); sers['Label'].format.line.fill.background()
dl = sers['Total'].data_labels; dl.show_value = True; dl.number_format = '#,##0.00'; dl.number_format_is_linked = False; dl.position = XL_LABEL_POSITION.CENTER; style_font(dl.font, 9, True, 'FFFFFF')
for i_, v in ((1, d_res), (2, d_sme), (3, d_com)):
    lab = sers['Label'].points[i_].data_label; lab.position = XL_LABEL_POSITION.INSIDE_BASE
    tf = lab.text_frame; tf.text = f'{v:,.2f}'; style_font(tf.paragraphs[0].runs[0].font, 9, True, '444444')
# footer and the "to be updated" tag
for s_ in (s3,):
    ft = [x for x in s_.shapes if x.has_text_frame and 'Corporate Performance Report' in x.text_frame.text][0]; ft.text_frame.paragraphs[0].runs[1].text = 'Oct'
    tag = [x for x in s_.shapes if x.has_text_frame and x.text_frame.text.strip() == 'To be updated']
    for t in tag: s_.shapes._spTree.remove(t._element)
# ================= slide 4 =================
s4 = p.slides[3]
settext(s4, 10, 'October residential consumption increased, led by higher-usage bands; western-parish recovery continues.')
settext(s4, 12, 'Growth in RT10 higher-consumption bands contributed to the October increase, while YTD regional demand remains below prior year.')
lo25, lo26, hi25, hi26 = S4['bands']
settext(s4, 16, 'OCTOBER RESIDENTIAL (RT10) SALES'); settext(s4, 18, f'+{RES_OCT:.1f}%'); settext(s4, 21, 'versus October 2025')
settext(s4, 37, f'{MINUS}{abs(RES_YTD):.1f}%'); settext(s4, 33, 'YTD RESIDENTIAL (RT10) SALES'); settext(s4, 41, 'versus January\u2013October 2025')
settext(s4, 59, f'+{(hi26 / hi25 - 1) * 100:.1f}%'); settext(s4, 63, 'October volume YoY (350+ kWh)')
settext(s4, 77, 'RT10 postpaid October consumption by monthly-usage band (GWh)')
settext(s4, 123, 'RT10 billed-monthly (postpaid) demand: Jan\u2013Oct 2026 vs Jan\u2013Oct 2025')
settext(s4, 103, f'{sg(lo26 - lo25)} GWh ({pc((lo26 / lo25 - 1) * 100)}) YoY'.replace('-', MINUS)); settext(s4, 115, f'{sg(hi26 - hi25)} GWh ({pc((hi26 / hi25 - 1) * 100)}) YoY')
# band chart: native clustered bars, 2025 grey and 2026 blue
cd = CategoryChartData(); cd.categories = ['Below 350 kWh', '350+ kWh']; cd.add_series('2025', [round(lo25, 2), round(hi25, 2)]); cd.add_series('2026', [round(lo26, 2), round(hi26, 2)])
ch = replace_with_chart(s4, [95, 97, 107, 109, 99, 101, 111, 113], (XL_CHART_TYPE.BAR_CLUSTERED, 2159508, 3810000, 3300000, 1730000, cd))
ch.has_legend = False; ch.has_title = False; ch.font.size = Pt(10); ch.font.name = 'Arial'; inner_layout(ch)
plot = ch.plots[0]; plot.gap_width = 70; plot.overlap = -8
ch.category_axis.reverse_order = True; ch.category_axis.tick_label_position = XL_TICK_LABEL_POSITION.NONE; ch.category_axis.format.line.fill.background(); ch.category_axis.major_tick_mark = XL_TICK_MARK.NONE
ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False; ch.value_axis.minimum_scale = 0; ch.value_axis.maximum_scale = 85
for se, col in zip(plot.series, ('CDD5DF', '00A9DE')):
    se.format.fill.solid(); se.format.fill.fore_color.rgb = rgb(col)
    dl = se.data_labels; dl.show_value = True; dl.number_format = '0.0'; dl.number_format_is_linked = False; dl.position = XL_LABEL_POSITION.OUTSIDE_END; style_font(dl.font, 10, True)
# parish graph: picture in the original lollipop style (matplotlib, high resolution); the other charts on the slide stay native
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
names = ['Westmoreland', 'St. Elizabeth', 'Hanover', 'Trelawny', 'St. James', 'Manchester', 'St. Catherine', 'St. Thomas']
vals = [round(S4['parish'][n], 1) for n in names]
W_, H_ = 5450000, 1960000
fig = plt.figure(figsize=(W_ / 914400, H_ / 914400), dpi=400)
ax = fig.add_axes([0.235, 0.03, 0.565, 0.80]); ax.set_xlim(-30, 8); ax.set_ylim(-0.6, 7.6); ax.invert_yaxis()
for g in (-30, -20, -10): ax.axvline(g, color='#E2E9F0', lw=0.8, zorder=0)
ax.axvline(0, color='#9AA5B5', lw=1.1, zorder=1)
for k, (n, v) in enumerate(zip(names, vals)):
    col = '#114E91' if k < 5 else '#00A9DE'
    ax.plot([0, v], [k, k], color=col, lw=2.3, solid_capstyle='butt', zorder=2); ax.plot([v], [k], 'o', color=col, ms=9.5, zorder=3)
    fig.text(0.012, 0.83 - 0.80 * (k + 0.6) / 8.2, n, ha='left', va='center', fontsize=9.6, color='#17263B')
    txt = f'+{v:.1f}%' if v >= 0 else f'−{abs(v):.1f}%'
    fig.text(0.985, 0.83 - 0.80 * (k + 0.6) / 8.2, txt, ha='right', va='center', fontsize=9.6, fontweight='bold', color='#1F8A4C' if v >= 0 else '#B33F49')
ax.xaxis.tick_top(); ax.set_xticks([-30, -20, -10, 0]); ax.set_xticklabels(['-30%', '-20%', '-10%', '0%'], fontsize=8, color='#5C6B7F')
ax.tick_params(axis='x', length=0, pad=3); ax.set_yticks([])
for sp in ax.spines.values(): sp.set_visible(False)
fig.patch.set_alpha(0); ax.patch.set_alpha(0); fig.savefig(HERE + r'\parish_oct.png', transparent=True); plt.close(fig)
_old = [143, 145, 147, 151, 153, 155, 159, 161, 163, 167, 169, 171, 175, 177, 179, 183, 185, 187, 191, 193, 195, 199, 201, 203] + [141, 149, 157, 165, 173, 181, 189, 197] + [127, 131, 135, 139, 125, 129, 133, 137]
_tree = s4.shapes._spTree; _pos = list(_tree).index(shp(s4, _old[0])._element)
for sid in _old: _tree.remove(shp(s4, sid)._element)
_pic = s4.shapes.add_picture(HERE + r'\parish_oct.png', 6256020, 3640000, W_, H_); _tree.remove(_pic._element); _tree.insert(_pos, _pic._element)
settext(s4, 217, f'October residential (RT10) consumption increased {RES_OCT:.1f}% YoY, with growth concentrated in higher-consumption bands (+{hi26 - hi25:.1f} GWh), potentially driven by increased cooling demand, customer migration into higher-usage bands and the gradual normalization of household occupancy following Hurricane Melissa.')
ft = [x for x in s4.shapes if x.has_text_frame and 'Corporate Performance Report' in x.text_frame.text][0]; ft.text_frame.paragraphs[0].runs[1].text = 'Oct'
for t in [x for x in s4.shapes if x.has_text_frame and x.text_frame.text.strip() == 'To be updated']: s4.shapes._spTree.remove(t._element)
p.save(OUT); print('saved', OUT)
