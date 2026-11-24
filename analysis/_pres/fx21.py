def rep(s, a, b, n=1):
    assert a in s, a[:90]; return s.replace(a, b, n)
s = open('slides3.js', encoding='utf-8').read()
i = s.index("    // Q2 label:"); j = s.index("    const tw = h('div', { class: 'abs card', style: 'left:940px;top:150px")
new = """    // small labels for the two quarters
    const qa = (a, b) => sum(a.slice(6 * 0 + 0)) && 0;
    const qd = (m0, m1) => [sum(y25.slice(m0, m1)) - sum(D.tot.y24.slice(m0, m1)), g(sum(y25.slice(m0, m1)), sum(D.tot.y24.slice(m0, m1)))];
    const [d2, p2] = qd(3, 6), [d3, p3] = qd(6, 9);
    [[3, 5, C.y, 'Q2', 128, [`Q2 2025: ${nf(-d2, 1)} GWh (${nf(-p2, 1)}%) below Q2 2024`, 'Cooler: days about 0.5\u00B0C, nights about 0.8\u00B0C lower', 'Norman Manley station, via Google summary, unverified']], [6, 8, C.c, 'Q3', 520, [`Q3 2025: ${nf(d3, 1)} GWh (+${nf(p3, 1)}%) above Q3 2024`, 'Beryl hit the 2024 base; cement shutdown moved; prepaid in 2025', 'Temperature not checked']]].forEach(([a, b, col, nm, x0, lines]) => {
      const bx = lc.X(a) - 20, bw = lc.X(b) - lc.X(a) + 40;
      S('rect', { x: bx, y: 40, width: bw, height: 388, fill: col, opacity: .1, rx: 6 }, lc.over); S('text', { x: bx + bw / 2, y: 424, 'text-anchor': 'middle', style: `font-size:16px;font-weight:700;fill:${col}` }, lc.over, nm);
      const gl = S('g', {}, lc.over); S('rect', { x: x0, y: 46, width: 340, height: 66, rx: 6, fill: '#fff', stroke: col, 'stroke-width': 1.5 }, gl);
      lines.forEach((t, i) => S('text', { x: x0 + 8, y: 63 + i * 18, style: `font-size:${i ? 12.5 : 14}px;font-weight:${i ? 400 : 700};fill:${i === 2 ? C.mut : '#062552'}` }, gl, t));
    });
"""
s = s[:i] + new + s[j:]
s = rep(s, "Q2 2025 gap: cement shutdown timing and hotels explain the commercial side; the residential drop is assumed to be cooler weather, which temperature data have not confirmed.", "Q2 2025 gap: cement shutdown timing and hotels explain the commercial side; the residential drop is assumed to be cooler weather. A Google summary of Norman Manley station records gives Q2 2025 days about 0.5\u00B0C and nights about 0.8\u00B0C cooler than Q2 2024; not verified against Met Service data.")
s = rep(s, "<b>The shaded Q2 band is the gap between Q2 2024 and Q2 2025: the residential part is assumed to be cooler weather, not confirmed by temperature data.</b>", "<b>The shaded Q2 and Q3 bands carry small labels. Q2 2025 was about 0.5\u00B0C cooler by day and 0.8\u00B0C by night at Norman Manley according to a Google summary of station records, which I could not verify against Met Service data; Q3 temperature has not been checked.</b>")
open('slides3.js', 'w', encoding='utf-8').write(s)
print('ok')
