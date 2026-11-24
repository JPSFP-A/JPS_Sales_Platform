# Stage 3: PowerPoint sources (pp_a.js, pp_c.js, pp_lib.js, pp_post.py, pp_build.js) follow the web deck changes.
import shutil, re
def rd(f): return open(f, encoding='utf-8').read()
def wr(f, s): open(f, 'w', encoding='utf-8').write(s)
def sub(s, old, new, count=1):
    assert old in s, old[:90]
    return s.replace(old, new, count)
import os
for f in ('pp_a.js', 'pp_c.js', 'pp_lib.js', 'pp_post.py', 'pp_build.js'):
    if not os.path.exists(f + '.bak'): shutil.copy(f, f + '.bak')

# ---------------- pp_a.js
s = rd('pp_a.js')
# slide 2: forecast
i = s.index("  { const sl = frame(2);"); j = s.index("  // ---------------- 3 nine drivers")
new2 = r'''  { const sl = frame(2);
    callout(sl, 0.5, 1.62, 12.33, 1.05, `Objective: hold the ${f1(AOP.end)} GWh AOP for 2027, ${sg(aopMove)} GWh (${pc(g(FY.y27, FY.y26))}) on the ${f1(FY.y26)} GWh expected for 2026. Storm normalisation (${sg(AOP.storm)}) and underlying residential demand (${sg(AOP.und)}) add ${nf(AOP.storm + AOP.und, 1)} GWh. Commercial load reductions (${sg(AOP.com)}) and residential solar (${sg(AOP.sol)}) take back ${nf(-(AOP.com + AOP.sol), 1)} GWh, and temperature adds ${sg(AOP.temp)}.`, { size: 15, bold: true });
    card(sl, 0.5, 2.85, 12.33, 4.1);
    head(sl, 0.7, 2.9, 8, '2026 expected sales to 2027 AOP, GWh. The axis starts at 3,250.', { size: 9.5 });
    const steps = [{ l: '2026', v: FY.y26, t: 'total' }].concat([['und', 'Underlying\nresidential demand'], ['temp', 'Temperature'], ['sol', 'Residential\nsolar'], ['com', 'Commercial\nload reductions'], ['storm', 'Storm\nnormalisation']].map(([k, l]) => ({ l, v: AOP[k] }))).concat([{ l: '2027', v: FY.y27, t: 'total' }]);
    waterfall(sl, { x: 0.7, y: 3.05, w: 11.93, h: 3.85, steps, yMin: 3250, yMax: 3460, lf: 12, cf: 11, topPad: 0.3, botPad: 0.6 }); }
'''
s = s[:i] + new2 + s[j:]
# slide 3: five lines
s = sub(s, "['Commercial\\ndefection', AOP.def], ['Commercial\\nload adj.', AOP.oth], ['Normalisation', AOP.storm]];", "['Commercial load\\nreductions', AOP.com], ['Normalisation', AOP.storm]];")
s = sub(s, "const R = [['Underlying demand', AOP.und, 1]", "const R = [['Underlying residential demand', AOP.und, 1]")
s = sub(s, "['Commercial defection', AOP.def, 1], ['Alcoa (self-generation)', AD.def[0].chg], ['MBJ Airports (6 MW PV)', AD.def[1].chg], ['PAC Kingston (4 MW PV)', AD.def[2].chg], ['Other commercial change', AOP.oth, 1], ['Windalco (maintenance)', SUBV('Windalco')]", "['Commercial load reductions', AOP.com, 1], ['Alcoa (self-generation)', AD.def[0].chg], ['MBJ Airports (6 MW PV)', AD.def[1].chg], ['PAC Kingston (4 MW PV)', AD.def[2].chg], ['Windalco (maintenance)', SUBV('Windalco')]")
# slide 4: underlying residential
s = sub(s, "'Underlying demand, GWh'", "'Underlying residential demand, GWh'")
s = re.sub(r"cap\(2, '[^']*'\)", "cap(2, 'Economic growth is the main driver. As incomes and activity recover, customers add equipment and use more, and households grow, so they move up the consumption bands. Temperature is excluded. Under 150 and 150 to 350 kWh lose 8,191 customers and the bands from 350 up gain 7,940.')", s, count=1)
s = re.sub(r"cap\(3, '[^']*'\)", "cap(3, 'Use per customer falls at the two ends of the book. Customers adopt energy efficient practices, one-off events do not repeat, such as the 2026 World Cup, and some cut use because of the high tariff and energy bill. The middle bands are flat.')", s, count=1)
m = re.search(r"l: 'Underlying\\ndemand'", s)
if m: s = s.replace("l: 'Underlying\\ndemand'", "l: 'Underlying\\nresidential'", 1)
# slide 5: Q1 banner, smaller chart
s = sub(s, "card(sl, 0.5, 2.57, 6.6, 3.45); head(sl, 0.65, 2.62, 6, 'Billed sales by month, GWh', { size: 9.5 });", "card(sl, 0.5, 2.57, 6.6, 2.93); head(sl, 0.65, 2.62, 6, 'Billed sales by month, GWh', { size: 9.5 });")
s = sub(s, "{ x: 0.55, y: 2.85, w: 6.5, h: 3.1, chartColors: ['A9B5C4', '5F6B7A', C.cyan]", "{ x: 0.55, y: 2.85, w: 6.5, h: 2.6, chartColors: ['A9B5C4', '5F6B7A', C.cyan]")
s = sub(s, "    const q2 = [sum(tot.y25.slice(3, 6)) - sum(tot.y24.slice(3, 6))", "    { const qa = (a, b) => [sum(tot.y26.slice(a, b)) - sum(tot.y25.slice(a, b)), g(sum(tot.y26.slice(a, b)), sum(tot.y25.slice(a, b)))], k1 = qa(0, 3), k2 = qa(3, 6), k3 = qa(6, 9);\n      callout(sl, 0.5, 5.58, 6.6, 0.46, `2026 against 2025. Q1 2026 was ${nf(-k1[0], 1)} GWh (${nf(-k1[1], 1)}%) below Q1 2025, the residual impact of Hurricane Melissa as the country recovers. The gap narrowed to ${nf(-k2[1], 1)}% in Q2 and ${nf(-k3[1], 1)}% in Q3.`, { size: 9.5, line: C.neg }); }\n    const q2 = [sum(tot.y25.slice(3, 6)) - sum(tot.y24.slice(3, 6))")
wr('pp_a.js', s)

# ---------------- pp_c.js: risks and opportunities, close-out
s = rd('pp_c.js')
i = s.index("  { const sl = frame(18);"); j = s.index("  // ---------------- 19 decisions")
newr = r'''  { const sl = frame(18); const RISKS2 = ev('RISKS2'), OPPS2 = ev('OPPS2'), RATE2 = 52.6, NFPG = ev('NFPG'), NIF = ev('NI_FACTOR'), CG = '1E8E3E', CA = 'D97706', all = RISKS2.map(r => ({ n: r[0], v: r[1], b: r[2] })).concat(OPPS2.map(r => ({ n: r[0], v: r[1], b: r[2], tag: r[3] })));
    card(sl, 0.5, 1.58, 12.33, 4.55); head(sl, 0.7, 1.64, 6, 'GWh in 2027, against the 3,439.5 AOP', { size: 9.5 });
    [[11.15, 'BILLED REVENUE', 'J$M, before GCT'], [12.0, 'NON-FUEL REVENUE', 'US$M, EBITDA effect'], [12.8, 'NET INCOME', 'US$M, after tax']].forEach(([x, a, b]) => { sl.addText(a, { x: x - 1.2, y: 1.6, w: 1.2, h: 0.17, fontFace: FONT, fontSize: 7, bold: true, color: C.mut, align: 'right', margin: 0 }); sl.addText(b, { x: x - 1.2, y: 1.76, w: 1.2, h: 0.16, fontFace: FONT, fontSize: 7, color: C.mut, align: 'right', margin: 0 }); });
    const cx = 7.7, sc = 2.0 / 20, nR = RISKS2.length; sl.addShape(pres.shapes.LINE, { x: cx, y: 1.98, w: 0, h: 3.78, line: { color: '8A97A8', width: 0.75 } });
    all.forEach((r, i) => { const yy = 2.0 + i * 0.45 + (i >= nR ? 0.12 : 0), bw = Math.abs(r.v) * sc, col = r.tag === 'g' ? CG : r.tag === 'a' ? CA : (r.v < 0 ? C.neg : C.cyan); sl.addText(r.n, { x: 0.7, y: yy, w: 3.0, h: 0.24, fontFace: FONT, fontSize: 11.5, bold: true, color: r.tag ? col : C.ink, margin: 0 }); sl.addText(r.b.length > 92 ? r.b.slice(0, 90) + '...' : r.b, { x: 0.7, y: yy + 0.23, w: 5.4, h: 0.2, fontFace: FONT, fontSize: 8, color: C.mut, margin: 0 });
      if (r.tag) { const tw = r.tag === 'g' ? 1.05 : 1.4; sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 3.35, y: yy + 0.03, w: tw, h: 0.2, fill: { color: col }, line: { color: col, width: 0 }, rectRadius: 0.1 }); sl.addText(r.tag === 'g' ? 'JPS CONTROLS' : 'BUSINESS DECISION', { x: 3.35, y: yy + 0.03, w: tw, h: 0.2, fontFace: FONT, fontSize: 7, bold: true, color: C.white, align: 'center', valign: 'middle', margin: 0 }); }
      sl.addShape(pres.shapes.RECTANGLE, { x: r.v < 0 ? cx - bw : cx, y: yy + 0.05, w: bw, h: 0.32, fill: { color: col }, line: { color: col, width: 0 } }); sl.addText(sg(r.v, 1), { x: r.v < 0 ? cx - bw - 0.75 : cx + bw + 0.05, y: yy + 0.05, w: 0.7, h: 0.32, fontFace: FONT, fontSize: 11.5, bold: true, color: col, align: r.v < 0 ? 'right' : 'left', valign: 'middle', margin: 0 });
      const sgn = r.v < 0 ? MN : '+', a = Math.abs(r.v); [[11.15, sgn + 'J$' + nf(a * RATE2, 0) + 'M'], [12.0, sgn + 'US$' + nf(a * NFPG, 1) + 'M'], [12.8, sgn + 'US$' + nf(a * NFPG * NIF, 1) + 'M']].forEach(([x, t]) => sl.addText(t, { x: x - 0.95, y: yy + 0.05, w: 0.95, h: 0.32, fontFace: FONT, fontSize: 10, color: C.txt, align: 'right', valign: 'middle', margin: 0 })); });
    [-20, -10, 0, 10, 20].forEach(v => sl.addText(v === 0 ? '0' : sg(v, 0), { x: cx + v * sc - 0.3, y: 5.76, w: 0.6, h: 0.18, fontFace: FONT, fontSize: 8, color: C.mut, align: 'center', margin: 0 }));
    [[CG, 0.7, 'Green: JPS controls it'], [CA, 2.6, 'Amber: strategic decision, business input needed']].forEach(([c, x, t]) => { sl.addShape(pres.shapes.OVAL, { x, y: 5.93, w: 0.12, h: 0.12, fill: { color: c }, line: { color: c, width: 0 } }); sl.addText(t, { x: x + 0.18, y: 5.9, w: 3.2, h: 0.18, fontFace: FONT, fontSize: 8, color: C.txt, margin: 0 }); });
    sl.addText(`Non-fuel US$${nf(NFPG * 1000, 0)} per MWh: Finance September LE, Jan to Sep 2026. Net income at a tax factor of ${NIF}.`, { x: 6.8, y: 5.9, w: 5.85, h: 0.18, fontFace: FONT, fontSize: 7.5, color: C.mut, align: 'right', margin: 0 });
    const ro = sum(RISKS2.map(r => r[1])), up = sum(OPPS2.slice(0, 4).map(r => r[1])), us = v => `US$${nf(Math.abs(v) * NFPG, 1)}M non-fuel, US$${nf(Math.abs(v) * NFPG * NIF, 1)}M net income`;
    [['Named risks', sg(ro) + ' GWh', 'J$' + nf(-ro * RATE2 / 1000, 2) + 'bn | ' + us(ro), C.amber], ['Named upside, four items', sg(up) + ' GWh', 'J$' + nf(up * RATE2 / 1000, 2) + 'bn | ' + us(up), C.cyan], ['AOP with risks only', f1(AOP.end + ro) + ' GWh', 'AOP ' + f1(AOP.end), C.blue], ['1% on the run rate', nf(AOP.end * .01, 1) + ' GWh', 'J$' + nf(AOP.end * .01 * RATE2 / 1000, 2) + 'bn | ' + us(AOP.end * .01), C.ok]].forEach((q, i) => kpi(sl, 0.5 + i * 3.115, 6.2, 3.0, 0.8, q[0], q[1], q[2], q[3], { vf: 17, df: 7.5, dh: 0.25, lf: 8 })); }
'''
s = s[:i] + newr + s[j:]
wr('pp_c.js', s)
# close-out row text lives in pp_c.js slide 19
s = rd('pp_c.js')
s = sub(s, "`${sg(AOP.def)} GWh of major-customer reductions are already in the AOP.`", "`${sg(AOP.com)} GWh of commercial load reductions are already in the AOP, ${sg(AOP.def)} from major customers.`")
wr('pp_c.js', s)

# ---------------- pp_lib.js: position map
s = rd('pp_lib.js')
s = sub(s, "const OLD2NEW = { 1: 1, 12: 2, 5: 3, 3: 4, 4: 5, 6: 6, 7: 7, 8: 8, 10: 9, 11: 10, 13: 11, 14: 12, 15: 13, 17: 14, 18: 15, 2: 16, 19: 17 };", "const OLD2NEW = { 1: 1, 12: 2, 5: 3, 3: 4, 4: 5, 6: 6, 7: 7, 8: 8, 20: 9, 21: 10, 13: 11, 14: 12, 15: 13, 17: 14, 22: 15, 18: 16, 2: 17, 19: 18 };")
wr('pp_lib.js', s)
# ---------------- pp_post.py: order of the built slides
s = rd('pp_post.py')
s = re.sub(r"ORDER = \[[^\]]*\]", "ORDER = [1, 12, 5, 3, 4, 6, 7, 8, 20, 21, 13, 14, 15, 17, 22, 18, 2, 19]", s)
s = re.sub(r"DROP = \[[^\]]*\]", "DROP = [9, 10, 16]", s)
s = s.replace("assert len(ids) == 19, len(ids)", "assert len(ids) == 22, len(ids)")
wr('pp_post.py', s)
print('stage 3 applied')
