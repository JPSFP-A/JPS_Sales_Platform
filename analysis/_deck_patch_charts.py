# -*- coding: utf-8 -*-
# Patch _deck_oct.py: native, editable charts instead of the bridge picture and the drawn bars and dots.
s = open('_deck_oct.py', encoding='utf-8').read()
s = s.replace("from pptx.chart.data import CategoryChartData", "from pptx.chart.data import CategoryChartData\nfrom pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_TICK_LABEL_POSITION, XL_TICK_MARK\nfrom pptx.dml.color import RGBColor\nfrom pptx.util import Pt, Emu\nfrom lxml import etree", 1)
HELPERS = r"""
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
"""
s = s.replace("p = Presentation(SRC)", "p = Presentation(SRC)\n" + HELPERS, 1)
i = s.index("# bridge picture"); j = s.index('# footer and the "to be updated" tag')
BRIDGE = r"""# bridge: native, editable stacked column chart (an invisible base carries the floating bars; a transparent series carries the labels)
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
"""
s = s[:i] + BRIDGE + s[j:]
i = s.index("UNIT = 2503981"); j = s.index("settext(s4, 217")
S4 = r"""settext(s4, 103, f'{sg(lo26 - lo25)} GWh ({pc((lo26 / lo25 - 1) * 100)}) YoY'.replace('-', MINUS)); settext(s4, 115, f'{sg(hi26 - hi25)} GWh ({pc((hi26 / hi25 - 1) * 100)}) YoY')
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
# parish chart: native bars, navy for the Melissa-affected west and blue for the others
names = ['Westmoreland', 'St. Elizabeth', 'Hanover', 'Trelawny', 'St. James', 'Manchester', 'St. Catherine', 'St. Thomas']
cd = CategoryChartData(); cd.categories = names; cd.add_series('Jan-Oct 2026 vs Jan-Oct 2025', [round(S4['parish'][n], 1) for n in names])
old_ids = [143, 145, 147, 151, 153, 155, 159, 161, 163, 167, 169, 171, 175, 177, 179, 183, 185, 187, 191, 193, 195, 199, 201, 203] + [141, 149, 157, 165, 173, 181, 189, 197] + [127, 131, 135, 139, 125, 129, 133, 137]
ch = replace_with_chart(s4, old_ids, (XL_CHART_TYPE.BAR_CLUSTERED, 6256020, 3640000, 5450000, 1960000, cd))
ch.has_legend = False; ch.has_title = False; ch.font.size = Pt(9); ch.font.name = 'Arial'
plot = ch.plots[0]; plot.gap_width = 90; se = plot.series[0]
for i_ in range(8):
    pt = se.points[i_]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb('114E91' if i_ < 5 else '00A9DE')
dl = se.data_labels; dl.show_value = True; dl.number_format = '+0.0"%";-0.0"%"'; dl.number_format_is_linked = False; dl.position = XL_LABEL_POSITION.OUTSIDE_END; style_font(dl.font, 9, True, '17263B')
ca = ch.category_axis; ca.reverse_order = True; ca.tick_label_position = XL_TICK_LABEL_POSITION.LOW; ca.tick_labels.font.size = Pt(9); ca.tick_labels.font.color.rgb = rgb('17263B'); ca.major_tick_mark = XL_TICK_MARK.NONE; ca.format.line.color.rgb = rgb('9AA5B5')
va = ch.value_axis; va.minimum_scale = -30; va.maximum_scale = 8; va.major_unit = 10; va.has_major_gridlines = True; va.major_gridlines.format.line.color.rgb = rgb('E2E9F0'); va.tick_labels.number_format = '0"%"'; va.tick_labels.number_format_is_linked = False
va.tick_labels.font.size = Pt(8); va.tick_labels.font.color.rgb = rgb('5C6B7F'); va.format.line.fill.background(); va.major_tick_mark = XL_TICK_MARK.NONE
"""
s = s[:i] + S4 + s[j:]
open('_deck_oct.py', 'w', encoding='utf-8').write(s); print('patched')
