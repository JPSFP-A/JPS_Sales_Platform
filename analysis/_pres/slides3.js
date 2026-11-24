/* ---------- history slides: actuals stop at September 2026 ---------- */
const CUTM = 9, pad2 = m => String(m).padStart(2, '0');
const cbs = y => Array.from({ length: y === 2026 ? 9 : 12 }, (_, i) => D.carib[`${y}-${pad2(i + 1)}`]);
const CB = { y24: cbs(2024), y25: cbs(2025), y26: cbs(2026) };
const ytdC = (c, y) => sum(D.cls[c][y].slice(0, CUTM)), ytdCb = y => sum(CB[y].slice(0, CUTM)), ytdT = y => sum(D.tot[y].slice(0, CUTM));
const g = (a, b) => (a / b - 1) * 100;
const SRC = t => `<div class="small" style="font-size:15px;line-height:1.35;margin-top:8px"><b style="color:var(--ink)">Sources:</b> ${t}</div>`;

/* three years */
slide({
  kick: 'Underlying performance: three years to September', title: () => `January to September: 2025 ${pc(g(ytdT('y25'), ytdT('y24')))} on 2024, 2026 <em>${pc(g(ytdT('y26'), ytdT('y25')))}</em> on 2025`, min: 1, sound: 'off',
  notes: '2025 was growing before the storm. January to September 2025 was about 1% above 2024. <b>2026 started weak: Q1 2026 was 92.3 GWh, 11.4%, below Q1 2025 as the country was still recovering from the hurricane. The gap narrowed to 2.2% in Q2 and 1.0% in Q3.</b> Over the nine months 2026 is down 4.7% on 2025, mostly the storm and RT70. <b>Q2 2025 is lower because of cooler weather and the Caribbean Cement maintenance shutdown. Q3 2025 is higher because Hurricane Beryl depressed the Q3 2024 base and the cement shutdown moved out of Q3.</b> <b>Caribbean Cement is carved out of RT50</b> because the storm did not hit it and it rose 16% in 2026. It is about a third of RT50 and would hide the decline in the rest of the class. 2024 includes prepaid from the monthly prepaid transaction reports, so the three years are on the same basis. <b>Hospitality is down 48.6 GWh, 25%, and Alcoa 10.0 GWh, 15%, which together are about half of the 120.6 GWh fall. Everything else is down 3.3%.</b> Alcoa timing is lumpy: its July 2025 bill was nearly zero and August 2025 double, and from August 2026 it buys almost nothing from the grid.',
  render(bd) {
    const o3 = FY.y26 - ytdT('y26'), p3 = sum(D.tot.y25.slice(9));
    const kp = h('div', { class: 'row', style: 'margin-bottom:18px' }, bd);
    [['FY2025 actual', f1(FY.y25), 'GWh', ''], ['FY2026 expected', f1(FY.y26), 'GWh', pc(g(FY.y26, FY.y25)) + ' on 2025', 'y'], ['Jan to Sep 2025', pc(g(ytdT('y25'), ytdT('y24'))), '', 'on 2024, before the storm', 'g'], ['Jan to Sep 2026', pc(g(ytdT('y26'), ytdT('y25'))), '', f1(ytdT('y26')) + ' vs ' + f1(ytdT('y25')) + ' GWh', 'n'], ['Oct to Dec 2026', f1(o3), 'GWh', 'forecast, ' + pc(g(o3, p3), 0) + ' on the storm quarter']].forEach((q, i) => h('div', { class: 'kpi rise ' + (q[4] || ''), style: `animation-delay:${i * .1}s;padding:12px 18px 12px 24px` }, kp, `<div class="l" style="font-size:16px">${q[0]}</div><div class="v" style="font-size:40px">${q[1]}<small>${q[2]}</small></div><div class="d" style="font-size:17px">${q[3] || '&nbsp;'}</div>`));
    const cw = h('div', { class: 'abs card', style: 'left:0;top:150px;width:900px;padding:10px 10px 0' }, bd);
    const lc = lineChart(cw, { w: 880, h: 470, n: 12, xl: MON, y: [150, 350, 50], m: { l: 56, r: 56, t: 40, b: 42 }, series: [{ name: '2024', color: '#A9B5C4', vals: D.tot.y24, w: 3 }, { name: '2025', color: C.mut, vals: y25, w: 4 }, { name: '2026, actual to September then forecast', color: C.c, vals: y26, w: 5, dashFrom: 8, dots: [8] }] });
    S('text', { x: 14, y: 26, style: 'font-size:18px;font-weight:700;letter-spacing:.06em;text-transform:uppercase' }, lc.over, 'Billed sales by month, GWh'); lc.play(3);
    [['2024', D.tot.y24[11], '#8A97A8', 16], ['2025', y25[11], C.mut, 6], ['2026', y26[11], C.c, -8]].forEach(([n, v, col, dy]) => S('text', { x: lc.X(11) + 10, y: lc.Y(v) + dy, style: `font-size:18px;font-weight:700;fill:${col}` }, lc.over, n));
    // small labels for the two quarters
    const qd = (m0, m1) => [sum(y25.slice(m0, m1)) - sum(D.tot.y24.slice(m0, m1)), g(sum(y25.slice(m0, m1)), sum(D.tot.y24.slice(m0, m1)))];
    const [dq2, pq2] = qd(3, 6), [dq3, pq3] = qd(6, 9);
    [[0, 2, C.neg, 'Q1', 0, null], [3, 5, C.y, 'Q2', 128, [`Q2 2025: ${nf(-dq2, 1)} GWh (${nf(-pq2, 1)}%) below Q2 2024`, 'Cooler weather: days about 0.5°C, nights 0.8°C lower', 'Plus Caribbean Cement maintenance shutdown (13.3 GWh)']], [6, 8, C.c, 'Q3', 508, [`Q3 2025: ${nf(dq3, 1)} GWh (+${nf(pq3, 1)}%) above Q3 2024`, 'Hurricane Beryl depressed the Q3 2024 base', 'Cement shutdown moved from Q3 2024 to Q2 2025 (10.4 GWh)']]].forEach(([a, b, col, nm, x0, lines]) => {
      const bx = lc.X(a) - 20, bw = lc.X(b) - lc.X(a) + 40;
      S('rect', { x: bx, y: 40, width: bw, height: 388, fill: col, opacity: .1, rx: 6 }, lc.over); S('text', { x: bx + bw / 2, y: 424, 'text-anchor': 'middle', style: `font-size:16px;font-weight:700;fill:${col}` }, lc.over, nm);
      if (!lines) return; const gl = S('g', {}, lc.over); S('rect', { x: x0, y: 46, width: 372, height: 66, rx: 6, fill: '#fff', stroke: col, 'stroke-width': 1.5 }, gl);
      lines.forEach((t, i) => S('text', { x: x0 + 8, y: 63 + i * 18, style: `font-size:${i ? 12.5 : 14}px;font-weight:${i ? 400 : 700};fill:${i === 2 ? C.mut : '#062552'}` }, gl, t));
    });
    { const q1 = (a, b) => [sum(y26.slice(a, b)) - sum(y25.slice(a, b)), g(sum(y26.slice(a, b)), sum(y25.slice(a, b)))]; const [d1, p1] = q1(0, 3), [, p2b] = q1(3, 6), [, p3b] = q1(6, 9);
      h('div', { class: 'abs card', style: 'left:0;top:655px;width:900px;height:110px;padding:12px 20px;background:var(--call);border-color:var(--neg)' }, bd, `<div style="font-size:21px;line-height:1.4;color:#2B3C55"><b style="color:var(--ink)">2026 against 2025.</b> Q1 2026 was ${nf(-d1, 1)} GWh (${nf(-p1, 1)}%) below Q1 2025, the residual impact of Hurricane Melissa as the country recovers. The gap narrowed to ${nf(-p2b, 1)}% in Q2 and ${nf(-p3b, 1)}% in Q3.</div>`); }
    const tw = h('div', { class: 'abs card', style: 'left:940px;top:150px;width:800px;padding:14px 20px' }, bd, '<h4>January to September by class, GWh</h4>');
    const rows = [['RT10 residential', ytdC('RT10', 'y24'), ytdC('RT10', 'y25'), ytdC('RT10', 'y26')], ['RT20 small commercial', ytdC('RT20', 'y24'), ytdC('RT20', 'y25'), ytdC('RT20', 'y26')], ['RT40 commercial', ytdC('RT40', 'y24'), ytdC('RT40', 'y25'), ytdC('RT40', 'y26')], ['RT50 ex Caribbean Cement', ytdC('RT50', 'y24') - ytdCb('y24'), ytdC('RT50', 'y25') - ytdCb('y25'), ytdC('RT50', 'y26') - ytdCb('y26')], ['Caribbean Cement (RT50)', ytdCb('y24'), ytdCb('y25'), ytdCb('y26')], ['RT60 street lighting', ytdC('RT60-ST', 'y24'), ytdC('RT60-ST', 'y25'), ytdC('RT60-ST', 'y26')], ['RT70 industrial', ytdC('RT70', 'y24'), ytdC('RT70', 'y25'), ytdC('RT70', 'y26')]];
    let t = '<table class="t tight" style="font-size:17px"><tr><th>Class</th><th>2024</th><th>2025</th><th>2026</th><th>25 v 24</th><th>26 v 25</th></tr>';
    rows.forEach(r => { const a = g(r[2], r[1]), b = g(r[3], r[2]); t += `<tr${r[0].startsWith('Carib') ? ' style="background:var(--call)"' : ''}><td>${r[0]}</td><td>${f1(r[1])}</td><td>${f1(r[2])}</td><td>${f1(r[3])}</td><td class="${a < 0 ? 'neg' : 'pos'}">${pc(a)}</td><td class="${b < 0 ? 'neg' : 'pos'}">${pc(b)}</td></tr>`; });
    const T4 = ytdT('y24'), T5 = ytdT('y25'), T6 = ytdT('y26'); t += `<tr class="tot"><td>Total</td><td>${f1(T4)}</td><td>${f1(T5)}</td><td>${f1(T6)}</td><td>${pc(g(T5, T4))}</td><td>${pc(g(T6, T5))}</td></tr>`;
    // where the decline sits: hospitality, Alcoa and Caribbean Cement broken out, everything else together
    const HB = D.brk.hot, AB = D.brk.alc, mrows = [['Hospitality (hotels, RT40 to RT70)', HB.y24, HB.y25, HB.y26], ['Alcoa', AB.y24, AB.y25, AB.y26], ['Caribbean Cement', ytdCb('y24'), ytdCb('y25'), ytdCb('y26')], ['Everything else', T4 - HB.y24 - AB.y24 - ytdCb('y24'), T5 - HB.y25 - AB.y25 - ytdCb('y25'), T6 - HB.y26 - AB.y26 - ytdCb('y26')]];
    t += '<tr><td colspan="6" style="text-align:left;padding-top:12px;font-size:15px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--mut);border-bottom:2px solid var(--line)">Where the total sits</td></tr>';
    mrows.forEach(r => { const a = g(r[2], r[1]), b = g(r[3], r[2]); t += `<tr${r[0].startsWith('Hosp') || r[0] === 'Alcoa' ? ' style="background:var(--call)"' : ''}><td>${r[0]}</td><td>${f1(r[1])}</td><td>${f1(r[2])}</td><td>${f1(r[3])}</td><td class="${a < 0 ? 'neg' : 'pos'}">${pc(a)}</td><td class="${b < 0 ? 'neg' : 'pos'}">${pc(b)}</td></tr>`; });
    t += '</table>';
    h('div', {}, tw, t);
    h('div', { class: 'small', style: 'margin-top:10px;font-size:16px' }, tw, 'Platform basis, EV44 included in all three years. 2024 includes prepaid, taken from the monthly prepaid transaction reports (about 24.6 GWh for the year, with unassigned prepaid counted in RT10). Caribbean Cement, hospitality and Alcoa are broken out because the storm, the Alcoa turbine and the cement shutdown would otherwise hide the rest of the book.');
  }
});

/* RT10 consumption bands */
const BAND_ORDER = ['<150', '150>350', '350>550', '550>750', '750>950', 'over 950', 'Zero', '<Zero'];
const BAND_LBL = { '<150': 'Under 150 kWh', '150>350': '150 to 350', '350>550': '350 to 550', '550>750': '550 to 750', '750>950': '750 to 950', 'over 950': 'Over 950', 'Zero': 'Zero consumption', '<Zero': 'Net exporters (negative)' };
const bandKwh = (y, b) => sum(Array.from({ length: CUTM }, (_, i) => (D.bands[`${y}-${pad2(i + 1)}`][b] || [0, 0])[0])) / 1e6;
const bandCust = (y, b) => sum(Array.from({ length: CUTM }, (_, i) => (D.bands[`${y}-${pad2(i + 1)}`][b] || [0, 0])[1])) / CUTM;
slide({
  kick: 'How we got here: residential by consumption band', title: () => `RT10 is losing the middle: <em>150 to 350 kWh down ${nf(Math.abs(g(bandKwh(2026, '150>350'), bandKwh(2025, '150>350'))), 1)}%</em>`, min: 1.25, sound: 'off',
  notes: 'Residential RT10 by monthly consumption band, January to September 2026 against 2025. Read the volume change by band and the customer change by band together. <b>The 150 to 350 band is the big loser, down 6.3% in volume and 6.5% in customers, about 12,600 customers fewer. The upper bands, 550 to 950 kWh, grew 4 to 6%, and premises billed at zero kWh are up 36%, about 18,500 more.</b> The zero group is storm-damaged or vacant premises, and it is the upside if they return. The loss in the middle is solar and efficiency. The forecast carries it as load decline and bucket migration in the bridge.',
  render(bd) {
    const rows = BAND_ORDER.map(b => ({ b, k25: bandKwh(2025, b), k26: bandKwh(2026, b), c25: bandCust(2025, b), c26: bandCust(2026, b) }));
    const tw = h('div', { class: 'abs card', style: 'left:0;top:0;width:1060px;padding:16px 22px' }, bd, '<h4>RT10 by monthly consumption band, January to September</h4>');
    let t = '<table class="t" style="font-size:19px"><tr><th>Band</th><th>GWh 2025</th><th>GWh 2026</th><th>Change</th><th>Avg customers 2025</th><th>2026</th><th>Change</th></tr>';
    rows.forEach(r => { const a = r.k25 ? g(r.k26, r.k25) : null, b = r.c25 ? g(r.c26, r.c25) : null; t += `<tr><td>${BAND_LBL[r.b]}</td><td>${r.b === 'Zero' ? '0.0' : f1(r.k25)}</td><td>${r.b === 'Zero' ? '0.0' : f1(r.k26)}</td><td class="${a == null ? '' : a < 0 ? 'neg' : 'pos'}">${a == null ? '' : pc(a)}</td><td>${nf(r.c25, 0)}</td><td>${nf(r.c26, 0)}</td><td class="${b < 0 ? 'neg' : 'pos'}">${pc(b)}</td></tr>`; });
    const K5 = sum(rows.map(r => r.k25)), K6 = sum(rows.map(r => r.k26)); t += `<tr class="tot"><td>RT10 total</td><td>${f1(K5)}</td><td>${f1(K6)}</td><td>${pc(g(K6, K5))}</td><td>${nf(sum(rows.map(r => r.c25)), 0)}</td><td>${nf(sum(rows.map(r => r.c26)), 0)}</td><td>${pc(g(sum(rows.map(r => r.c26)), sum(rows.map(r => r.c25))))}</td></tr></table>`;
    h('div', {}, tw, t);
    h('div', { class: 'small', style: 'margin-top:6px;font-size:15px' }, tw, 'Platform RT10 including prepaid. Zero counts premises billed at zero kWh. Net exporters send more to the grid than they draw in the month. Customers are monthly averages.');
    // bars: kWh change and customer change by band
    const cw = h('div', { class: 'abs card', style: 'left:1100px;top:0;width:640px;padding:14px 18px' }, bd, '<h4>Change on 2025, by band</h4>');
    const svg = S('svg', { viewBox: '0 0 600 500', width: 600, height: 500 }, cw); const x0 = 300, sc = 250 / 30;
    S('line', { x1: x0, x2: x0, y1: 20, y2: 480, stroke: 'rgba(6,37,82,.35)' }, svg);
    S('text', { x: x0 - 8, y: 14, 'text-anchor': 'end', style: 'font-size:16px;font-weight:700;fill:' + C.ink }, svg, 'kWh'); S('text', { x: x0 + 8, y: 14, style: 'font-size:16px;font-weight:700;fill:' + C.c }, svg, 'Customers');
    rows.filter(r => r.b !== 'Zero' && r.b !== '<Zero').concat(rows.filter(r => r.b === 'Zero')).forEach((r, i) => {
      const y = 30 + i * 66, a = g(r.k26, r.k25), b = g(r.c26, r.c25);
      S('text', { x: x0, y: y + 62, 'text-anchor': 'middle', style: 'font-size:16px;font-weight:700;fill:' + C.ink }, svg, BAND_LBL[r.b]);
      if (r.b !== 'Zero') { const w = clamp(Math.abs(a), 0, 30) * sc; const bar = S('rect', { x: a < 0 ? x0 - 1 : x0, y: y + 4, width: 0, height: 18, rx: 3, fill: a < 0 ? C.neg : C.b }, svg); const tx = S('text', { y: y + 19, style: `font-size:16px;font-weight:700;fill:${a < 0 ? C.neg : C.b}` }, svg, ''); tween(1, k => { bar.setAttribute('width', w * k); if (a < 0) bar.setAttribute('x', x0 - w * k); tx.setAttribute('x', a < 0 ? x0 - w * k - 6 : x0 + w * k + 6); tx.setAttribute('text-anchor', a < 0 ? 'end' : 'start'); tx.textContent = pc(a * k); }, { delay: .2 + i * .1 }); }
      const w2 = clamp(Math.abs(b), 0, 30) * sc; const bar2 = S('rect', { x: x0, y: y + 26, width: 0, height: 18, rx: 3, fill: b < 0 ? C.neg : C.c }, svg); const tx2 = S('text', { y: y + 41, style: `font-size:16px;font-weight:700;fill:${b < 0 ? C.neg : C.c}` }, svg, ''); tween(1, k => { bar2.setAttribute('width', w2 * k); if (b < 0) bar2.setAttribute('x', x0 - w2 * k); tx2.setAttribute('x', b < 0 ? x0 - w2 * k - 6 : x0 + w2 * k + 6); tx2.setAttribute('text-anchor', b < 0 ? 'end' : 'start'); tx2.textContent = pc(b * k); }, { delay: .3 + i * .1 });
    });
    // index lines under the table
    const lw = h('div', { class: 'abs card', style: 'left:0;top:548px;width:1060px;padding:6px 10px 0' }, bd);
    const idx = b => { const s = []; for (let y = 2025; y <= 2026; y++) for (let m = 1; m <= (y === 2026 ? 9 : 12); m++) s.push((D.bands[`${y}-${pad2(m)}`][b] || [0, 0])[1]); return s.map(v => v / s[0] * 100); };
    const lab = []; for (let y = 25; y <= 26; y++) for (let m = 1; m <= (y === 26 ? 9 : 12); m++) lab.push(m === 1 ? MON[0] + ' ' + y : m % 3 === 1 ? MON[m - 1] : '');
    const lc = lineChart(lw, { w: 1040, h: 190, n: lab.length, xl: lab, y: [60, 300, 80], fmt: v => v, tfmt: v => nf(v, 0), m: { l: 52, r: 120, t: 28, b: 30 }, series: [{ name: 'Under 150 kWh customers', color: C.c, vals: idx('<150'), w: 4 }, { name: 'Zero consumption customers', color: C.mut, vals: idx('Zero'), w: 4 }, { name: 'Net exporter customers', color: C.y, vals: idx('<Zero'), w: 4 }] });
    S('text', { x: 14, y: 22, style: 'font-size:17px;font-weight:700;letter-spacing:.06em;text-transform:uppercase' }, lc.over, 'Customers by group, January 2025 = 100'); lc.play(2.6);
    [['<150', C.c, 'Under 150'], ['Zero', C.mut, 'Zero'], ['<Zero', C.y, 'Exporters']].forEach(([b, col, n]) => { const v = idx(b); S('text', { x: lc.X(lab.length - 1) + 8, y: lc.Y(v[v.length - 1]) + 6, style: `font-size:17px;font-weight:700;fill:${col}` }, lc.over, n); });
  }
});

