# -*- coding: utf-8 -*-
# Parish chart: thin bars as stems, a dot at the end of each stem and the value beside it, all driven by the data (number formats), no hollow negative bars.
s = open('_deck_oct.py', encoding='utf-8').read()
i = s.index("plot = ch.plots[0]; plot.gap_width = 90; se = plot.series[0]")
j = s.index("ca = ch.category_axis; ca.reverse_order = True; ca.tick_label_position = XL_TICK_LABEL_POSITION.LOW")
NEW = r"""plot = ch.plots[0]; plot.gap_width = 500; se = plot.series[0]
_C = 'http://schemas.openxmlformats.org/drawingml/2006/chart'; _A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
for i_ in range(8):
    pt = se.points[i_]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb('114E91' if i_ < 5 else '00A9DE')
for d in se._element.findall('{%s}dPt' % _C):      # negative bars must not be inverted to white in PowerPoint
    for e in d.findall('{%s}invertIfNegative' % _C): d.remove(e)
    d.insert(1, etree.fromstring('<c:invertIfNegative xmlns:c="%s" val="0"/>' % _C))
FMT = '&quot;●  +&quot;0.0&quot;%&quot;;&quot;-&quot;0.0&quot;%  ●&quot;;0.0&quot;%&quot;'
def _lbl(idx, col):
    return ('<c:dLbl xmlns:c="%s" xmlns:a="%s"><c:idx val="%d"/><c:numFmt formatCode="%s" sourceLinked="0"/><c:spPr><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr>'
            '<c:txPr><a:bodyPr/><a:lstStyle/><a:p><a:pPr><a:defRPr sz="900" b="1"><a:solidFill><a:srgbClr val="%s"/></a:solidFill><a:latin typeface="Arial"/></a:defRPr></a:pPr><a:endParaRPr lang="en-US"/></a:p></c:txPr>'
            '<c:dLblPos val="outEnd"/><c:showLegendKey val="0"/><c:showVal val="1"/><c:showCatName val="0"/><c:showSerName val="0"/><c:showPercent val="0"/><c:showBubbleSize val="0"/></c:dLbl>') % (_C, _A, idx, FMT, col)
dls = se._element.get_or_add_dLbls()
for e in list(dls): dls.remove(e)
for i_ in range(8): dls.append(etree.fromstring(_lbl(i_, '114E91' if i_ < 5 else '00A9DE')))
for x in ('<c:numFmt xmlns:c="%s" formatCode="%s" sourceLinked="0"/>' % (_C, FMT), '<c:spPr xmlns:c="%s" xmlns:a="%s"><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr>' % (_C, _A), '<c:dLblPos xmlns:c="%s" val="outEnd"/>' % _C,
          '<c:showLegendKey xmlns:c="%s" val="0"/>' % _C, '<c:showVal xmlns:c="%s" val="1"/>' % _C, '<c:showCatName xmlns:c="%s" val="0"/>' % _C, '<c:showSerName xmlns:c="%s" val="0"/>' % _C, '<c:showPercent xmlns:c="%s" val="0"/>' % _C, '<c:showBubbleSize xmlns:c="%s" val="0"/>' % _C):
    dls.append(etree.fromstring(x))
"""
s = s[:i] + NEW + s[j:]
s = s.replace("sales slides updated v3.pptx'", "sales slides updated v4.pptx'")
open('_deck_oct.py', 'w', encoding='utf-8').write(s); print('patched')
