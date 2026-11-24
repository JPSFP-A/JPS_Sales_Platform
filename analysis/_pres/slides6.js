/* parish recovery, two more views built on the RT10 parish slide: RT10 + RT20 together, and commercial (RT40 to RT70, Caribbean Cement carved out) */
function parishSlide(cfg) {
  const PD = D.parish2[cfg.key], isl = PD._island.yoy, MNF = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September'];
  slide({
    kick: cfg.kick, title: cfg.title, min: cfg.min, sound: 'breeze', notes: cfg.notes,
    render(bd) {
      const mw = h('div', { class: 'abs', style: 'left:0;top:0' }, bd); const vals = i => { const o = {}; PN.forEach(n => o[n] = PD[n].yoy[i]); return o; };
      let mi = 0, prev = vals(0);
      const mp = drawMap(mw, { w: 1010, fill: () => '#24385a', labels: true, val: true, lsz: 15, hover: n => `<b>${n}</b><br>${cfg.short}, ${MON[mi]} 2026 vs 2025: ${pc(PD[n].yoy[mi])}<br>Jan to Sep: ${pc(PD[n].ytd)}` });
      const cap = h('div', { class: 'abs', style: 'left:10px;top:420px;font-size:30px;font-weight:600' }, bd, '');
      const mb = h('div', { class: 'abs row', style: 'left:0;top:480px;gap:10px' }, bd); const btn = [];
      MON.slice(0, 9).forEach((m, i) => { const b = h('div', { class: 'btn', style: 'padding:9px 16px' }, mb, m); b.onclick = () => { stopPlay(); set(i); }; btn.push(b); });
      const pl = h('div', { class: 'btn on', style: 'padding:9px 18px' }, mb, '&#9654; Play'); let timer = null; const stopPlay = () => { if (timer) { clearInterval(timer); timer = null; pl.innerHTML = '&#9654; Play'; } };
      pl.onclick = () => { if (timer) stopPlay(); else { if (mi >= 8) set(0); pl.innerHTML = '&#10074;&#10074; Pause'; timer = setInterval(() => { if (mi >= 8) { stopPlay(); return; } set(mi + 1); }, 1500); Q.push(() => clearInterval(timer)); } };
      const rk = h('div', { class: 'abs card', style: 'left:1060px;top:0;width:680px;height:520px;padding:18px 24px' }, bd, `<h4>${cfg.card}</h4>`); const rows = {}; const RH = 33;
      const rbox = h('div', { style: 'position:relative;height:' + (13 * RH) + 'px;margin-top:6px' }, rk);
      PN.forEach(n => { const r = h('div', { style: `position:absolute;left:0;right:0;height:${RH}px;display:flex;align-items:center;transition:top .6s ease;font-size:20px` }, rbox, `<div style="width:230px;color:#2B3C55">${n}</div><div style="flex:1;position:relative;height:18px"><div class="bz" style="position:absolute;top:0;height:18px;border-radius:4px;transition:all .6s ease"></div><div style="position:absolute;left:50%;top:-3px;bottom:-3px;width:1px;background:rgba(6,37,82,.3)"></div></div><div class="vl" style="width:92px;text-align:right;font-weight:700;font-variant-numeric:tabular-nums"></div>`); rows[n] = r; });
      const lc = lineChart(h('div', { class: 'abs card', style: 'left:1060px;top:535px;width:680px;padding:8px 8px 0' }, bd), { w: 660, h: 225, n: 9, xl: MON.slice(0, 9), y: cfg.y, fmt: v => v + '%', tfmt: v => pc(v), m: { l: 58, r: 22, t: 40, b: 36 }, series: [{ name: cfg.isl, color: C.y, vals: isl, w: 4.5, area: true }] });
      S('text', { x: 14, y: 26, style: 'font-size:19px;font-weight:600;letter-spacing:.08em;text-transform:uppercase' }, lc.over, cfg.isl + ' island total'); lc.play(2.2);
      const mk = S('circle', { r: 9, fill: C.y, stroke: C.bg, 'stroke-width': 3 }, lc.over);
      function set(i) {
        const to = vals(i); mapTo(mp, prev, to, .7, cfg.lim); prev = to; mi = i; btn.forEach((b, j) => b.classList.toggle('on', j === i)); mk.setAttribute('cx', lc.X(i)); mk.setAttribute('cy', lc.Y(isl[i]));
        const order = PN.slice().sort((a, b) => to[a] - to[b]); order.forEach((n, r) => { const el = rows[n]; el.style.top = r * RH + 'px'; const v = to[n], bz = $('.bz', el), w = Math.min(Math.abs(v) / cfg.scale * 50, 50); bz.style.width = w + '%'; bz.style.left = v < 0 ? (50 - w) + '%' : '50%'; bz.style.background = divColor(v, cfg.lim); const vl = $('.vl', el); vl.textContent = pc(v); vl.style.color = v < 0 ? C.neg : C.c; });
        const w = WEST.map(n => to[n]); cap.innerHTML = `${MNF[i]} 2026: island ${pc(isl[i])}, west ${pc(sum(w) / w.length)} (simple average of five parishes)`;
      }
      set(0); later(1.2, () => pl.onclick());
    }
  });
}
parishSlide({
  key: 'res', kick: 'Storm normalisation: residential and small commercial by parish', min: .75, short: 'RT10 and RT20', card: 'Residential and small commercial (RT10 + RT20) vs same month 2025', isl: 'RT10 + RT20', lim: 15, scale: 40, y: [-20, 10, 10],
  title: () => `RT10 and RT20 together: the east is above 2025 and the west is <em>still down</em>`,
  notes: 'This puts residential and small commercial (RT10 plus RT20) together by parish. They are the two classes that follow households and local trade. January and February 2026 were 11 to 16% below last year across the island, and the island has been above last year since July. <b>In September Westmoreland is still 6.3% below and Hanover 3.7%. St Elizabeth, St James, St Ann and Trelawny are within 1% of last year, and Clarendon, Manchester, St Mary, Portland, St Catherine, Kingston and St Andrew and St Thomas are all above.</b> Over January to September Westmoreland is down 25%, St Elizabeth 17%, Hanover 11%, St James 11% and Trelawny 9%. What is left in the west is part of the 2027 recovery.'
});
parishSlide({
  key: 'com', kick: 'Storm normalisation: commercial by parish', min: .75, short: 'Commercial', card: 'Commercial (RT40 to RT70, ex Caribbean Cement) vs same month 2025', isl: 'RT40 to RT70', lim: 25, scale: 50, y: [-25, 5, 5],
  title: () => `Commercial is <em>8% below 2025</em>: the storm in the west, Alcoa in Clarendon`,
  notes: 'Commercial here is everything above small commercial, RT40 to RT70, with Caribbean Cement carved out because the storm did not touch it. The island is 8.4% below last year for January to September. February was the low at 19.1% below, the gap narrowed to 1.9% in May, and it widened again to 6.9% in August and 9.7% in September as Alcoa came off the grid. Year to date the widest gaps are St James at 27% and St Elizabeth at 23%, then Westmoreland at 13%. <b>In September Clarendon is 49.6% below because Alcoa bought 0.6 GWh from the grid against 6.9 a year ago. St James is 21.3% below and St Elizabeth 11.7%, while Westmoreland, Trelawny, St Mary, Manchester and St Thomas are above last year.</b> The storm-hit part of this is what the normalisation line in the AOP is built to recover. Alcoa sits in the defection line.'
});
