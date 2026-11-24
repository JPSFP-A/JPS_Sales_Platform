/* ---------- 8 by rate class ---------- */
slide({
  kick: 'Drivers by rate class', title: () => `Same total, <em>different mix</em>: RT50 ${MN}33 GWh, RT70 +21 vs the AOP`, min: 1.5, sound: 'off',
  notes: 'Left: where each AOP line lands by rate class. Recovery is residential and commercial, defection is almost all RT70 (Alcoa), underlying demand is mostly RT10 and RT40. Right: the 2027 class split against the AOP. <b>The totals are 8.5 GWh apart but RT50 is 33 below and RT70 is 21 above.</b> RT50 is below because the old plan lifted the whole class for storm recovery; here hotels recover property by property. RT70 is above because the model carries Alcoa at zero but holds other industrial at run rate.',
  render(bd) {
    const hw = h('div', { class: 'abs card', style: 'left:0;top:0;width:1020px;height:560px' }, bd, '<h4>2026 to 2027 movement, GWh, by AOP line and rate class (current forecast)</h4>');
    const cols = ['Underlying', 'Temperature', 'Solar', 'Defection', 'Other', 'Storm', 'Total'], keys = ['und', 'temp', 'sol', 'def', 'oth', 'storm'];
    const rows = CLS.map(c => ({ l: c.replace('-ST', ''), vals: keys.map(k => MAPPED[c][k]).concat([sum(keys.map(k => MAPPED[c][k]))]) })); rows.push({ l: 'Total', vals: keys.map(k => CUR[k]).concat([sum(keys.map(k => CUR[k]))]) });
    const hg = heatGrid(hw, { w: 970, first: 90, cols, rows, fmt: v => sg(v, 1), color: (v, ri, ci) => ci === 6 || ri === 6 ? 'rgba(6,37,82,.09)' : divColor(v, 75), cs: 20, tt: (ri, ci, v) => `<b>${rows[ri].l} ${cols[ci]}</b><br>${sg(v)} GWh` }); hg.play(.2, .03);
    h('div', { class: 'small', style: 'margin-top:12px' }, hw, 'Defection is the account table in full (run-rate step-down plus the entered step-down). Rows sum to the report within 0.1.');
    const tw = h('div', { class: 'abs card', style: 'left:1060px;top:0;width:680px;height:560px' }, bd, '<h4>FY2027 by rate class, GWh</h4>');
    const rowsT = CLS.map(c => ({ c, cur: D.fy_cls[c].y27, aop: D.held[c] }));
    let html = '<table class="t"><tr><th>Class</th><th>Current</th><th>AOP</th><th>Diff</th><th>%</th></tr>';
    rowsT.forEach(r => { const d = r.cur - r.aop; html += `<tr><td>${r.c.replace('-ST', '')}</td><td>${f1(r.cur)}</td><td>${f1(r.aop)}</td><td class="${d < 0 ? 'neg' : 'pos'}">${sg(d)}</td><td class="${d < 0 ? 'neg' : 'pos'}">${pc(d / r.aop * 100)}</td></tr>`; });
    const tc = sum(rowsT.map(r => r.cur)), ta = sum(rowsT.map(r => r.aop)); html += `<tr class="tot"><td>Total</td><td>${f1(tc)}</td><td>${f1(ta)}</td><td>${sg(tc - ta)}</td><td>${pc((tc / ta - 1) * 100)}</td></tr></table>`;
    const tb = h('div', {}, tw, html);
    const ins = h('div', { class: 'row abs', style: 'left:0;top:600px;width:1740px' }, bd);
    const dRT = c => D.fy_cls[c].y27 - D.held[c];
    [['RT50, large commercial', sg(dRT('RT50')) + ' vs AOP', 'The plan lifts the class for storm recovery everywhere. Hotels here recover property by property. Caribbean Cement, a third of RT50, was not hit by the storm and is held flat; RT50 excluding it is ' + f1(D.fy_cls.RT50.y26 - (D.carib_fc.ytd26 + D.carib_fc.nov26 + D.carib_fc.dec26) / 1e6) + ' to ' + f1(D.fy_cls.RT50.y27 - D.carib_fc.fy27 / 1e6) + ' GWh.', 'n'], ['RT70, industrial', sg(dRT('RT70')) + ' vs AOP', 'The AOP has deeper industrial reductions. Here Alcoa is zero but other industrial accounts and the hotels billed on RT70 hold their run rate.', ''], ['RT10 and RT20', sg(dRT('RT10') + dRT('RT20')) + ' vs AOP', 'Residential and small commercial run slightly above the plan on the August to October run rate and the temperature overlay.', 'g']].forEach((q, i) => h('div', { class: 'kpi rise ' + q[3], style: 'animation-delay:' + (1 + i * .2) + 's;padding:16px 22px' }, ins, '<div class="l">' + q[0] + '</div><div class="v" style="font-size:38px">' + q[1] + '</div><div class="d" style="font-size:19px;line-height:1.35;margin-top:4px">' + q[2] + '</div>'));
  }
});

/* ---------- 9 weather ---------- */
slide({
  kick: 'Temperature', title: () => `Temperature adds <em>${sg(AOP.temp)} GWh</em>, 93% in RT10 and RT20, two thirds by June`, min: 1.25, sound: 'heat',
  notes: 'Temperature is worth +7.1 GWh in the 2027 AOP. The engine takes a forecast island-wide temperature anomaly against the 2023 to 2025 mean, converts it to load at 1.93% per degree, and applies it to the load of each cohort. <b>RT10 carries +4.6 and RT20 +2.0, which is the residential 1.1 in the report plus 0.9 from the RT20 commercial cohort in the engine. The remaining 0.5 sits in commercial, RT40 to RT70.</b> RT10 and RT20 together are 93% of the line. The anomaly is largest in the first quarter, 0.37°C in March, which fits the WMO view that El Niño is established and likely to last through February 2027, so two thirds of the effect lands by June. By parish it follows load: Kingston and St Andrew about 2.3 GWh, St Catherine 1.3 and St James 0.7. Each 0.1 degree held all year is worth about 3.7 GWh and a normal year takes the 7.1 out. Use the slider to show it. Turn the sound on to hear the temperature build month by month.',
  render(bd) {
    const wt = AOP.temp, sub = D.aop.drivers[1].sub, c10 = sub[0].gwh, c20 = sub[1].gwh, c20c = .93, cnew = wt - c10 - c20 - c20c, an = D.anom, lp = D.loadpct, r10 = D.cls.RT10.y27, r20 = D.cls.RT20.y27;
    const b10 = lp.map((l, i) => l / 100 * r10[i]), b20 = lp.map((l, i) => l / 100 * r20[i]), s10 = sum(b10), s20 = sum(b20);
    const e10 = b10.map(v => c10 * v / s10), e20 = b20.map(v => c20 * v / s20), e2c = b20.map(v => c20c * v / s20), en = e10.map((v, i) => cnew * (v + e20[i] + e2c[i]) / (c10 + c20 + c20c)), tot = e10.map((v, i) => v + e20[i] + e2c[i] + en[i]);
    const RES = D.parish2.res, PNS = Object.keys(RES).filter(k => k !== '_island'), TL = sum(PNS.map(k => RES[k].gwh26)), share = {}; PNS.forEach(k => share[k] = RES[k].gwh26 / TL); const COM = D.parish2.com, TCm = sum(PNS.map(k => COM[k].gwh26)), shareC = {}; PNS.forEach(k => shareC[k] = COM[k].gwh26 / TCm);
    const per01 = wt / (sum(an) / 12 / .1); let mult = 1, shown = 0, lastM = -1;
    // left: the chain from anomaly to load to GWh
    const cw = h('div', { class: 'abs card', style: 'left:0;top:0;width:1060px;height:742px;padding:6px 8px 0' }, bd);
    const W = 1040, ml = 74, iw = 940, slot = iw / 12, bw = 46, svg = S('svg', { viewBox: `0 0 ${W} 730`, width: W, height: 730, style: 'overflow:visible' }, cw);
    const dg = S('defs', {}, svg), g1 = S('linearGradient', { id: 'wg', x1: 0, y1: 1, x2: 0, y2: 0 }, dg); S('stop', { offset: '0%', 'stop-color': '#F08A3D' }, g1); S('stop', { offset: '100%', 'stop-color': '#FFD21F' }, g1);
    const sg2 = S('radialGradient', { id: 'sun' }, dg); S('stop', { offset: '0%', 'stop-color': '#FFE680', 'stop-opacity': 1 }, sg2); S('stop', { offset: '55%', 'stop-color': '#FFB300', 'stop-opacity': .55 }, sg2); S('stop', { offset: '100%', 'stop-color': '#FFB300', 'stop-opacity': 0 }, sg2);
    const hd = (y, t) => S('text', { x: 12, y, style: 'font-size:18px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;fill:#5F6B7A' }, svg, t);
    hd(32, '1  Forecast temperature anomaly, °C above the 2023 to 2025 mean'); hd(240, '2  Applied to load: 1.93% per °C, % of load'); hd(396, '3  Added to sales, GWh');
    const P1 = [54, 150, .4], P2 = [260, 88, .8], P3 = [418, 190, 1.2];
    const yy = (P, v) => P[0] + P[1] * (1 - v / P[2]);
    [[P1, [0, .2, .4], v => v.toFixed(1)], [P2, [0, .4, .8], v => v.toFixed(1) + '%'], [P3, [0, .6, 1.2], v => v.toFixed(1)]].forEach(([P, ts, f]) => ts.forEach(v => { S('line', { x1: ml, x2: ml + iw, y1: yy(P, v), y2: yy(P, v), stroke: C.grid }, svg); S('text', { x: ml - 10, y: yy(P, v) + 6, 'text-anchor': 'end', style: 'font-size:16px' }, svg, f(v)); }));
    MON.forEach((m, i) => S('text', { x: ml + slot * (i + .5), y: 636, 'text-anchor': 'middle', style: 'font-size:19px' }, svg, m));
    const q1 = S('rect', { x: ml + 2, y: 42, width: slot * 3 - 4, height: 580, rx: 8, fill: '#FFB300', opacity: .07 }, svg); S('text', { x: ml + slot * 1.5, y: 658, 'text-anchor': 'middle', style: 'font-size:16px;font-weight:700;fill:#B26A00' }, svg, 'First quarter, 36% of the year');
    const bars = MON.map((m, i) => {
      const x = ml + slot * i + (slot - bw) / 2, mk = (fill, op) => S('rect', { x, y: 0, width: bw, height: 0, rx: 4, fill }, svg), t = (sz, col) => S('text', { x: x + bw / 2, y: 0, 'text-anchor': 'middle', style: `font-size:${sz}px;font-weight:700;fill:${col}`, opacity: 0 }, svg, '');
      const o = { x, a: mk('url(#wg)'), at: t(17, '#062552'), l: mk('#F5A73B'), lt: t(16, '#7A4B00'), s10: mk(C.b), s20: mk(C.c), s2c: mk(C.c), sn: mk('#9DB4D0'), tt: t(17, '#062552') };
      [o.a, o.l, o.s10, o.s20, o.s2c, o.sn].forEach(r => { r.addEventListener('mousemove', ev => tip(ev, `<b>${MON[i]} 2027</b><br>Anomaly +${(an[i] * mult).toFixed(2)} °C<br>Load effect ${(lp[i] * mult).toFixed(2)}%<br>${sg(tot[i] * mult, 2)} GWh: RT10 ${sg(e10[i] * mult, 2)}, RT20 ${sg((e20[i] + e2c[i]) * mult, 2)}, commercial RT40 to RT70 ${sg(en[i] * mult, 2)}`)); r.addEventListener('mouseleave', tipOff); });
      return o;
    });
    // legend for panel 3
    [['RT10', C.b], ['RT20', C.c], ['Commercial (RT40 to RT70)', '#9DB4D0']].reduce((x, [n, c]) => { S('rect', { x, y: 392, width: 14, height: 14, rx: 3, fill: c }, svg); const tx = S('text', { x: x + 20, y: 404, style: 'font-size:16px' }, svg, n); return x + 20 + n.length * 8.4 + 20; }, 330);
    const ph = S('line', { x1: 0, x2: 0, y1: 42, y2: 622, stroke: '#E08A00', 'stroke-width': 2.5, 'stroke-dasharray': '6 5', opacity: 0 }, svg);
    const sun = S('g', { transform: 'translate(985,34)' }, svg), sunG = S('circle', { r: 30, fill: 'url(#sun)' }, sun), sunC = S('circle', { r: 11, fill: '#FFC400' }, sun);
    const rd = S('text', { x: 12, y: 704, style: 'font-size:22px;font-weight:700;fill:#062552' }, svg, '');
    const paint = up => {
      let cum10 = 0, cum20 = 0, cum2c = 0, cumN = 0, cp = {};
      bars.forEach((b, i) => {
        const f = clamp(up - i, 0, 1), set = (r, top, hh) => { r.setAttribute('y', top); r.setAttribute('height', Math.max(hh, 0)); };
        const ha = P1[1] * Math.min(an[i] * mult / P1[2], 1) * f, hl = P2[1] * Math.min(lp[i] * mult / P2[2], 1) * f, k10 = e10[i] * mult / P3[2] * P3[1] * f, k20 = e20[i] * mult / P3[2] * P3[1] * f, k2c = e2c[i] * mult / P3[2] * P3[1] * f, kn = en[i] * mult / P3[2] * P3[1] * f, base = P3[0] + P3[1];
        set(b.a, P1[0] + P1[1] - ha, ha); set(b.l, P2[0] + P2[1] - hl, hl); set(b.s10, base - k10, k10); set(b.s20, base - k10 - k20, k20); set(b.s2c, base - k10 - k20 - k2c, k2c); set(b.sn, base - k10 - k20 - k2c - kn, kn);
        b.at.setAttribute('y', P1[0] + P1[1] - ha - 8); b.at.setAttribute('opacity', f > .6 ? 1 : 0); b.at.textContent = (an[i] * mult).toFixed(2);
        b.lt.setAttribute('y', P2[0] + P2[1] - hl - 7); b.lt.setAttribute('opacity', f > .6 ? 1 : 0); b.lt.textContent = (lp[i] * mult).toFixed(2);
        b.tt.setAttribute('y', base - k10 - k20 - k2c - kn - 8); b.tt.setAttribute('opacity', f > .6 ? 1 : 0); b.tt.textContent = (tot[i] * mult).toFixed(2);
        cum10 += e10[i] * mult * f; cum20 += e20[i] * mult * f; cum2c += e2c[i] * mult * f; cumN += en[i] * mult * f; PNS.forEach(n => cp[n] = (cp[n] || 0) + (e10[i] + e20[i] + e2c[i]) * mult * f * share[n] + en[i] * mult * f * shareC[n]);
      });
      const mi = clamp(Math.floor(up), 0, 11), cur = up > 0 ? clamp(Math.ceil(up) - 1, 0, 11) : 0;
      ph.setAttribute('opacity', up > 0 && up < 12 ? 1 : 0); const px = ml + slot * (clamp(up, 0, 12) - .5); ph.setAttribute('x1', px); ph.setAttribute('x2', px);
      const p = up > 0 ? an[cur] * mult / .4 : 0; sunG.setAttribute('r', 22 + 34 * clamp(p, 0, 1.4)); sunC.setAttribute('r', 9 + 8 * clamp(p, 0, 1.4));
      rd.textContent = up >= 12 ? `2027: ${sg(wt * mult)} GWh, 36% of it in the first quarter and 67% by June` : up > 0 ? `${MON[cur]}: +${(an[cur] * mult).toFixed(2)} °C, ${(lp[cur] * mult).toFixed(2)}% of load, ${sg(tot[cur] * mult, 2)} GWh` : '';
      paintSide(cum10, cum20, cum2c, cumN, cp);
      return cur;
    };
    // right: by rate class
    const rc = h('div', { class: 'abs card', style: 'left:1100px;top:0;width:640px;height:250px;padding:14px 22px' }, bd, '<h4>By rate class, GWh</h4>');
    const crow = [['RT10 residential', C.b], ['RT20 small commercial', C.c], ['Commercial (RT40 to RT70)', '#9DB4D0']], cr = [];
    crow.forEach(([n, col], i) => { const r = h('div', { style: 'display:flex;align-items:center;height:36px;font-size:20px' }, rc, `<div style="width:230px;color:#2B3C55">${n}</div><div style="flex:1;position:relative;height:20px"><div class="bz" style="position:absolute;left:0;top:0;height:20px;width:0;border-radius:4px;background:${col}"></div></div><div class="vl" style="width:90px;text-align:right;font-weight:700;font-variant-numeric:tabular-nums">0.0</div>`); cr.push(r); });
    const crt = h('div', { style: 'display:flex;align-items:center;height:38px;font-size:21px;font-weight:700;color:var(--ink);border-top:2px solid var(--ink);margin-top:4px' }, rc, '<div style="width:230px">Total</div><div style="flex:1"></div><div class="vl" style="width:90px;text-align:right">0.0</div>');
    // right: by parish map
    const pc2 = h('div', { class: 'abs card', style: 'left:1100px;top:256px;width:640px;height:322px;padding:12px 18px' }, bd, '<h4>By parish, GWh, allocated on load</h4>');
    const mwrap = h('div', { style: 'margin-top:2px' }, pc2); const mpv = {}; const alloc = n => (c10 + c20 + c20c) * share[n] + cnew * shareC[n], maxV = Math.max(...PNS.map(n => alloc(n)));
    const mp = drawMap(mwrap, { w: 600, fill: () => '#FBE9C9', labels: true, val: true, lsz: 13, hover: n => `<b>${n}</b><br>${sg(alloc(n) * mult, 2)} GWh, allocated on load` });
    const warm = v => { const t = clamp(v / maxV, 0, 1), a = [251, 233, 201], b = [224, 112, 27]; return a.map((x, i) => Math.round(lerp(x, b[i], Math.pow(t, .8)))); };
    function paintSide(c10v, c20v, c2cv, cnv, cp) {
      const vals = [c10v, c20v + c2cv, cnv];
      cr.forEach((r, i) => { $('.bz', r).style.width = (vals[i] / 5 * 100) + '%'; $('.vl', r).textContent = sg(vals[i]); }); $('.vl', crt).textContent = sg(c10v + c20v + c2cv + cnv);
      PNS.forEach(n => { const v = cp[n] || 0; mp.cells[n].p.setAttribute('fill', `rgb(${warm(v / (mult || 1)).join(',')})`); const dk = lum(warm(v / (mult || 1))) < 150; [mp.lab && mp.lab[n], mp.vt[n]].forEach(t => { if (t) { t.style.fill = dk ? '#fff' : '#062552'; t.style.stroke = dk ? 'rgba(80,30,0,.45)' : 'rgba(255,255,255,.6)'; } }); if (mp.vt[n]) mp.vt[n].textContent = sg(v, 2); });
    }
    // scenario slider
    const sl = h('div', { class: 'abs card', style: 'left:1100px;top:592px;width:640px;height:150px;padding:10px 22px' }, bd, `<div style="display:flex;justify-content:space-between;align-items:baseline"><h4 style="margin:0">What if the anomaly is different?</h4><span class="small" style="font-size:16px">0.1 °C all year is ${nf(per01, 1)} GWh</span></div><input id="sl" type="range" min="0" max="200" value="100" step="5" style="width:100%;accent-color:#009FDA;margin-top:8px"><div style="display:flex;justify-content:space-between;font-size:15px;color:var(--mut)"><span>0% (normal year)</span><span>100% (forecast)</span><span>200%</span></div><div style="display:flex;gap:34px;align-items:baseline;margin-top:6px"><div><span class="small">Anomaly </span><b id="sv" style="font-size:26px">100%</b></div><div><span class="small">Weather effect </span><b id="sw" style="font-size:26px;color:var(--y)">${sg(wt)}</b></div><div><span class="small">Against forecast </span><b id="sd" style="font-size:26px">0.0</b></div></div>`);
    $('#sl', sl).oninput = ev => { mult = ev.target.value / 100; $('#sv', sl).textContent = ev.target.value + '%'; $('#sw', sl).textContent = sg(wt * mult); const d = wt * mult - wt; $('#sd', sl).textContent = Math.abs(d) < .05 ? '0.0' : sg(d); $('#sd', sl).style.color = d < 0 ? C.neg : d > 0 ? C.c : '#062552'; paint(12); Snd.tick(260 + 520 * clamp(mult, 0, 2) / 2, .07); };
    h('div', { class: 'abs btn', style: 'left:0;top:760px' }, bd, '&#8635; Replay').onclick = () => go(cur);
    if (!Snd.on) h('div', { class: 'abs pill', style: 'left:150px;top:766px' }, bd, 'Press S to hear the temperature build');
    paint(0);
    tween(13.5, (k) => { const up = k * 12, cur = paint(up); if (up > 0 && cur !== lastM) { lastM = cur; Snd.heat(clamp(an[cur] / .4, 0, 1)); Snd.tick(240 + 560 * an[cur] / .4, .09); } }, { delay: .6, ease: ease.lin });
    later(14.3, () => paint(12));
  }
});

/* ---------- 10 hotels ---------- */
slide({
  kick: 'Storm recovery in hotels', title: () => `Hotels add <em>${f1(D.hotels_tot.chg)} GWh</em> in 2027 as rooms come back`, min: 1.5, sound: 'off',
  notes: 'About 70% of the storm-hit rooms were back by 14 September. Just over 1,900 return in December, just under 3,500 in the first quarter of 2027, more than 11,000 through 2027. We model each property: 19% of its gap to pre-storm in January 2027, 40% by May, 75% by December, capped at 80%. <b>Of the 26.6 GWh step, 16.6 is explicit recovery, the rest is the run rate.</b> Forty properties are below 30% of pre-storm and get nothing until a reopening date is confirmed. Ten points less recovery all year is 3.5 GWh.',
  render(bd) {
    const mw = h('div', { class: 'abs', style: 'left:-20px;top:30px' }, bd); const mp = drawMap(mw, { w: 960, fill: () => '#D5E5F2', labels: false });
    const pins = [['Montego Bay', 'Montego Bay', 0, 'Sandals Montego Bay, Sandals Royal Caribbean', 'Dec 2026'], ['Rose Hall', 'Rose Hall', 1, 'Iberostar Rose Hall (Dec 2026); Hyatt Ziva and Zilara (Q1 2027)', 'Dec 2026 / Q1 2027'], ['Runaway Bay', 'Bahia Principe', 0, 'Bahia Principe', 'Dec 2026'], ['Whitehouse', 'Sandals Whitehouse', 2, 'Sandals Whitehouse (date has slipped)', 'Slipped']];
    const pg = S('g', {}, mp.svg); const pe = [];
    pins.forEach(([pl, lb, kind, tt, when], i) => { const [x, y] = MAP.places[pl]; const g = S('g', { opacity: 0 }, pg); const col = kind === 0 ? C.y : kind === 1 ? C.c : C.neg; const ring = S('circle', { cx: x, cy: y, r: 6, fill: 'none', stroke: col, 'stroke-width': 3 }, g); S('circle', { cx: x, cy: y, r: 9, fill: col, stroke: C.bg, 'stroke-width': 3 }, g); const tx = S('text', { x: x + (pl === 'Whitehouse' ? -16 : 16), y: y + (pl === 'Rose Hall' ? -16 : 6), 'text-anchor': pl === 'Whitehouse' ? 'end' : 'start', style: 'font-size:20px;font-weight:700;fill:#062552;paint-order:stroke;stroke:rgba(255,255,255,.95);stroke-width:5px' }, g, lb); g.style.cursor = 'pointer'; g.addEventListener('mousemove', ev => tip(ev, `<b>${tt}</b><br>${when}`)); g.addEventListener('mouseleave', tipOff); pe.push({ g, ring, kind }); });
    const order = [0, 2, 1, 3]; order.forEach((idx, j) => { later(.8 + j * 1.1, () => tween(.5, k => pe[idx].g.setAttribute('opacity', k))); tween(2.4, k => { pe[idx].ring.setAttribute('r', 9 + 38 * k); pe[idx].ring.setAttribute('opacity', 1 - k); }, { ease: ease.lin, delay: .8 + j * 1.1, done: function r() { tween(2.4, k => { pe[idx].ring.setAttribute('r', 9 + 38 * k); pe[idx].ring.setAttribute('opacity', 1 - k); }, { ease: ease.lin, done: r }); } }); });
    const lg = h('div', { class: 'abs row', style: 'left:10px;top:470px;gap:22px' }, bd, `<span class="pill"><b style="color:${C.y}">&#9679;</b> Reopens December 2026 (about 1,900 rooms)</span><span class="pill"><b style="color:${C.c}">&#9679;</b> First quarter 2027 (about 3,500)</span><span class="pill"><b style="color:${C.neg}">&#9679;</b> Date slipped</span>`);
    const st = h('div', { class: 'abs row', style: 'left:0;top:540px;width:960px' }, bd);
    [['Back by 14 Sep', '~70%', 'of storm-hit rooms'], ['Return in 2027', '>11,000', 'rooms through the year'], ['No date yet', '40', 'properties below 30% of pre-storm']].forEach((q, i) => h('div', { class: 'kpi rise ' + (i == 2 ? 'n' : ''), style: `animation-delay:${.4 + i * .15}s;padding:14px 20px` }, st, `<div class="l">${q[0]}</div><div class="v" style="font-size:40px">${q[1]}</div><div class="d" style="font-size:18px">${q[2]}</div>`));
    // ramp chart
    const ramp = i => i <= 4 ? lerp(19, 40, i / 4) : lerp(40, 75, (i - 4) / 7);
    const rp = h('div', { class: 'abs card', style: 'left:1000px;top:0;width:740px;padding:12px 8px 4px' }, bd);
    const lc = lineChart(rp, { w: 720, h: 360, n: 12, xl: MON.map(m => m), y: [0, 100, 25], fmt: v => v + '%', tfmt: v => nf(v, 0) + '%', m: { l: 60, r: 24, t: 44, b: 44 }, series: [{ name: 'Share of gap closed', color: C.y, vals: Array.from({ length: 12 }, (_, i) => ramp(i)), w: 5, area: true, dots: [0, 4, 11] }] });
    S('text', { x: 14, y: 26, style: 'font-size:19px;font-weight:600;letter-spacing:.08em;text-transform:uppercase' }, lc.over, 'Share of each hotel’s storm gap closed, 2027'); lc.play(2.6);
    [[0, 19], [4, 40], [11, 75]].forEach(([i, v]) => S('text', { x: lc.X(i) + (i === 0 ? 8 : -2), y: lc.Y(v) - 16, 'text-anchor': i === 0 ? 'start' : 'middle', style: `font-size:22px;font-weight:700;fill:${C.y}` }, lc.over, v + '%'));
    let ht = '<table class="t"><tr><th>Hotels by class</th><th>Accts</th><th>FY26</th><th>FY27</th><th>Change</th><th>FY28</th></tr>'; D.hotels.filter(r => r.y26 > 0).forEach(r => ht += `<tr><td>${r.c.split(' ')[0]}</td><td>${r.n}</td><td>${f1(r.y26)}</td><td>${f1(r.y27)}</td><td class="pos">${sg(r.chg)}</td><td>${f1(r.y28)}</td></tr>`);
    const T = D.hotels_tot.y26, T7 = D.hotels_tot.y27, T8 = D.hotels_tot.y28; ht += `<tr class="tot"><td>All hotels</td><td>${D.hotels_tot.n}</td><td>${f1(T)}</td><td>${f1(T7)}</td><td>${sg(D.hotels_tot.chg)}</td><td>${f1(T8)}</td></tr></table>`;
    h('div', { class: 'abs card', style: 'left:1000px;top:400px;width:740px;padding:14px 22px;font-size:19px' }, bd, ht + `<div class="small" style="margin-top:10px">Of the ${f1(D.hotels_tot.chg)} GWh step, ${f1(D.drvtot['Hotel recovery'])} is modelled recovery; the rest is the run rate against a storm-depressed first half. Recovery stops at 80% of the gap: arrivals are still down and a hotel that is not full still carries fixed load.</div>`);
  }
});

/* ---------- 11 defections ---------- */
slide({
  kick: 'Commercial defection and self-generation', title: () => `Ten customers step down <em>${f1(-defTotal)} GWh</em>; Alcoa is three quarters`, min: 1.5, sound: 'off',
  notes: 'This is the AOP defection line, account by account. <b>Alcoa is zero from November: the Alcoa turbine came online in early August and its grid draw fell from 9.0 GWh in July to 0.6 in September.</b> MBJ and PAC are solar, partial. We use 47% off for MBJ where the KAM entered 77%, so the KAM level is a risk of about 5 GWh. Windalco is not in this list: its 2026 reduction was an outage and it is held at run rate.',
  render(bd) {
    const rows = D.def.slice().sort((a, b) => a.chg - b.chg); const bx = h('div', { class: 'abs card', style: 'left:0;top:0;width:1150px;height:660px;padding:14px 26px' }, bd, '<h4>Billed sales by customer, FY2026 to FY2027, GWh</h4>');
    const svg = S('svg', { viewBox: '0 0 1100 610', width: 1100, height: 610 }, bx), x0 = 330, sc = 600 / 60, RH = 52;
    [0, 20, 40, 60].forEach(v => { S('line', { x1: x0 + v * sc, x2: x0 + v * sc, y1: 6, y2: 560, stroke: C.grid }, svg); S('text', { x: x0 + v * sc, y: 590, 'text-anchor': 'middle', style: 'font-size:17px' }, svg, v); });
    rows.forEach((r, i) => {
      const y = 14 + i * RH, nm = r.n.replace(/ Ja Ltd| Ltd| Limited| Jamaica| Ja\b/g, '').replace('Mins Of', 'Minerals of').replace(/\s+$/, '').slice(0, 30); const nlab = r.n.startsWith('Alcoa') ? 'Alcoa (Alcoa)' : nm;
      S('text', { x: x0 - 14, y: y + 26, 'text-anchor': 'end', style: 'font-size:20px;fill:#2B3C55' }, svg, nlab + '  ' + r.c);
      S('rect', { x: x0, y: y + 4, width: r.y26 * sc, height: 18, rx: 4, fill: 'rgba(6,37,82,.16)' }, svg); const b = S('rect', { x: x0, y: y + 24, width: r.y26 * sc, height: 18, rx: 4, fill: r.n.startsWith('Alcoa') ? C.neg : C.c }, svg);
      const t = S('text', { x: x0 + r.y26 * sc + 12, y: y + 40, style: `font-size:20px;font-weight:700;fill:${C.neg}` }, svg, ''); b.addEventListener('mousemove', ev => tip(ev, `<b>${r.n}</b> (${r.c})<br>FY26 ${f1(r.y26)} to FY27 ${f1(r.y27)}<br>${r.why}`)); b.addEventListener('mouseleave', tipOff); b.style.cursor = 'pointer';
      tween(1.4, k => { const w = lerp(r.y26, r.y27, k) * sc; b.setAttribute('width', Math.max(w, 1)); t.setAttribute('x', x0 + Math.max(w, 1) + 12); t.textContent = f1(lerp(r.y26, r.y27, k)) + '  (' + sg(r.chg * k) + ')'; }, { delay: .6 + i * .12 });
    });
    S('text', { x: x0, y: 604, style: 'font-size:15px' }, svg, 'Grey: FY2026. Colour: FY2027.');
    const rp = h('div', { class: 'abs col', style: 'left:1190px;top:0;width:550px;gap:16px' }, bd);
    [['Total, ten customers', `${f1(sum(D.def.map(r => r.y26)))} to ${f1(sum(D.def.map(r => r.y27)))}`, `${sg(defTotal)} GWh, of which only ${sg(drv('Defections and self-generation'))} is the entry applied from here; the rest is run rate already stepped down.`, 'n'], ['Alcoa grid draw', '9.0 → 0.6 GWh', 'July to September 2026. TG4 turbine online early August; October billed 0.26 GWh after a 2.0 GWh credit. Century Aluminum expects savings of about US$28 million a year.', ''], ['AOP comparison', `${sg(defTotal)} vs ${sg(AOP.def)}`, 'AOP: Alcoa 52.7 (grid purchases 54.0 to 1.3), Windalco 11.5, MBJ and PAC. Here Windalco is held at run rate and carried as a risk.', 'y']].forEach((q, i) => h('div', { class: 'kpi rise ' + q[3], style: `animation-delay:${.5 + i * .2}s;padding:16px 22px` }, rp, `<div class="l">${q[0]}</div><div class="v" style="font-size:38px">${q[1]}</div><div class="d" style="font-size:19px;line-height:1.38;margin-top:4px">${q[2]}</div>`));
    h('div', { class: 'abs small', style: 'left:0;top:680px;width:1150px' }, bd, 'Basis for each customer is in the tooltip. KAM entries are the account managers’; where we changed one, the reason is shown (MBJ 47% off against the KAM’s 77%, Sutherland 15% against 80%, PAC applied from November).');
  }
});

/* ---------- 12 risks and opportunities ---------- */
const RATE = 52.6;
const MBJr = D.def.find(r => r.n.startsWith('MBJ')), SUTr = D.def.find(r => r.n.startsWith('Sutherland'));
const RISKS = [['Rooftop solar, 10 MW more', -13.5, 'Behind the meter at about 1,350 kWh per kW a year (269 GWh from about 200 MW).'], ['Windalco pilot', -12.0, 'Not in the base. A pilot reduction at Windalco, held at run rate here.'], ['Large customers self-generate more', -((.77 - .47) * MBJr.y26 + (.80 - .15) * SUTr.y26), 'Airports and food processing install solar at a higher share than assumed.'], ['Normal-temperature year', -drv('Weather'), 'If 2027 matches the 2023 to 2025 average, the weather line comes out.'], ['Hotels reopen late', -3.5, 'Ten points less recovery in every month of 2027.']];
const OPPS = [['Zero-consumption premises return', .013 * D.fy_cls.RT10.y27, 'About 1.3% of RT10. Not in the base.'], ['Alcoa standby floor', 3.0, 'A standby load if the refinery draws a minimum from the grid. Not in the base.'], ['Hotel dates for 40 properties', null, 'Below 30% of pre-storm, nothing until a reopening date is confirmed. Not sized.'], ['Stronger El Niño', 3.0, 'Per extra 0.1 °C of anomaly across the year.']];
slide({
  kick: 'Risks and opportunities', title: () => `Named risks <em>${MN}${nf(-sum(RISKS.map(r => r[1])), 0)} GWh</em>, upside <em>+${nf(OPPS[0][1] + OPPS[1][1], 0)}</em>: net ${nf(-(sum(RISKS.map(r => r[1])) + OPPS[0][1] + OPPS[1][1]) / FY.y27 * 100, 1)}% of 2027`, min: 2, sound: 'off',
  notes: 'Everything here is outside the base unless stated. <b>Largest risk is faster rooftop solar, 13.5 GWh for every extra 10 MW, then the Windalco pilot at 12, then large customers self-generating more and a normal-temperature year at about 5.7 each.</b> Largest opportunity is zero-consumption premises coming back, about 17 GWh, which is not in the base. J$ at the October average rate of 53.8 per kWh before GCT. That includes fuel, so it is revenue, not margin. The AOP sits between the downside and upside cases, and the base itself is the bigger exposure: 1% on the run rate is 34 GWh.',
  render(bd) {
    const all = RISKS.map(r => ({ n: r[0], v: r[1], b: r[2], t: 'r' })).concat(OPPS.map(r => ({ n: r[0], v: r[1], b: r[2], t: 'o' })));
    const W = 1740, x0 = 880, sc = 380 / 20; const RH = 52;
    const card = h('div', { class: 'abs card', style: 'left:0;top:0;width:1740px;height:628px;padding:12px 20px' }, bd); const svg = S('svg', { viewBox: `0 0 ${W - 40} 596`, width: W - 40, height: 596 }, card);
    S('text', { x: 10, y: 24, style: 'font-size:19px;font-weight:600;letter-spacing:.08em;text-transform:uppercase' }, svg, 'GWh in 2027, against the 3,448.0 forecast');
    S('text', { x: 1480, y: 24, style: 'font-size:19px;font-weight:600;letter-spacing:.08em;text-transform:uppercase', 'text-anchor': 'end' }, svg, `Revenue at J$${RATE}/kWh`);
    [-20, -10, 0, 10, 20].forEach(v => { S('line', { x1: x0 + v * sc - 20, x2: x0 + v * sc - 20, y1: 40, y2: 560, stroke: v === 0 ? 'rgba(6,37,82,.4)' : C.grid }, svg); S('text', { x: x0 + v * sc - 20, y: 582, 'text-anchor': 'middle', style: 'font-size:16px' }, svg, v === 0 ? '0' : sg(v, 0)); });
    all.forEach((r, i) => {
      const y = 48 + i * RH + (r.t === 'o' ? 14 : 0); S('text', { x: 10, y: y + 24, style: 'font-size:21px;font-weight:700;fill:#062552' }, svg, r.n); S('text', { x: 10, y: y + 43, style: 'font-size:14px' }, svg, r.b.length > 90 ? r.b.slice(0, 88) + '...' : r.b);
      if (r.v == null) { S('text', { x: x0 - 20 + 8, y: y + 31, style: `font-size:20px;fill:${C.c};font-style:italic` }, svg, 'upside, not sized'); return; }
      const b = S('rect', { x: x0 - 20, y: y + 8, width: 0, height: 30, rx: 6, fill: r.v < 0 ? C.neg : C.c }, svg); const t = S('text', { y: y + 31, style: `font-size:21px;font-weight:700;fill:${r.v < 0 ? C.neg : C.c}` }, svg, '');
      const jm = S('text', { x: 1480, y: y + 31, 'text-anchor': 'end', style: 'font-size:20px;font-variant-numeric:tabular-nums;fill:#2B3C55' }, svg, '');
      b.addEventListener('mousemove', ev => tip(ev, `<b>${r.n}</b><br>${r.b}`)); b.addEventListener('mouseleave', tipOff);
      tween(1, k => { const w = r.v * sc * k; b.setAttribute('x', r.v < 0 ? x0 - 20 + w : x0 - 20); b.setAttribute('width', Math.abs(w)); t.setAttribute('x', r.v < 0 ? x0 - 20 + w - 12 : x0 - 20 + w + 12); t.setAttribute('text-anchor', r.v < 0 ? 'end' : 'start'); t.textContent = sg(r.v * k, 1); jm.textContent = (r.v < 0 ? MN : '+') + 'J$' + nf(Math.abs(r.v * k) * RATE, 0) + 'M'; }, { delay: .3 + i * .15 });
    });
    h('div', { class: 'abs row', style: 'left:0;top:645px;width:1740px' }, bd, [['n', 'Named risks', sg(sum(RISKS.map(r => r[1]))) + ' GWh', 'J$' + nf(-sum(RISKS.map(r => r[1])) * RATE / 1000, 2) + 'bn'], ['', 'Named upside, sized', sg(OPPS[0][1] + OPPS[1][1]) + ' GWh', 'J$' + nf((OPPS[0][1] + OPPS[1][1]) * RATE / 1000, 2) + 'bn'], ['y', 'Forecast with named items', f1(FY.y27 + sum(RISKS.map(r => r[1])) + OPPS[0][1] + OPPS[1][1]) + ' GWh', 'AOP ' + f1(AOP.end)], ['g', '1% on the run rate', nf(FY.y27 * .01, 1) + ' GWh', 'J$' + nf(FY.y27 * .01 * RATE / 1000, 2) + 'bn']].map(q => `<div class="kpi ${q[0]}" style="padding:12px 18px 12px 24px"><div class="l">${q[1]}</div><div class="v" style="font-size:32px">${q[2]}<small>${q[3]}</small></div></div>`).join(''));
  }
});

/* ---------- 13 range ---------- */
slide({
  kick: 'The range', title: () => `The AOP sits inside the range; the <em>run rate</em> is the bigger swing`, min: 1, sound: 'off',
  notes: 'Unweighted. Named risks bring 2027 to about 3,421, named upside to about 3,468, and the AOP 3,439.5 is inside both. The wider band is the run rate: if the August to October level is 1% off for the year, that is 34 GWh either way, larger than all named items. That is why the monthly run-rate check is the first monitor on the next slide.',
  render(bd) {
    const lo = FY.y27 + sum(RISKS.map(r => r[1])), hi = FY.y27 + OPPS[0][1] + OPPS[1][1], rl = FY.y27 * .99, rh = FY.y27 * 1.01; const a = 3400, b = 3495, W = 1640, X = v => 50 + (v - a) / (b - a) * (W - 100);
    const card = h('div', { class: 'abs card', style: 'left:0;top:0;width:1740px;height:520px;padding:10px 20px' }, bd); const svg = S('svg', { viewBox: `0 0 ${W} 490`, width: W, height: 490 }, card);
    for (let v = 3400; v <= 3495; v += 10) { S('line', { x1: X(v), x2: X(v), y1: 60, y2: 400, stroke: C.grid }, svg); S('text', { x: X(v), y: 430, 'text-anchor': 'middle', style: 'font-size:18px' }, svg, nf(v, 0)); }
    S('text', { x: 50, y: 28, style: 'font-size:19px;font-weight:600;letter-spacing:.08em;text-transform:uppercase' }, svg, 'FY2027 billed sales, GWh. Axis starts at 3,400.');
    const bands = [['Run rate ±1%', rl, rh, 90, C.b, .55, `J$${nf((rh - FY.y27) * RATE / 1000, 1)}bn`], ['Named risks and upside', lo, hi, 200, C.c, .8, `${sg(lo - FY.y27)} / ${sg(hi - FY.y27)} GWh`]]; const rs = [];
    bands.forEach(([n, l, hh, y, col, op, lab], i) => { S('text', { x: X(l) - 14, y: y + 42, 'text-anchor': 'end', style: 'font-size:22px;font-weight:600;fill:#062552' }, svg, n); const r = S('rect', { x: X(FY.y27), y, width: 0, height: 60, rx: 10, fill: col, opacity: op }, svg); const l1 = S('text', { y: y + 82, style: 'font-size:22px;font-weight:700;fill:#062552', 'text-anchor': 'middle', opacity: 0 }, svg, nf(l, 1)), h1 = S('text', { y: y + 82, style: 'font-size:22px;font-weight:700;fill:#062552', 'text-anchor': 'middle', opacity: 0 }, svg, nf(hh, 1)); rs.push([r, l, hh, l1, h1]); tween(1.4, k => { r.setAttribute('x', lerp(X(FY.y27), X(l), k)); r.setAttribute('width', lerp(0, X(hh) - X(l), k)); l1.setAttribute('x', X(l)); h1.setAttribute('x', X(hh)); l1.setAttribute('opacity', k); h1.setAttribute('opacity', k); }, { delay: .6 + i * .5 }); });
    const mk = (v, lab, col, y, dy) => { const g = S('g', { opacity: 0 }, svg); S('line', { x1: X(v), x2: X(v), y1: y, y2: 400, stroke: col, 'stroke-width': 3, 'stroke-dasharray': '6 5' }, g); S('circle', { cx: X(v), cy: y, r: 9, fill: col }, g); S('text', { x: X(v), y: y - 18 - dy, 'text-anchor': 'middle', style: `font-size:23px;font-weight:700;fill:${col}` }, g, lab); tween(.6, k => g.setAttribute('opacity', k), { delay: 2.2 }); };
    mk(FY.y27, `Forecast ${f1(FY.y27)}`, C.y, 70, 0); mk(AOP.end, `AOP ${f1(AOP.end)}`, '#062552', 70, 30);
    const kp = h('div', { class: 'abs row', style: 'left:0;top:560px;width:1740px' }, bd);
    [['Downside, named items', f1(lo), `${sg(lo - AOP.end)} GWh against the AOP`, 'n'], ['Forecast', f1(FY.y27), `${sg(FY.y27 - AOP.end)} GWh against the AOP`, 'y'], ['Upside, sized items', f1(hi), `${sg(hi - AOP.end)} GWh against the AOP`, ''], ['Run rate ±1%', `±${nf(FY.y27 * .01, 1)}`, `±J$${nf(FY.y27 * .01 * RATE / 1000, 2)}bn of revenue`, 'g']].forEach((q, i) => h('div', { class: 'kpi rise ' + q[3], style: `animation-delay:${2.4 + i * .12}s` }, kp, `<div class="l">${q[0]}</div><div class="v">${q[1]}<small>GWh</small></div><div class="d">${q[2]}</div>`));
    h('div', { class: 'abs small', style: 'left:0;top:710px;width:1740px' }, bd, 'Unweighted and not probabilities. Named items are the ones outside the base on the previous slide; the upside excludes the unsized hotel dates and El Niño. J$ at the October average rate before GCT, fuel included.');
  }
});

/* ---------- 14 close ---------- */
slide({
  kick: 'Decisions and what we watch', title: () => `Keep the <em>3,439.5</em> total, re-cut the mix, watch five things`, min: 1, sound: 'off',
  notes: 'Three asks. One: the total is within 0.2%, so keep the AOP total of 3,439.5 and re-cut the class mix, RT50 down 33 and RT70 up 21. Two: confirm what sits behind the AOP other-commercial line of -14.7. Three: get reopening dates from the customers for the 40 hotels with none. <b>Then the monthly watch list: run rate first.</b> Close and take questions.',
  render(bd) {
    const L = h('div', { class: 'abs col', style: 'left:0;top:0;width:820px;gap:18px' }, bd);
    [['1', 'Hold the AOP total, re-cut the class mix', `Forecast ${f1(FY.y27)} vs AOP ${f1(AOP.end)} is ${sg(FY.y27 - AOP.end)} GWh (${pc((FY.y27 / AOP.end - 1) * 100)}). The mix is what differs: RT50 ${sg(D.fy_cls.RT50.y27 - D.held.RT50)}, RT70 ${sg(D.fy_cls.RT70.y27 - D.held.RT70)}.`], ['2', 'Confirm the AOP other-commercial line', `AOP ${sg(AOP.oth)} against ${sg(CUR.oth)} in the model. Windalco (${MN}12 GWh pilot) is the likely overlap.`], ['3', 'Get reopening dates for 40 hotels', 'Properties below 30% of pre-storm get no recovery until a reopening date is confirmed. Every ten points is 3.5 GWh.']].forEach((q, i) => h('div', { class: 'card rise', style: `animation-delay:${.2 + i * .25}s;display:flex;gap:22px;align-items:flex-start;padding:22px 26px` }, L, `<div style="font-size:60px;font-weight:700;color:var(--y);line-height:1">${q[0]}</div><div><div style="font-size:30px;font-weight:700;line-height:1.2">${q[1]}</div><div class="txt" style="font-size:22px;margin-top:6px">${q[2]}</div></div>`));
    const R = h('div', { class: 'abs card rise', style: 'left:860px;top:0;width:880px;animation-delay:.5s' }, bd, '<h4>Monthly watch list (proposed triggers)</h4>');
    const rows = [['Run rate', 'RT10 and RT20 vs forecast path', 'Two months more than 2% below', '34 GWh per 1%'], ['Hotels', 'Hotel reopening announcements', 'Any slip of a quarter or more', '3.5 GWh per 10 pts'], ['Industrial', 'Windalco and Alcoa billing', 'Windalco pilot confirmed', '12 GWh'], ['Weather', 'Temperature vs 0.26 °C Q1 anomaly', 'Q1 anomaly under 0.1 °C', '3.0 GWh per 0.1 °C'], ['Defection', 'Large self-generation customers: billing', 'Drop larger than the model level', 'about 6 GWh']];
    let t = '<table class="t"><tr><th style="text-align:left">Watch</th><th style="text-align:left">Measure</th><th style="text-align:left">Trigger</th><th>Size</th></tr>'; rows.forEach(r => t += `<tr><td><b style="color:#062552">${r[0]}</b></td><td style="text-align:left">${r[1]}</td><td style="text-align:left">${r[2]}</td><td class="yel">${r[3]}</td></tr>`); t += '</table>';
    h('div', { style: 'font-size:20px' }, R, t);
    R.querySelectorAll('th,td').forEach(e => { if (e.cellIndex === 1 || e.cellIndex === 2) e.style.textAlign = 'left'; });
    h('div', { class: 'abs', style: 'left:0;top:600px;width:1740px;text-align:center;font-size:42px;font-weight:700;letter-spacing:-.01em' }, bd, `${f1(FY.y27)} GWh <span class="mut" style="font-weight:500">in 2027, ${sg(moveTotal)} on 2026, with the recovery doing the work</span>`);
    h('div', { class: 'abs small', style: 'left:0;top:690px;width:1740px;text-align:center' }, bd, 'Basis: platform actuals to September 2026, with 2024 and 2025 for comparison. FY2026 outlook 3,284.5 GWh and FY2027 from the November 2026 forecast run and driver report.');
  }
});
