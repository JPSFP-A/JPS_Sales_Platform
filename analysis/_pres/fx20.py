def rep(s, a, b, n=1):
    assert a in s, a[:90]; return s.replace(a, b, n)
s = open('slides3.js', encoding='utf-8').read()
a = "    const tw = h('div', { class: 'abs card', style: 'left:940px;top:150px;width:800px;padding:14px 20px' }, bd, '<h4>January to September by class, GWh</h4>');"
assert a in s
band = """    // Q2 label: the gap between Q2 2024 and Q2 2025, residential drop assumed weather-driven
    const q2g = sum(y25.slice(3, 6)) - sum(D.tot.y24.slice(3, 6)), bx = lc.X(3) - 20, bw = lc.X(5) - lc.X(3) + 40;
    S('rect', { x: bx, y: 40, width: bw, height: 388, fill: C.y, opacity: .13, rx: 6 }, lc.over); S('rect', { x: bx, y: 40, width: bw, height: 388, fill: 'none', stroke: C.y, 'stroke-width': 1.5, 'stroke-dasharray': '5 4', rx: 6 }, lc.over);
    S('text', { x: bx + bw / 2, y: 60, 'text-anchor': 'middle', style: `font-size:17px;font-weight:700;fill:${C.y}` }, lc.over, 'Q2');
    const lb = S('g', {}, lc.over), lx = lc.X(1.6), ly = lc.Y(236);
    S('rect', { x: lx, y: ly, width: 410, height: 96, rx: 8, fill: '#FFF7E6', stroke: C.y, 'stroke-width': 1.5 }, lb);
    [[`Q2 2025 was ${nf(-q2g, 1)} GWh (${nf(-g(sum(y25.slice(3, 6)), sum(D.tot.y24.slice(3, 6))), 1)}%) below Q2 2024`, 700], ['Residential drop assumed to be cooler weather in Q2 2025', 400], ['Assumption: not confirmed by temperature data', 400]].forEach(([t, w], i) => S('text', { x: lx + 12, y: ly + 26 + i * 27, style: `font-size:${i ? 15 : 17}px;font-weight:${w};fill:${i === 2 ? C.neg : '#062552'}` }, lb, t));
    S('line', { x1: lx + 330, x2: bx + bw * .4, y1: ly, y2: 330, stroke: C.y, 'stroke-width': 1.5 }, lb);
"""
s = rep(s, a, band + a)
s = rep(s, "Caribbean Cement was not hit by the storm and is carved out so it does not mask the rest of RT50.');", "Caribbean Cement was not hit by the storm and is carved out so it does not mask the rest of RT50. Q2 2025 gap: cement shutdown timing and hotels explain the commercial side; the residential drop is assumed to be cooler weather, which temperature data have not confirmed.');")
s = rep(s, "<b>Caribbean Cement is carved out of RT50</b>", "<b>The shaded Q2 band is the gap between Q2 2024 and Q2 2025: the residential part is assumed to be cooler weather, not confirmed by temperature data.</b> <b>Caribbean Cement is carved out of RT50</b>")
open('slides3.js', 'w', encoding='utf-8').write(s)
print('ok')
