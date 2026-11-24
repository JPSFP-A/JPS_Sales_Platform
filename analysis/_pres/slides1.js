/* ---------- derived numbers (all from D) ---------- */
const BR = D.bridge, FY = { y25: D.fy.y25, y26: D.fy26_out, y27: D.fy.y27 };
const drv = k => sum(CLS.map(c => BR[c][k]));
const UND = ['Customer acquisition', 'Prepaid', 'Bucket migration', 'Load decline', 'EV chargers', 'Growth', 'Expansions', 'Pipeline customers'];
const defBy = {}; D.def.forEach(r => defBy[r.c] = (defBy[r.c] || 0) + r.chg);
const defTotal = sum(D.def.map(r => r.chg));
const runEx = {}, runDef = {}; CLS.forEach(c => { runDef[c] = (defBy[c] || 0) - BR[c]['Defections and self-generation']; runEx[c] = BR[c]['Run rate against FY2026'] - runDef[c]; });
const MAPPED = {}; CLS.forEach(c => MAPPED[c] = { storm: runEx[c] + BR[c]['Hotel recovery'], und: sum(UND.map(k => BR[c][k])), temp: BR[c]['Weather'], sol: BR[c]['Solar and net billing'], def: defBy[c] || 0, oth: BR[c]['Planned outages and other'] });
const LINES = [['und', 'Underlying demand'], ['temp', 'Temperature'], ['sol', 'Residential solar'], ['def', 'Commercial defection'], ['oth', 'Other commercial change'], ['storm', 'Storm normalisation']];
const CUR = {}; LINES.forEach(([k]) => CUR[k] = sum(CLS.map(c => MAPPED[c][k])));
const AOP = { base: 3299.7, end: 3439.5, und: 83.6, temp: 7.1, sol: -5.1, def: -71.4, oth: -14.7, com: -86.1, storm: 140.3 };
const moveTotal = FY.y27 - FY.y26, curRound = moveTotal - sum(LINES.map(([k]) => CUR[k]));
const sumP = (a, f) => sum(a.map(f));
const y25 = D.tot.y25, y26 = D.tot.y26, y27 = D.tot.y27;
const ytd26 = sum(y26.slice(0, 10)), ytd25 = sum(y25.slice(0, 10));
const PAR = D.parish, PN = Object.keys(PAR);
const WEST = ['Westmoreland', 'St. Elizabeth', 'Hanover', 'Trelawny', 'St. James'];

/* ---------- 1 cover ---------- */
slide({
  kick: 'JPS | Financial Planning | November 2026', title: '2027 sales outlook<br><em>the recovery year</em>', min: .5, sound: 'off',
  notes: 'Start with the number: <b>3,439.5 GWh in 2027, up 139.8 GWh (+4.2%) on the 2026 expected of 3,299.7</b>. Storm recovery drives most of it and defections take back about 71 GWh. We start with the storm, then the three years to September, the lines inside the AOP, the risks and opportunities, the forecast, and close with the measures we track and who owns them. Only mention the sound and notes controls if someone asks.',
  render(bd, el) {
    el.querySelector('.ttl').style.cssText = 'font-size:104px;line-height:1.02;max-width:900px'; el.querySelector('.hd').style.marginTop = '80px';
    h('div', { class: 'abs rise', style: 'left:0;top:0' }, bd, `<div style="font-size:24px;letter-spacing:.14em;color:var(--mut);text-transform:uppercase;font-weight:600">2027 AOP</div><div id="big" style="font-size:190px;font-weight:700;line-height:1;color:var(--c);font-variant-numeric:tabular-nums;letter-spacing:-.02em">0.0</div><div style="font-size:34px;color:#2B3C55;margin-top:6px">GWh billed sales, <b style="color:#062552">${sg(moveTotal)} GWh</b> on 2026 expected of ${f1(FY.y26)}</div>`);
    count($('#big', bd), FY.y27, 2.4, { d: 1 });
    const row = h('div', { class: 'abs row', style: 'left:0;top:330px;width:880px' }, bd);
    [['2025 actual', f1(FY.y25), ''], ['2026 expected', f1(FY.y26), pc((FY.y26 / FY.y25 - 1) * 100) + ' on 2025'], ['2027 AOP', f1(FY.y27), pc((FY.y27 / FY.y26 - 1) * 100) + ' on 2026']].forEach((q, i) => h('div', { class: 'kpi rise' + (i == 2 ? ' y' : ''), style: `animation-delay:${.6 + i * .15}s;padding:16px 20px` }, row, `<div class="l">${q[0]}</div><div class="v" style="font-size:40px">${q[1]}</div><div class="d">${q[2] || '&nbsp;'}</div>`));
    const mw = h('div', { class: 'abs', style: 'left:860px;top:-330px' }, bd); const mp = drawMap(mw, { w: 900, fill: () => 'rgba(20,64,122,0)' });
    const names = Object.keys(mp.cells); names.forEach((n, i) => { const p = mp.cells[n].p; tween(1.1, k => { p.setAttribute('fill', rgb([lerp(8, 18 + (i % 4) * 8, k), lerp(26, 72 + (i % 5) * 9, k), lerp(52, 128 + (i % 3) * 14, k)])); p.setAttribute('opacity', k); }, { delay: .2 + i * .09 }); });
    const dot = S('circle', { cx: MAP.places.Kingston[0], cy: MAP.places.Kingston[1], r: 6, fill: C.y }, mp.svg); const ring = S('circle', { cx: MAP.places.Kingston[0], cy: MAP.places.Kingston[1], r: 6, fill: 'none', stroke: C.y, 'stroke-width': 3 }, mp.svg);
    tween(2.2, k => { ring.setAttribute('r', 6 + 60 * k); ring.setAttribute('opacity', 1 - k); }, { ease: ease.lin, done: function again() { tween(2.2, k => { ring.setAttribute('r', 6 + 60 * k); ring.setAttribute('opacity', 1 - k); }, { ease: ease.lin, done: again }); } });
    h('div', { class: 'abs pill', style: 'left:900px;top:40px' }, bd, 'Arrow keys to move, S sound, N talk track, F full screen'); h('div', { class: 'abs small', style: 'left:0;top:520px;width:900px' }, bd, 'Actuals run to September 2026, with 2024 and 2025 for comparison. The forecast is the August forecast in the 2027 AOP, updated for the September close.');
  }
});

/* ---------- 2 hurricane ---------- */
slide({
  kick: 'Storm normalisation: 28 October 2025', title: () => `Hurricane Melissa took monthly sales from <em>${f1(y25[9])}</em> to <em>${f1(y25[10])}</em> GWh`, min: 1.25, sound: 'hurricane', replay: true,
  notes: 'Melissa is why 2026 and 2027 look the way they do. Billed sales dropped from 289 GWh in October 2025 to 185 GWh in November, <b>36% in one month</b>. Melissa came ashore at New Hope in Westmoreland around 1 pm Eastern time (noon in Jamaica) on 28 October as a Category 5 with 185 mph winds, then crossed Westmoreland, St James and Trelawny and left by the north coast. The five western parishes took the worst of it. That lower base is what the 2027 recovery is measured against. Press S before this slide if you want the wind, rain and thunder.',
  render(bd) {
    const pn = h('div', { class: 'abs', style: 'left:0;top:0;width:1040px;height:600px;border-radius:22px;overflow:hidden;background:radial-gradient(900px 500px at 55% 30%,#123564,#06142A 70%);box-shadow:0 4px 18px rgba(6,37,82,.3)' }, bd); const mw = h('div', { style: 'position:absolute;left:-30px;top:30px' }, pn); const vb = [-330, -10, 1290, 640];
    const mp = drawMap(mw, { w: 1100, vb, fill: () => '#1a3f6c', labels: true, lsz: 15, lblc: '#fff', lbls: 'rgba(3,10,24,.55)' });
    h('div', { style: 'position:absolute;left:26px;top:20px;font-size:18px;letter-spacing:.08em;text-transform:uppercase;color:#7FB6E0;font-weight:700' }, pn, 'Hurricane Melissa, track over Jamaica');
    const sr = $('#stage').getBoundingClientRect(), pr = pn.getBoundingClientRect(), ssc = sr.width / 1920; const reg = [(pr.left - sr.left) / ssc, (pr.top - sr.top) / ssc, pr.width / ssc, pr.height / ssc]; Rain.region(reg); flashReg = reg;
    // ocean rings
    const og = S('g', {}, mp.svg); mp.svg.insertBefore(og, mp.svg.firstChild.nextSibling);
    for (let i = 1; i <= 4; i++) S('circle', { cx: 400, cy: 200, r: 160 * i + 150, fill: 'none', stroke: 'rgba(39,194,238,.07)', 'stroke-width': 2 }, og);
    const st = S('g', {}, mp.svg); const df = S('defs', {}, st); const rg = S('radialGradient', { id: 'hgr' }, df); S('stop', { offset: '0%', 'stop-color': '#fff', 'stop-opacity': .0 }, rg); S('stop', { offset: '28%', 'stop-color': '#fff', 'stop-opacity': .55 }, rg); S('stop', { offset: '100%', 'stop-color': '#9fc4ee', 'stop-opacity': 0 }, rg);
    const ff = S('filter', { id: 'hbl' }, df); S('feGaussianBlur', { stdDeviation: 3.5 }, ff);
    const eye = S('g', { opacity: 0 }, st), spin = S('g', {}, eye); S('circle', { r: 150, fill: 'url(#hgr)' }, spin);
    for (let a = 0; a < 5; a++) { let d = ''; for (let j = 0; j <= 26; j++) { const th = j / 26 * 2.6, r = 22 + th * 46, an = a * 1.2566 + th * 1.05; d += (j ? 'L' : 'M') + (Math.cos(an) * r).toFixed(1) + ',' + (Math.sin(an) * r).toFixed(1); } S('path', { d, fill: 'none', stroke: '#fff', 'stroke-width': 16, opacity: .2, filter: 'url(#hbl)', 'stroke-linecap': 'round' }, spin); S('path', { d, fill: 'none', stroke: '#fff', 'stroke-width': 3.5, opacity: .75, 'stroke-linecap': 'round' }, spin); }
    S('circle', { r: 15, fill: '#06142A', stroke: '#fff', 'stroke-width': 2.5 }, eye);
    // NHC positions (lon, lat): approach from the south, landfall at New Hope, Westmoreland, then north-northeast and northeast off the Trelawny coast
    const ll2xy = ([lo, la]) => [414.1638 * lo - 1.317446 * la + 32517.3966, .490014 * lo - 442.787585 * la + 8255.5483];
    const APP = [[-78.4, 16.9], [-78.3, 17.2], [-77.97, 17.9], [-78.02, 18.1]].map(ll2xy), EXI = [[-78.02, 18.1], [-77.85, 18.28], [-77.62, 18.48], [-77.2, 18.8], [-76.7, 19.3]].map(ll2xy);
    const along = (pts, u) => { const sg_ = pts.slice(1).map((p, i) => Math.hypot(p[0] - pts[i][0], p[1] - pts[i][1])), tot = sg_.reduce((a, b) => a + b, 0); let d = clamp(u, 0, 1) * tot, i = 0; while (i < sg_.length - 1 && d > sg_[i]) { d -= sg_[i]; i++; } const f = sg_[i] ? d / sg_[i] : 0; return [lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f)]; };
    const pos = t => t < .62 ? along(APP, t / .62) : along(EXI, (t - .62) / .38);
    // right panel
    const rp = h('div', { class: 'abs', style: 'left:1080px;top:0;width:660px' }, bd);
    const kp = h('div', { class: 'row', style: 'margin-bottom:14px' }, rp);
    const k1 = h('div', { class: 'kpi', style: 'padding:14px 20px' }, kp, `<div class="l">October 2025</div><div class="v">${f1(y25[9])}<small>GWh</small></div>`);
    const k2 = h('div', { class: 'kpi n', style: 'padding:14px 20px' }, kp, `<div class="l">November 2025</div><div class="v" id="nv">${f1(y25[9])}<small>GWh</small></div>`);
    const lc = lineChart(h('div', { class: 'card', style: 'padding:14px 10px 6px' }, rp), { w: 620, h: 400, n: 12, xl: MON, y: [150, 350, 50], series: [{ name: '2024', color: '#A9B5C4', vals: D.tot.y24, w: 3 }, { name: '2025', color: C.c, vals: y25, w: 5, area: true }], m: { l: 56, r: 20, t: 30, b: 44 } });
    lc.reveal(0);
    const cal = S('g', { opacity: 0 }, lc.over); const cx = lc.X(10), cy = lc.Y(y25[10]);
    S('circle', { cx, cy, r: 9, fill: C.neg }, cal); S('text', { x: cx - 16, y: cy + 44, 'text-anchor': 'end', style: `font-size:34px;font-weight:700;fill:${C.neg}` }, cal, `${MN}${nf(y25[9] - y25[10], 0)} GWh`); S('text', { x: cx - 16, y: cy + 74, 'text-anchor': 'end', style: 'font-size:22px' }, cal, `${pc((y25[10] / y25[9] - 1) * 100, 0)} in a month`);
    h('div', { class: 'small', style: 'margin-top:14px' }, rp, `Western parishes carried the damage. Residential sales in <b style="color:#062552">Westmoreland and Hanover</b> are still below a year ago in September 2026 (Westmoreland ${pc(PAR['Westmoreland'].yoy[8], 0)}, Hanover ${pc(PAR['Hanover'].yoy[8], 0)}). The grey line is 2024, before the storm.`);
    h('div', { class: 'abs btn', style: 'left:0;top:630px' }, bd, '&#8635; Replay').onclick = () => go(cur);
    if (!Snd.on) h('div', { class: 'abs pill', style: 'left:150px;top:636px' }, bd, 'Press S for the storm audio');
    const T = 15, shake = () => { mw.style.transform = `translate(${(Math.random() - .5) * 10}px,${(Math.random() - .5) * 10}px)`; };
    tween(T, (k, t) => {
      const [x, y] = pos(t); eye.setAttribute('transform', `translate(${x},${y}) scale(${.75 + .35 * Math.sin(Math.min(t / .62, 1) * 1.57)})`); eye.setAttribute('opacity', clamp(t * 12, 0, 1) * clamp((1 - t) * 6, 0, 1));
      spin.setAttribute('transform', `rotate(${-t * 4200})`);
      const it = Math.exp(-Math.pow((t - .64) / .24, 2)); Rain.set(.08 + .92 * it); Snd.storm(it);
      lc.reveal(t < .62 ? t / .62 * (9 / 11) : 9 / 11 + (t - .62) / .38 * (2 / 11));
      if (t > .62 && t < .72) shake(); else if (t >= .72) mw.style.transform = '';
      if (t >= .62) { const q = clamp((t - .62) / .1, 0, 1); WEST.forEach((n, i) => mp.cells[n].p.setAttribute('fill', rgb(lerp3([26, 63, 108], [226, 88, 64], q * (1 - i * .12))))); cal.setAttribute('opacity', q); $('#nv').firstChild.textContent = f1(lerp(y25[9], y25[10], q)); }
    }, { ease: ease.lin, done: () => { Rain.set(.12); Snd.storm(.12); } });
    later(T * .6, () => { flash(.95); Snd.thunder(1); }); later(T * .66, () => { flash(.5); Snd.thunder(.8); }); later(T * .78, () => Snd.thunder(.6));
  }
});
function lerp3(a, b, t) { return a.map((v, i) => lerp(v, b[i], clamp(t, 0, 1))); }

/* ---------- 3 parish recovery ---------- */
slide({
  kick: 'Storm normalisation: residential recovery by parish', title: () => `The east is back above 2025. The west is <em>still down</em>`, min: 1.5, sound: 'breeze',
  notes: 'Play through the months. January and February 2026 were 12 to 15% below last year across the island. By May the east and centre are above last year. <b>In September Westmoreland is still 7.0% below, Hanover 4.9% and St Elizabeth 1.5%. St James, St Ann and Trelawny are level.</b> This is residential RT10 only, January to September. The gap that remains in the west is where the 2027 recovery volume sits.',
  render(bd) {
    const mw = h('div', { class: 'abs', style: 'left:0;top:0' }, bd); const vals = i => { const o = {}; PN.forEach(n => o[n] = PAR[n].yoy[i]); return o; };
    let mi = 0, prev = vals(0);
    const mp = drawMap(mw, { w: 1010, fill: () => '#24385a', labels: true, val: true, lsz: 15, hover: n => `<b>${n}</b><br>Residential (RT10), ${MON[mi]} 2026 vs 2025: ${pc(PAR[n].yoy[mi])}<br>Jan to Oct: ${pc(PAR[n].ytd)}` });
    const cap = h('div', { class: 'abs', style: 'left:10px;top:420px;font-size:30px;font-weight:600' }, bd, '');
    const mb = h('div', { class: 'abs row', style: 'left:0;top:480px;gap:10px' }, bd); const btn = [];
    MON.slice(0, 9).forEach((m, i) => { const b = h('div', { class: 'btn', style: 'padding:9px 16px' }, mb, m); b.onclick = () => { stopPlay(); set(i); }; btn.push(b); });
    const pl = h('div', { class: 'btn on', style: 'padding:9px 18px' }, mb, '&#9654; Play'); let timer = null; const stopPlay = () => { if (timer) { clearInterval(timer); timer = null; pl.innerHTML = '&#9654; Play'; } };
    pl.onclick = () => { if (timer) stopPlay(); else { if (mi >= 8) set(0); pl.innerHTML = '&#10074;&#10074; Pause'; timer = setInterval(() => { if (mi >= 8) { stopPlay(); return; } set(mi + 1); }, 1500); Q.push(() => clearInterval(timer)); } };
    // ranking
    const rk = h('div', { class: 'abs card', style: 'left:1060px;top:0;width:680px;height:520px;padding:18px 24px' }, bd, `<h4>Residential (RT10) vs same month 2025</h4>`); const rows = {}; const RH = 33;
    const rbox = h('div', { style: 'position:relative;height:' + (13 * RH) + 'px;margin-top:6px' }, rk);
    PN.forEach(n => { const r = h('div', { style: `position:absolute;left:0;right:0;height:${RH}px;display:flex;align-items:center;transition:top .6s ease;font-size:20px` }, rbox, `<div style="width:230px;color:#2B3C55">${n}</div><div style="flex:1;position:relative;height:18px"><div class="bz" style="position:absolute;top:0;height:18px;border-radius:4px;transition:all .6s ease"></div><div style="position:absolute;left:50%;top:-3px;bottom:-3px;width:1px;background:rgba(6,37,82,.3)"></div></div><div class="vl" style="width:92px;text-align:right;font-weight:700;font-variant-numeric:tabular-nums"></div>`); rows[n] = r; });
    const lc = lineChart(h('div', { class: 'abs card', style: 'left:1060px;top:535px;width:680px;padding:8px 8px 0' }, bd), { w: 660, h: 225, n: 9, xl: MON.slice(0, 9), y: [-20, 10, 10], fmt: v => v + '%', tfmt: v => pc(v), m: { l: 58, r: 22, t: 40, b: 36 }, series: [{ name: 'RT10, island', color: C.y, vals: D.cls.RT10.y26.slice(0, 9).map((v, i) => (v / D.cls.RT10.y25[i] - 1) * 100), w: 4.5, area: true }] });
    S('text', { x: 14, y: 26, style: 'font-size:19px;font-weight:600;letter-spacing:.08em;text-transform:uppercase' }, lc.over, 'RT10 island total'); lc.play(2.2);
    const mk = S('circle', { r: 9, fill: C.y, stroke: C.bg, 'stroke-width': 3 }, lc.over); const ser = D.cls.RT10.y26.slice(0, 9).map((v, i) => (v / D.cls.RT10.y25[i] - 1) * 100);
    function set(i) {
      const to = vals(i); mapTo(mp, prev, to, .7); prev = to; mi = i; btn.forEach((b, j) => b.classList.toggle('on', j === i)); mk.setAttribute('cx', lc.X(i)); mk.setAttribute('cy', lc.Y(ser[i]));
      const order = PN.slice().sort((a, b) => to[a] - to[b]); order.forEach((n, r) => { const el = rows[n]; el.style.top = r * RH + 'px'; const v = to[n], bz = $('.bz', el), w = Math.abs(v) / 30 * 50; bz.style.width = w + '%'; bz.style.left = v < 0 ? (50 - w) + '%' : '50%'; bz.style.background = divColor(v, 15); const vl = $('.vl', el); vl.textContent = pc(v); vl.style.color = v < 0 ? C.neg : C.c; });
      const w = WEST.map(n => to[n]); cap.innerHTML = `${['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September'][i]} 2026: island ${pc(ser[i])}, west ${pc(sum(w) / w.length)} (simple average of five parishes)`;
    }
    set(0); later(1.2, () => pl.onclick());
  }
});

/* ---------- 4 2026 landing ---------- */
slide({
  kick: '2026 landing', title: () => `2026 lands at <em>${f1(FY.y26)}</em> GWh, ${pc((FY.y26 / FY.y25 - 1) * 100)} on a storm-hit base`, min: 1.25, sound: 'off',
  notes: 'Year to date we are 4.1% below 2025 because the early months were storm-hit. October was 1.7% above, flattered because October 2025 ran a few billing days early. The full year ends 1% above because November and December 2025 were the storm months: we forecast 561 GWh for those two months against 412 a year ago. That is the same recovery effect that drives 2027.',
  render(bd) {
    const nd26 = FY.y26 - ytd26, nd25 = y25[10] + y25[11];
    const kp = h('div', { class: 'row', style: 'margin-bottom:22px' }, bd);
    [['FY2025 actual', f1(FY.y25), 'GWh', ''], ['FY2026 outlook', f1(FY.y26), 'GWh', pc((FY.y26 / FY.y25 - 1) * 100) + ' on 2025', 'y'], ['January to October', pc((ytd26 / ytd25 - 1) * 100), '', f1(ytd26) + ' vs ' + f1(ytd25) + ' GWh', 'n'], ['October', pc((y26[9] / y25[9] - 1) * 100), '', f1(y26[9]) + ' vs ' + f1(y25[9]) + ' GWh', 'g'], ['Nov and Dec forecast', f1(nd26), 'GWh', pc((nd26 / nd25 - 1) * 100, 0) + ' on ' + f1(nd25) + ' (storm months)']].forEach((q, i) => h('div', { class: 'kpi rise ' + (q[4] || ''), style: `animation-delay:${i * .1}s;padding:14px 20px` }, kp, `<div class="l">${q[0]}</div><div class="v" style="font-size:42px">${q[1]}<small>${q[2]}</small></div><div class="d" style="font-size:18px">${q[3] || '&nbsp;'}</div>`));
    const cw = h('div', { class: 'abs card', style: 'left:0;top:160px;width:960px;padding:12px 12px 2px' }, bd);
    const lc = lineChart(cw, { w: 930, h: 470, n: 12, xl: MON, y: [150, 350, 50], m: { l: 60, r: 70, t: 44, b: 46 }, series: [{ name: '2025 actual', color: C.mut, vals: y25, w: 4, dash: '' }, { name: '2026 actual, then forecast', color: C.c, vals: y26, w: 5, dashFrom: 9, dots: [9] }] });
    S('text', { x: 14, y: 28, style: 'font-size:19px;font-weight:600;letter-spacing:.08em;text-transform:uppercase' }, lc.over, 'Billed sales by month, GWh'); lc.play(3);
    S('text', { x: lc.X(11) + 12, y: lc.Y(y25[11]) + 6, style: `font-size:20px;fill:${C.mut}` }, lc.over, '2025'); S('text', { x: lc.X(11) + 12, y: lc.Y(y26[11]) + 6, style: `font-size:20px;fill:${C.c};font-weight:700` }, lc.over, '2026');
    const gp = S('path', { d: `M${lc.X(10)},${lc.Y(y25[10])}L${lc.X(11)},${lc.Y(y25[11])}L${lc.X(11)},${lc.Y(y26[11])}L${lc.X(10)},${lc.Y(y26[10])}Z`, fill: C.y, opacity: 0 }, lc.over); later(3, () => tween(1, k => gp.setAttribute('opacity', .22 * k)));
    S('text', { x: lc.X(10.5), y: lc.Y(300) - 4, 'text-anchor': 'middle', style: `font-size:19px;fill:${C.y};font-weight:600` }, lc.over, 'storm base');
    const hw = h('div', { class: 'abs card', style: 'left:1000px;top:160px;width:740px;height:520px' }, bd, '<h4>Year on year by rate class, 2026 vs 2025</h4>');
    const hg = heatGrid(hw, { w: 690, first: 90, cols: MON.slice(0, 10), rows: CLS.map(c => ({ l: c.replace('-ST', ''), vals: D.cls[c].y26.slice(0, 10).map((v, i) => (v / D.cls[c].y25[i] - 1) * 100) })), fmt: v => sg(v, 0) || '0', color: v => divColor(v, 20), cs: 15, tt: (ri, ci, v) => `<b>${CLS[ri].replace('-ST', '')} ${MON[ci]}</b><br>${pc(v)} vs 2025` });
    hg.play(.4); h('div', { class: 'small', style: 'margin-top:12px' }, hw, 'Blue is above 2025, red below. Percent, rounded. RT70 is the only class still falling at scale: the Alcoa refinery now generates its own power.');
    h('div', { class: 'abs txt', style: 'left:0;top:695px;width:1700px;font-size:23px' }, bd, `<b>Reading it:</b> the first half of 2026 carries the storm gap, the second half is back near 2025 levels. A forecast that starts from the second-half run rate and applies it to a full year is a 2027 that grows without any new demand at all.`);
  }
});

/* ---------- 5 bridge ---------- */
slide({
  kick: 'The forecast: 2026 to 2027 bridge', title: () => `+${nf(moveTotal)} GWh to <em>${f1(FY.y27)}</em>: recovery leads, defections take back ${nf(-CUR.def, 0)}`, min: 2, sound: 'off',
  notes: 'This is the AOP bridge, rebuilt on the latest numbers. <b>Storm normalisation is the largest line at +184, more than the whole movement, because defections take back 74.</b> Underlying demand adds 49. Toggle to the AOP slide to compare line by line: the AOP has 140 for storm and 84 for underlying, we have 184 and 49. Together they are within 9 GWh of each other.',
  render(bd) {
    let mode = 'cur'; const tb = h('div', { class: 'row', style: 'margin-bottom:6px' }, bd); const b1 = h('div', { class: 'btn on' }, tb, 'Current forecast: 3,284.5 to 3,448.0'), b2 = h('div', { class: 'btn' }, tb, 'AOP slide: 3,299.7 to 3,439.5');
    const box = h('div', { class: 'card', style: 'padding:6px 14px 0;margin-top:10px' }, bd); const note = h('div', { class: 'small', style: 'margin-top:12px' }, bd);
    const draw = () => {
      box.innerHTML = ''; stopAll(); const cur = mode === 'cur'; const g = cur ? CUR : AOP; const steps = [{ l: cur ? '2026\noutlook' : '2026\nexpected', v: cur ? FY.y26 : AOP.base, t: 'total', col: C.b }];
      LINES.forEach(([k, l]) => steps.push({ l: l.replace(' ', '\n').replace('Commercial\ndefection', 'Commercial\ndefection'), v: g[k], sub: cur ? `${nf(sumP(CLS, c => Math.abs(MAPPED[c][k])), 1)} GWh gross across classes` : 'From the 2027 AOP slide' }));
      if (cur && Math.abs(curRound) >= .05) steps.push({ l: 'Rounding', v: curRound, sub: 'Report cells are rounded to 0.1' });
      steps.push({ l: cur ? '2027\nforecast' : '2027\nAOP', v: cur ? FY.y27 : AOP.end, t: 'total', col: C.ink });
      const wf = waterfall(box, { w: 1690, h: 575, y: [3200, 3500], steps, m: { l: 24, r: 24, t: 56, b: 86 } }); wf.play(.1, .4);
      S('text', { x: 24, y: 24, style: 'font-size:17px' }, wf.svg, 'GWh. The axis starts at 3,200.');
      note.innerHTML = cur ? `Current forecast: ${f1(FY.y26)} to ${f1(FY.y27)} (${sg(moveTotal)}). Lines map the 14 report drivers to the six AOP lines; see the next slide for the mapping.` : 'AOP slide as published: 3,299.7 to 3,439.5 (+139.8). Storm normalisation +140.3 is the largest line.';
    };
    b1.onclick = () => { mode = 'cur'; b1.classList.add('on'); b2.classList.remove('on'); draw(); }; b2.onclick = () => { mode = 'aop'; b2.classList.add('on'); b1.classList.remove('on'); draw(); }; draw();
  }
});

/* ---------- 6 mapping ---------- */
slide({
  kick: 'How the drivers map to the AOP lines', title: () => `Fourteen model drivers fold into <em>six AOP lines</em>`, min: 1.25, sound: 'off',
  notes: 'Left is how the forecast is built, right is how the AOP shows it. Only one driver needs splitting: <b>the run rate against 2026 is +125.1 net, which is +167.7 of recovery to current levels and -42.6 of the step-down at the customers that defected</b>. Everything else maps one to one. The storm-versus-underlying split is an allocation: the run rate carries both.',
  render(bd) {
    const W = 1740, Hh = 765, svg = S('svg', { viewBox: `0 0 ${W} ${Hh}`, width: W, height: Hh }, bd);
    const L = [['Run rate against FY2026', drv('Run rate against FY2026'), 'storm'], ['Hotel recovery', drv('Hotel recovery'), 'storm']].concat(UND.map(k => [k, drv(k), 'und'])).concat([['Weather', drv('Weather'), 'temp'], ['Solar and net billing', drv('Solar and net billing'), 'sol'], ['Defections and self-generation', drv('Defections and self-generation'), 'def'], ['Planned outages and other', drv('Planned outages and other'), 'oth']]);
    const R = [['storm', 'Storm normalisation'], ['und', 'Underlying demand'], ['temp', 'Temperature'], ['sol', 'Residential solar'], ['def', 'Commercial defection'], ['oth', 'Other commercial change']];
    const ly = i => 20 + i * 50, ry = i => 10 + i * 120, lx = 470, rx = 1390, kw = .21; const rc = {};
    R.forEach(([k], i) => rc[k] = ry(i) + 52);
    const rib = []; const addRib = (i, tk, v, dash) => rib.push({ i, tk, v, dash });
    L.forEach(([n, v, tk], i) => { if (n === 'Run rate against FY2026') { addRib(i, 'storm', sum(CLS.map(c => runEx[c])), false); addRib(i, 'def', sum(CLS.map(c => runDef[c])), true); } else addRib(i, tk, v, false); });
    const rg = S('g', {}, svg); const paths = [];
    rib.forEach(r => { const y1 = ly(r.i) + 19, y2 = rc[r.tk], mx = (lx + rx) / 2; const p = S('path', { d: `M${lx},${y1}C${mx},${y1} ${mx},${y2} ${rx},${y2}`, fill: 'none', stroke: r.v < 0 ? C.neg : C.c, 'stroke-width': Math.max(3, Math.abs(r.v) * kw), opacity: .5, 'stroke-linecap': 'butt', ...(r.dash ? { 'stroke-dasharray': '14 8' } : {}) }, rg); const len = p.getTotalLength(); p.style.strokeDasharray = r.dash ? '14 8' : len; if (!r.dash) p.style.strokeDashoffset = len; paths.push({ p, len, dash: r.dash }); p.addEventListener('mousemove', ev => tip(ev, `<b>${L[r.i][0]}</b><br>${sg(r.v)} GWh to ${R.find(x => x[0] === r.tk)[1]}`)); p.addEventListener('mouseleave', tipOff); });
    L.forEach(([n, v], i) => { const g = S('g', {}, svg); S('rect', { x: 0, y: ly(i), width: lx - 6, height: 38, rx: 8, fill: 'rgba(6,37,82,.06)', stroke: 'rgba(6,37,82,.12)' }, g); S('text', { x: 16, y: ly(i) + 26, style: 'font-size:21px;fill:#2B3C55' }, g, n === 'Run rate against FY2026' ? 'Run rate against FY2026 (net)' : n); S('text', { x: lx - 20, y: ly(i) + 27, 'text-anchor': 'end', style: `font-size:22px;font-weight:700;fill:${v < 0 ? C.neg : C.c}` }, g, sg(v)); });
    const vals = {}; const vt = {};
    R.forEach(([k, n], i) => { const g = S('g', { opacity: 0 }, svg); const y = ry(i); S('rect', { x: rx, y, width: W - rx, height: 104, rx: 14, fill: 'rgba(6,37,82,.07)', stroke: k === 'storm' ? C.c : 'rgba(6,37,82,.18)', 'stroke-width': k === 'storm' ? 2.5 : 1.2 }, g); S('text', { x: rx + 18, y: y + 32, style: 'font-size:22px;font-weight:700;fill:#062552' }, g, n); vt[k] = S('text', { x: rx + 18, y: y + 78, style: `font-size:44px;font-weight:700;fill:${CUR[k] < 0 ? C.neg : C.c}` }, g, '0'); S('text', { x: W - 16, y: y + 78, 'text-anchor': 'end', style: 'font-size:20px' }, g, 'AOP ' + sg(AOP[k])); vals[k] = g; });
    paths.forEach((q, i) => tween(1.1, k => { if (!q.dash) q.p.style.strokeDashoffset = q.len * (1 - k); else q.p.setAttribute('opacity', .5 * k); }, { delay: .2 + i * .08 }));
    R.forEach(([k], i) => { tween(.5, q => vals[k].setAttribute('opacity', q), { delay: 1.1 + i * .15 }); tween(1.2, q => { vt[k].textContent = sg(CUR[k] * q); }, { delay: 1.1 + i * .15 }); });
    S('text', { x: lx + 20, y: Hh - 8, style: 'font-size:18px' }, svg, 'Ribbon width is proportional to GWh. Dashed coral: the step-down at defecting customers, inside the run rate.');
    S('text', { x: rx, y: Hh - 8, style: 'font-size:18px' }, svg, `Total ${sg(moveTotal)}${Math.abs(curRound) >= .05 ? ', rounding ' + sg(curRound) : ''}.`);
  }
});

/* ---------- 7 reconciliation ---------- */
slide({
  kick: 'Reconciling to the AOP', title: () => `Only <em>${nf(FY.y27 - AOP.end)} GWh</em> from the AOP, but the mix inside differs`, min: 1.5, sound: 'off',
  notes: 'Start at the AOP, 3,439.5. Our 2026 base is 15 GWh lower because the financials LE holds October to December residential flat on September while usage normally falls. Storm and underlying together are +232.8 against 223.9 in the AOP, so the recovery story agrees. <b>The AOP has Windalco in its defection note; we hold it at run rate and carry 12 GWh as a risk.</b> The other commercial line is the largest difference: AOP has -14.7, the model has -1.3.',
  render(bd) {
    const steps = [{ l: 'AOP\n2027', v: AOP.end, t: 'total', col: C.b }, { l: '2026 base\nlower', v: FY.y26 - AOP.base, sub: 'Outlook 3,284.5 against AOP base 3,299.7' }];
    const dl = LINES.map(([k, n]) => [n, CUR[k] - AOP[k]]); const order = ['Storm normalisation', 'Underlying demand', 'Temperature', 'Residential solar', 'Commercial defection', 'Other commercial change'];
    order.forEach(n => { const q = dl.find(x => x[0] === n); steps.push({ l: n === 'Other commercial change' ? 'Other\ncommercial\nchange' : n.replace(' ', '\n'), v: q[1], sub: 'Current minus AOP for this line' }); });
    const resid = FY.y27 - (AOP.end + sum(steps.slice(1).map(s => s.v))); if (Math.abs(resid) >= .05) steps.push({ l: 'Rounding', v: resid });
    steps.push({ l: 'Current\n2027', v: FY.y27, t: 'total', col: C.ink });
    const box = h('div', { class: 'abs card', style: 'left:0;top:0;width:1130px;padding:6px 10px 0' }, bd);
    const wf = waterfall(box, { w: 1106, h: 690, y: [3405, 3475], steps, lf: 24, cf: 16, m: { l: 14, r: 14, t: 56, b: 92 } }); wf.play(.2, .42);
    S('text', { x: 14, y: 24, style: 'font-size:17px' }, wf.svg, 'GWh. The axis starts at 3,405: differences are small against a 3,440 base.');
    const sa = CUR.storm + CUR.und, aa = AOP.storm + AOP.und; const cd = h('div', { class: 'abs col', style: 'left:1170px;top:0;width:570px;gap:16px' }, bd);
    [['Storm plus underlying', `${nf(sa)} vs ${nf(aa)} in the AOP`, `Together within ${nf(Math.abs(sa - aa))} GWh. The run rate carries both, so the split between them is an allocation, not a measurement.`, ''], ['Commercial defection', `${sg(CUR.def)} vs ${sg(AOP.def)}`, `Alumina self-generation is about ${nf(D.def.find(r => r.n.startsWith('Alcoa')).chg / defTotal * 100, 0)}% of it; airports and food processors installing solar make up the rest. The AOP note also carries Windalco ${MN}11.5; here it is held at run rate and sized as a ${MN}12 GWh risk.`, 'n'], ['Other commercial change', `${sg(CUR.oth)} vs ${sg(AOP.oth)}`, 'Largest unexplained line. The model carries only planned outages (Petrojam). Worth confirming what sits behind the AOP figure.', 'y'], ['2026 base', `${sg(FY.y26 - AOP.base)}`, 'The LE holds Q4 residential flat on September; usage normally falls into December.', '']].forEach((q, i) => h('div', { class: 'kpi rise ' + q[3], style: `animation-delay:${.5 + i * .18}s;padding:14px 22px` }, cd, `<div class="l">${q[0]}</div><div class="v" style="font-size:34px">${q[1]}</div><div class="d" style="font-size:19px;line-height:1.35;margin-top:4px">${q[2]}</div>`));
  }
});
