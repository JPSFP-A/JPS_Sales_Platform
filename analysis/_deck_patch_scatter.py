# -*- coding: utf-8 -*-
# Parish chart as a native XY scatter lollipop: dots are the points, stems are x error bars back to zero, values and names are data labels.
s = open('_deck_oct.py', encoding='utf-8').read()
i = s.index("# parish chart: native bars"); j = s.index("settext(s4, 217")
NEW = r"""# parish chart: native XY scatter lollipop (editable: change the x values and the dots and stems move)
from pptx.chart.data import XyChartData
from pptx.enum.chart import XL_MARKER_STYLE
names = ['Westmoreland', 'St. Elizabeth', 'Hanover', 'Trelawny', 'St. James', 'Manchester', 'St. Catherine', 'St. Thomas']
vals = [round(S4['parish'][n], 1) for n in names]; ypos = [8 - k for k in range(8)]
cd = XyChartData()
west = cd.add_series('Melissa-affected west'); other = cd.add_series('Selected other parishes'); lab = cd.add_series('Parish names')
for k in range(5): west.add_data_point(vals[k], ypos[k])
for k in range(5, 8): other.add_data_point(vals[k], ypos[k])
for k in range(8): lab.add_data_point(-49, ypos[k])
old_ids = [143, 145, 147, 151, 153, 155, 159, 161, 163, 167, 169, 171, 175, 177, 179, 183, 185, 187, 191, 193, 195, 199, 201, 203] + [141, 149, 157, 165, 173, 181, 189, 197] + [127, 131, 135, 139, 125, 129, 133, 137]
ch = replace_with_chart(s4, old_ids, (XL_CHART_TYPE.XY_SCATTER, 6256020, 3640000, 5450000, 1960000, cd))
ch.has_legend = False; ch.has_title = False; ch.font.size = Pt(9); ch.font.name = 'Arial'
_C = 'http://schemas.openxmlformats.org/drawingml/2006/chart'; _A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
va_x, va_y = ch.category_axis, ch.value_axis
va_x.minimum_scale = -56; va_x.maximum_scale = 8; va_x.major_unit = 10; va_x.has_major_gridlines = False
va_x.tick_labels.number_format = '[<-35]"";0"%"'; va_x.tick_labels.number_format_is_linked = False; va_x.tick_labels.font.size = Pt(8); va_x.tick_labels.font.color.rgb = rgb('5C6B7F')
va_x.tick_label_position = XL_TICK_LABEL_POSITION.HIGH; va_x.format.line.color.rgb = rgb('9AA5B5'); va_x.major_tick_mark = XL_TICK_MARK.NONE
va_y.minimum_scale = 0.4; va_y.maximum_scale = 8.6; va_y.visible = False; va_y.has_major_gridlines = False
sers = list(ch.plots[0].series)
def errbars(ser, vs, col):
    plus = [abs(v) if v < 0 else 0 for v in vs]; minus = [v if v > 0 else 0 for v in vs]
    def lit(a): return '<c:numLit><c:formatCode>General</c:formatCode><c:ptCount val="%d"/>%s</c:numLit>' % (len(a), ''.join('<c:pt idx="%d"><c:v>%s</c:v></c:pt>' % (i_, x) for i_, x in enumerate(a)))
    xml = ('<c:errBars xmlns:c="%s" xmlns:a="%s"><c:errDir val="x"/><c:errBarType val="both"/><c:errValType val="cust"/><c:noEndCap val="1"/><c:plus>%s</c:plus><c:minus>%s</c:minus>'
           '<c:spPr><a:ln w="31750" cap="flat"><a:solidFill><a:srgbClr val="%s"/></a:solidFill></a:ln></c:spPr></c:errBars>') % (_C, _A, lit(plus), lit(minus), col)
    el = ser._element; el.insert(list(el).index(el.find('{%s}xVal' % _C)), etree.fromstring(xml))
for ser, col, vs, idxs in ((sers[0], '114E91', vals[:5], range(5)), (sers[1], '00A9DE', vals[5:], range(5, 8))):
    ser.format.line.fill.background(); ser.marker.style = XL_MARKER_STYLE.CIRCLE; ser.marker.size = 12
    ser.marker.format.fill.solid(); ser.marker.format.fill.fore_color.rgb = rgb(col); ser.marker.format.line.fill.background()
    errbars(ser, vs, col)
    for n_, k in enumerate(idxs):
        dl = ser.points[n_].data_label; v = vals[k]
        dl.position = XL_LABEL_POSITION.LEFT if v < 0 else XL_LABEL_POSITION.RIGHT
        tf = dl.text_frame; tf.text = (f'+{v:.1f}%' if v >= 0 else f'-{abs(v):.1f}%'); style_font(tf.paragraphs[0].runs[0].font, 10, True, col)
nm = sers[2]; nm.format.line.fill.background(); nm.marker.style = XL_MARKER_STYLE.NONE
for k in range(8):
    dl = nm.points[k].data_label; dl.position = XL_LABEL_POSITION.RIGHT; tf = dl.text_frame; tf.text = names[k]; style_font(tf.paragraphs[0].runs[0].font, 9, False, '17263B')
"""
s = s[:i] + NEW + s[j:]
s = s.replace("sales slides updated v4.pptx'", "sales slides updated v5.pptx'")
open('_deck_oct.py', 'w', encoding='utf-8').write(s); print('patched')
