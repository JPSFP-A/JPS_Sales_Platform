slide({
  kick: 'Temperature', title: () => `Temperature adds <em>${sg(AOP.temp)} GWh</em>, all in RT10 and RT20, two thirds of it by June`, min: 1.25, sound: 'heat',
  notes: 'Temperature is worth +7.1 GWh in the 2027 AOP and all of it sits in the residential and small commercial classes. The engine takes a forecast island-wide temperature anomaly against the 2023 to 2025 mean, converts it to load at 1.93% per degree, and applies it to RT10 and the residential part of RT20. <b>RT10 carries +4.6, RT20 residential +1.1, and +1.4 comes from premises added during the year. RT40 to RT70 carry none.</b> The anomaly is largest in the first quarter, 0.37°C in March, which fits the WMO view that El Niño is established and likely to last through February 2027, so two thirds of the effect lands by June. By parish it follows load: Kingston and St Andrew about 2.3 GWh, St Catherine 1.4 and St James 0.7. Each 0.1 degree held all year is worth about 3.7 GWh and a normal year takes the 7.1 out. Use the slider to show it. Turn the sound on to hear the temperature build month by month.',
  render(bd) {
    const wt = AOP.temp, sub = D.aop.drivers[1].sub, c10 = sub[0].gwh, c20 = sub[1].gwh, cnew = wt - c10 - c20, an = D.anom, lp = D.loadpct, r10 = D.cls.RT10.y27, r20 = D.cls.RT20.y27;
    const b10 = lp.map((l, i) => l / 100 * r10[i]), b20 = lp.map((l, i) => l / 100 * r20[i]), s10 = sum(b10), s20 = sum(b20);
    const e10 = b10.map(v => c10 * v / s10), e20 = b20.map(v => c20 * v / s20), en = e10.map((v, i) => cnew * (v + e20[i]) / (c10 + c20)), tot = e10.map((v, i) => v + e20[i] + en[i]);
    const RES = D.parish2.res, PNS = Object.keys(RES).filter(k => k !== '_island'), TL = sum(PNS.map(k => RES[k].gwh26)), share = {}; PNS.forEach(k => share[k] = RES[k].gwh26 / TL);
    const per01 = wt / (sum(an) / 12 / .1); let mult = 1, shown = 0, lastM = -1;
    // left: the chain from anomaly to load to GWh
    const cw = h('div', { class: 'abs card', style: 'left:0;top:0;width:1060px;height:742px;padding:6px 8px 0' }, bd);
    const W = 1040, ml = 74, iw = 940, slot = iw / 12, bw = 46, svg = S('svg', { viewBox: `0 0 ${W} 730`, width: W, height: 730, style: 'overflow:visible' }, cw);
    const dg = S('defs', {}, svg), g1 = S('linearGradient', { id: 'wg', x1: 0, y1: 1, x2: 0, y2: 0 }, dg); S('stop', { offset: '0%', 'stop-color': '#F08A3D' }, g1); S('stop', { offset: '100%', 'stop-color': '#FFD21F' }, g1);
    const sg2 = S('radialGradient', { id: 'sun' }, dg); S('stop', { offset: '0%', 'stop-color': '#FFE680', 'stop-opacity': 1 }, sg2); S('stop', { offset: '55%', 'stop-color': '#FFB300', 'stop-opacity': .55 }, sg2); S('stop', { offset: '100%', 'stop-color': '#FFB300', 'stop-opacity': 0 }, sg2);
    const hd = (y, t) => S('text', { x: 12, y, style: 'font-size:18px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;fill:#5F6B7A' }, svg, t);
    hd(32, '1  Forecast temperature anomaly, °C above the 2023 to 2025 mean'); hd(240, '2  Applied to load: 1.93% per °C, % of residential load'); hd(396, '3  Added to sales, GWh');
    const P1 = [54, 150, .4], P2 = [260, 88, .8], P3 = [418, 190, 1.2];
    const yy = (P, v) => P[0] + P[1] * (1 - v / P[2]);
    [[P1, [0, .2, .4], v => v.toFixed(1)], [P2, [0, .4, .8], v => v.toFixed(1) + '%'], [P3, [0, .6, 1.2], v => v.toFixed(1)]].forEach(([P, ts, f]) => ts.forEach(v => { S('line', { x1: ml, x2: ml + iw, y1: yy(P, v), y2: yy(P, v), stroke: C.grid }, svg); S('text', { x: ml - 10, y: yy(P, v) + 6, 'text-anchor': 'end', style: 'font-size:16px' }, svg, f(v)); }));
    MON.forEach((m, i) => S('text', { x: ml + slot * (i + .5), y: 636, 'text-anchor': 'middle', style: 'font-size:19px' }, svg, m));
    const q1 = S('rect', { x: ml + 2, y: 42, width: slot * 3 - 4, height: 580, rx: 8, fill: '#FFB300', opacity: .07 }, svg); S('text', { x: ml + slot * 1.5, y: 658, 'text-anchor': 'middle', style: 'font-size:16px;font-weight:700;fill:#B26A00' }, svg, 'First quarter, 36% of the year');
    const bars = MON.map((m, i) => {
      const x = ml + slot * i + (slot - bw) / 2, mk = (fill, op) => S('rect', { x, y: 0, width: bw, height: 0, rx: 4, fill }, svg), t = (sz, col) => S('text', { x: x + bw / 2, y: 0, 'text-anchor': 'middle', style: `font-size:${sz}px;font-weight:700;fill:${col}`, opacity: 0 }, svg, '');
      const o = { x, a: mk('url(#wg)'), at: t(17, '#062552'), l: mk('#F5A73B'), lt: t(16, '#7A4B00'), s10: mk(C.b), s20: mk(C.c), sn: mk('#9DB4D0'), tt: t(17, '#062552') };
      [o.a, o.l, o.s10, o.s20, o.sn].forEach(r => { r.addEventListener('mousemove', ev => tip(ev, `<b>${MON[i]} 2027</b><br>Anomaly +${(an[i] * mult).toFixed(2)} °C<br>Load effect ${(lp[i] * mult).toFixed(2)}%<br>${sg(tot[i] * mult, 2)} GWh: RT10 ${sg(e10[i] * mult, 2)}, RT20 ${sg(e20[i] * mult, 2)}, new premises ${sg(en[i] * mult, 2)}`)); r.addEventListener('mouseleave', tipOff); });
      return o;
    });
    // legend for panel 3
    [['RT10', C.b], ['RT20 residential', C.c], ['Premises added in the year', '#9DB4D0']].reduce((x, [n, c]) => { S('rect', { x, y: 392, width: 14, height: 14, rx: 3, fill: c }, svg); const tx = S('text', { x: x + 20, y: 404, style: 'font-size:16px' }, svg, n); return x + 20 + n.length * 8.4 + 20; }, 330);
    const ph = S('line', { x1: 0, x2: 0, y1: 42, y2: 622, stroke: '#E08A00', 'stroke-width': 2.5, 'stroke-dasharray': '6 5', opacity: 0 }, svg);
    const sun = S('g', { transform: 'translate(985,34)' }, svg), sunG = S('circle', { r: 30, fill: 'url(#sun)' }, sun), sunC = S('circle', { r: 11, fill: '#FFC400' }, sun);
    const rd = S('text', { x: 12, y: 704, style: 'font-size:22px;font-weight:700;fill:#062552' }, svg, '');
    const paint = up => {
      let cum10 = 0, cum20 = 0, cumN = 0, cp = {};
      bars.forEach((b, i) => {
        const f = clamp(up - i, 0, 1), set = (r, top, hh) => { r.setAttribute('y', top); r.setAttribute('height', Math.max(hh, 0)); };
        const ha = P1[1] * Math.min(an[i] * mult / P1[2], 1) * f, hl = P2[1] * Math.min(lp[i] * mult / P2[2], 1) * f, k10 = e10[i] * mult / P3[2] * P3[1] * f, k20 = e20[i] * mult / P3[2] * P3[1] * f, kn = en[i] * mult / P3[2] * P3[1] * f, base = P3[0] + P3[1];
        set(b.a, P1[0] + P1[1] - ha, ha); set(b.l, P2[0] + P2[1] - hl, hl); set(b.s10, base - k10, k10); set(b.s20, base - k10 - k20, k20); set(b.sn, base - k10 - k20 - kn, kn);
        b.at.setAttribute('y', P1[0] + P1[1] - ha - 8); b.at.setAttribute('opacity', f > .6 ? 1 : 0); b.at.textContent = (an[i] * mult).toFixed(2);
        b.lt.setAttribute('y', P2[0] + P2[1] - hl - 7); b.lt.setAttribute('opacity', f > .6 ? 1 : 0); b.lt.textContent = (lp[i] * mult).toFixed(2);
        b.tt.setAttribute('y', base - k10 - k20 - kn - 8); b.tt.setAttribute('opacity', f > .6 ? 1 : 0); b.tt.textContent = (tot[i] * mult).toFixed(2);
        cum10 += e10[i] * mult * f; cum20 += e20[i] * mult * f; cumN += en[i] * mult * f; PNS.forEach(n => cp[n] = (cp[n] || 0) + tot[i] * mult * f * share[n]);
      });
      const mi = clamp(Math.floor(up), 0, 11), cur = up > 0 ? clamp(Math.ceil(up) - 1, 0, 11) : 0;
      ph.setAttribute('opacity', up > 0 && up < 12 ? 1 : 0); const px = ml + slot * (clamp(up, 0, 12) - .5); ph.setAttribute('x1', px); ph.setAttribute('x2', px);
      const p = up > 0 ? an[cur] * mult / .4 : 0; sunG.setAttribute('r', 22 + 34 * clamp(p, 0, 1.4)); sunC.setAttribute('r', 9 + 8 * clamp(p, 0, 1.4));
      rd.textContent = up > 0 ? `${MON[cur]}: +${(an[cur] * mult).toFixed(2)} °C, ${(lp[cur] * mult).toFixed(2)}% of residential load, ${sg(tot[cur] * mult, 2)} GWh` : '';
      paintSide(cum10, cum20, cumN, cp);
      return cur;
    };
    // right: by rate class
    const rc = h('div', { class: 'abs card', style: 'left:1100px;top:0;width:640px;height:250px;padding:14px 22px' }, bd, '<h4>By rate class, GWh</h4>');
    const crow = [['RT10 residential', C.b], ['RT20 residential', C.c], ['Premises added in the year', '#9DB4D0'], ['RT40 to RT70', C.dim]], cr = [];
    crow.forEach(([n, col], i) => { const r = h('div', { style: 'display:flex;align-items:center;height:36px;font-size:20px' }, rc, `<div style="width:230px;color:#2B3C55">${n}</div><div style="flex:1;position:relative;height:20px"><div class="bz" style="position:absolute;left:0;top:0;height:20px;width:0;border-radius:4px;background:${col}"></div></div><div class="vl" style="width:90px;text-align:right;font-weight:700;font-variant-numeric:tabular-nums">0.0</div>`); cr.push(r); });
    const crt = h('div', { style: 'display:flex;align-items:center;height:38px;font-size:21px;font-weight:700;color:var(--ink);border-top:2px solid var(--ink);margin-top:4px' }, rc, '<div style="width:230px">Total</div><div style="flex:1"></div><div class="vl" style="width:90px;text-align:right">0.0</div>');
    // right: by parish map
    const pc2 = h('div', { class: 'abs card', style: 'left:1100px;top:256px;width:640px;height:322px;padding:12px 18px' }, bd, '<h4>By parish, GWh, on residential and small commercial load</h4>');
    const mwrap = h('div', { style: 'margin-top:2px' }, pc2); const mpv = {}; const maxV = Math.max(...PNS.map(n => wt * share[n]));
    const mp = drawMap(mwrap, { w: 600, fill: () => '#FBE9C9', labels: true, val: true, lsz: 13, hover: n => `<b>${n}</b><br>${sg(wt * share[n] * mult, 2)} GWh at ${(share[n] * 100).toFixed(1)}% of residential and small commercial load` });
    const warm = v => { const t = clamp(v / maxV, 0, 1), a = [251, 233, 201], b = [224, 112, 27]; return a.map((x, i) => Math.round(lerp(x, b[i], Math.pow(t, .8)))); };
    function paintSide(c10v, c20v, cnv, cp) {
      const vals = [c10v, c20v, cnv, 0], full = [c10, c20, cnew, 1];
      cr.forEach((r, i) => { $('.bz', r).style.width = (vals[i] / 5 * 100) + '%'; $('.vl', r).textContent = i === 3 ? '0.0' : sg(vals[i]); }); $('.vl', crt).textContent = sg(c10v + c20v + cnv);
      PNS.forEach(n => { const v = cp[n] || 0; mp.cells[n].p.setAttribute('fill', `rgb(${warm(v / (mult || 1)).join(',')})`); const dk = lum(warm(v / (mult || 1))) < 150; [mp.lab && mp.lab[n], mp.vt[n]].forEach(t => { if (t) { t.style.fill = dk ? '#fff' : '#062552'; t.style.stroke = dk ? 'rgba(80,30,0,.45)' : 'rgba(255,255,255,.6)'; } }); if (mp.vt[n]) mp.vt[n].textContent = sg(v, 2); });
    }
    // scenario slider
    const sl = h('div', { class: 'abs card', style: 'left:1100px;top:592px;width:640px;height:150px;padding:10px 22px' }, bd, `<div style="display:flex;justify-content:space-between;align-items:baseline"><h4 style="margin:0">What if the anomaly is different?</h4><span class="small" style="font-size:16px">0.1 °C all year is ${nf(per01, 1)} GWh</span></div><input id="sl" type="range" min="0" max="200" value="100" step="5" style="width:100%;accent-color:#009FDA;margin-top:8px"><div style="display:flex;justify-content:space-between;font-size:15px;color:var(--mut)"><span>0% (normal year)</span><span>100% (forecast)</span><span>200%</span></div><div style="display:flex;gap:34px;align-items:baseline;margin-top:6px"><div><span class="small">Anomaly </span><b id="sv" style="font-size:26px">100%</b></div><div><span class="small">Weather effect </span><b id="sw" style="font-size:26px;color:var(--y)">${sg(wt)}</b></div><div><span class="small">Against forecast </span><b id="sd" style="font-size:26px">0.0</b></div></div>`);
    $('#sl', sl).oninput = ev => { mult = ev.target.value / 100; $('#sv', sl).textContent = ev.target.value + '%'; $('#sw', sl).textContent = sg(wt * mult); const d = wt * mult - wt; $('#sd', sl).textContent = Math.abs(d) < .05 ? '0.0' : sg(d); $('#sd', sl).style.color = d < 0 ? C.neg : d > 0 ? C.c : '#062552'; paint(12); Snd.heat(clamp(an[2] * mult / .4, 0, 1.2)); Snd.tick(260 + 480 * clamp(mult, 0, 2) / 2, .08); };
    h('div', { class: 'abs btn', style: 'left:0;top:760px' }, bd, '&#8635; Replay').onclick = () => go(cur);
    if (!Snd.on) h('div', { class: 'abs pill', style: 'left:150px;top:766px' }, bd, 'Press S to hear the temperature build');
    paint(0);
    tween(13.5, (k) => { const up = k * 12, cur = paint(up); if (up > 0 && cur !== lastM) { lastM = cur; Snd.heat(clamp(an[cur] / .4, 0, 1)); Snd.tick(240 + 560 * an[cur] / .4, .09); } }, { delay: .6, ease: ease.lin });
    later(14.3, () => paint(12));
  }
});
