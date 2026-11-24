'use strict';
/* ---------- helpers ---------- */
const NS = 'http://www.w3.org/2000/svg';
const $ = (q, r = document) => r.querySelector(q);
function h(tag, a = {}, parent, html) { const e = document.createElement(tag); for (const k in a) { if (k === 'class') e.className = a[k]; else if (k === 'style') e.style.cssText = a[k]; else e.setAttribute(k, a[k]); } if (html != null) e.innerHTML = html; if (parent) parent.appendChild(e); return e; }
function S(tag, a = {}, parent, text) { const e = document.createElementNS(NS, tag); for (const k in a) e.setAttribute(k, a[k]); if (text != null) e.textContent = text; if (parent) parent.appendChild(e); return e; }
const MN = '−';
const nf = (v, d = 1) => Math.abs(v).toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d });
const f1 = v => (v < 0 ? MN : '') + nf(v, 1);
const sg = (v, d = 1) => (Math.abs(v) < Math.pow(10, -d) / 2 ? '' : v > 0 ? '+' : MN) + nf(v, d);
const pc = (v, d = 1) => sg(v, d) + '%';
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const lerp = (a, b, t) => a + (b - a) * t;
const ease = { out: t => 1 - Math.pow(1 - t, 3), io: t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2, lin: t => t, back: t => { const c = 1.4; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); } };
const lum = a => .299 * a[0] + .587 * a[1] + .114 * a[2];
const C = { bg: '#FFFFFF', ink: '#062552', mut: '#5F6B7A', dim: '#9AA7B7', y: '#E08A00', c: '#009FDA', b: '#0E4E95', neg: '#C62828', ok: '#2E7D32', grid: 'rgba(6,37,82,.10)' };
const CLN = { RT10: 'Residential (RT10)', RT20: 'Small commercial (RT20)', RT40: 'Commercial (RT40)', RT50: 'Large commercial (RT50)', 'RT60-ST': 'Street lighting (RT60)', RT70: 'Industrial (RT70)' };
const CLS = ['RT10', 'RT20', 'RT40', 'RT50', 'RT60-ST', 'RT70'];
const MON = D.months;
const sum = a => a.reduce((x, y) => x + y, 0);
/* ---------- tween manager ---------- */
const FAST = /[?&]fast/.test(location.search), FS = FAST ? 40 : 1;
if (FAST) document.body.classList.add('fast');
let Q = [];
function tween(dur, fn, o = {}) { const e = o.ease || ease.out, delay = (o.delay || 0) * 1000 / FS; dur = dur / FS; let id, t0 = null, dead = false; const step = ts => { if (dead) return; if (t0 === null) t0 = ts; const t = (ts - t0 - delay) / (dur * 1000); if (t < 0) { id = requestAnimationFrame(step); return; } const k = clamp(t, 0, 1); fn(e(k), k); if (k < 1) id = requestAnimationFrame(step); else if (o.done) o.done(); }; id = requestAnimationFrame(step); const c = () => { dead = true; cancelAnimationFrame(id); }; Q.push(c); return c; }
function later(sec, fn) { const id = setTimeout(fn, sec * 1000 / FS); Q.push(() => clearTimeout(id)); return id; }
function stopAll() { Q.forEach(c => c()); Q = []; }
function count(el, to, dur, o = {}) { const d = o.d == null ? 1 : o.d, from = o.from || 0; const fm = o.fmt || (v => o.sign ? sg(v, d) : f1(v)); tween(dur, k => { el.textContent = fm(lerp(from, to, k)) + (o.suf || ''); }, { delay: o.delay || 0 }); }
/* ---------- tooltip ---------- */
const tipEl = $('#tip');
function tip(ev, html) { tipEl.innerHTML = html; tipEl.style.opacity = 1; const w = tipEl.offsetWidth; let x = ev.clientX + 18; if (x + w > innerWidth - 8) x = ev.clientX - w - 18; tipEl.style.left = x + 'px'; tipEl.style.top = Math.min(ev.clientY + 18, innerHeight - tipEl.offsetHeight - 8) + 'px'; }
function tipOff() { tipEl.style.opacity = 0; }
/* ---------- colour ---------- */
const NEGc = [198, 40, 40], MIDc = [232, 239, 247], POSc = [0, 159, 218];
const rgb = a => `rgb(${a.map(Math.round).join(',')})`;
function divRGB(v, lim = 15) { if (v == null) return [225, 231, 240]; const t = Math.pow(clamp(Math.abs(v) / lim, 0, 1), .8); const to = v < 0 ? NEGc : POSc; return MIDc.map((m, i) => lerp(m, to[i], t)); }
const divColor = (v, lim) => rgb(divRGB(v, lim));
/* ---------- sound ---------- */
const Snd = (() => {
  let ctx = null, m, windG, lfoG, rainG, brown, white, on = false, sc = 'off', heatG, heatF, heatV, waveG;
  function mk() {
    ctx = new (window.AudioContext || window.webkitAudioContext)(); m = ctx.createGain(); m.gain.value = 0; m.connect(ctx.destination);
    const n = ctx.sampleRate * 6; brown = ctx.createBuffer(1, n, ctx.sampleRate); white = ctx.createBuffer(1, n, ctx.sampleRate);
    const b = brown.getChannelData(0), w = white.getChannelData(0); let last = 0;
    for (let i = 0; i < n; i++) { const r = Math.random() * 2 - 1; w[i] = r; last = (last + .02 * r) / 1.02; b[i] = last * 3.2; }
    const src = buf => { const s = ctx.createBufferSource(); s.buffer = buf; s.loop = true; s.start(); return s; };
    const bp = ctx.createBiquadFilter(); bp.type = 'bandpass'; bp.frequency.value = 380; bp.Q.value = .6; windG = ctx.createGain(); windG.gain.value = 0;
    src(brown).connect(bp); bp.connect(windG); windG.connect(m);
    const l1 = ctx.createOscillator(); l1.frequency.value = .17; lfoG = ctx.createGain(); lfoG.gain.value = 0; l1.connect(lfoG); lfoG.connect(windG.gain); l1.start();
    const l2 = ctx.createOscillator(); l2.frequency.value = .09; const l2g = ctx.createGain(); l2g.gain.value = 160; l2.connect(l2g); l2g.connect(bp.frequency); l2.start();
    const hp = ctx.createBiquadFilter(); hp.type = 'highpass'; hp.frequency.value = 2600; const lp = ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 9500;
    rainG = ctx.createGain(); rainG.gain.value = 0; src(white).connect(hp); hp.connect(lp); lp.connect(rainG); rainG.connect(m);
    // temperature slide: soft bells and a gentle sunrise swell through a warm echo, nothing sustained
    heatG = ctx.createGain(); heatG.gain.value = 1; const dl = ctx.createDelay(1); dl.delayTime.value = .33; const fb = ctx.createGain(); fb.gain.value = .36; const dlp = ctx.createBiquadFilter(); dlp.type = 'lowpass'; dlp.frequency.value = 2400; heatG.connect(m); heatG.connect(dl); dl.connect(dlp); dlp.connect(fb); fb.connect(dl); dlp.connect(m);
  }
  const set = (g, v, tc = .5) => g.gain.setTargetAtTime(v, ctx.currentTime, tc);
  function apply() {
    if (!ctx) return; set(m, on ? .9 : 0, .35);
    const cfg = { off: [0, 0], breeze: [.07, 0], hurricane: [.06, .01], calm: [.03, 0], heat: [0, 0] }[sc] || [0, 0];
    set(windG, cfg[0], .6); set(lfoG, cfg[0] * .55, .6); set(rainG, cfg[1], .6);
  }
  const SCL = [261.6, 293.7, 329.6, 392, 440, 523.3, 587.3, 659.3, 784, 880], SPK = [1046.5, 1174.7, 1318.5, 1568, 1760];
  function bell(f, v, when = 0) { const t = ctx.currentTime + when, g = ctx.createGain(); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + .012); g.gain.exponentialRampToValueAtTime(.0006, t + 2.3); g.connect(heatG); [[1, 1], [2, .26], [4.1, .06]].forEach(([q, a]) => { const o = ctx.createOscillator(), og = ctx.createGain(); o.type = 'sine'; o.frequency.value = f * q; og.gain.value = a; o.connect(og); og.connect(g); o.start(t); o.stop(t + 2.4); }); }
  return {
    get on() { return on; },
    toggle() { if (!ctx) mk(); ctx.resume(); on = !on; apply(); return on; },
    scene(n) { sc = n; apply(); },
    storm(p) { if (!ctx || sc !== 'hurricane') return; set(windG, .06 + .62 * p, .25); set(lfoG, .03 + .34 * p, .25); set(rainG, .01 + .34 * p, .25); },
    heat(p) {
      if (!ctx || !on || sc !== 'heat') return; const t = ctx.currentTime, n = [261.6, 329.6, 392].concat(p > .5 ? [493.9] : [], p > .8 ? [587.3] : []);
      n.forEach(f => { const o = ctx.createOscillator(), g = ctx.createGain(); o.type = 'sine'; o.frequency.value = f; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.012 + .016 * p, t + 1.1); g.gain.linearRampToValueAtTime(0, t + 3.3); o.connect(g); g.connect(heatG); o.start(t); o.stop(t + 3.4); });
      for (let j = 0, k = Math.round(p * 3); j < k; j++) bell(SPK[Math.floor(Math.random() * SPK.length)], .03, .2 + j * .23);
    },
    tick(f, v = .1) { if (!ctx || !on || sc !== 'heat') return; bell(SCL.reduce((a, b) => Math.abs(b - f) < Math.abs(a - f) ? b : a), v); },
    thunder(v = 1) {
      if (!ctx || !on) return; const t = ctx.currentTime;
      const s = ctx.createBufferSource(); s.buffer = brown; const lp = ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.setValueAtTime(1100, t); lp.frequency.exponentialRampToValueAtTime(80, t + 3.6);
      const g = ctx.createGain(); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(2.2 * v, t + .05); g.gain.exponentialRampToValueAtTime(.001, t + 4.4); s.connect(lp); lp.connect(g); g.connect(m); s.start(t, Math.random() * 2); s.stop(t + 4.6);
      const c = ctx.createBufferSource(); c.buffer = white; const bp = ctx.createBiquadFilter(); bp.type = 'bandpass'; bp.frequency.value = 1800; const cg = ctx.createGain(); cg.gain.setValueAtTime(.9 * v, t); cg.gain.exponentialRampToValueAtTime(.001, t + .35); c.connect(bp); bp.connect(cg); cg.connect(m); c.start(t, Math.random() * 3); c.stop(t + .4);
    }
  };
})();
/* ---------- rain canvas ---------- */
const Rain = (() => {
  const cv = $('#rain'), g = cv.getContext('2d'); const N = 900, d = []; for (let i = 0; i < N; i++) d.push({ x: Math.random() * 1920, y: Math.random() * 1080, v: 18 + Math.random() * 22, l: 14 + Math.random() * 26 });
  let inten = 0, tgt = 0, run = false, reg = null;
  function loop() {
    inten += (tgt - inten) * .06; g.clearRect(0, 0, 1920, 1080); g.save(); if (reg) { g.beginPath(); g.roundRect(reg[0], reg[1], reg[2], reg[3], 22); g.clip(); }
    if (inten < .01 && tgt === 0) { g.restore(); run = false; return; }
    const n = Math.floor(N * inten); g.strokeStyle = `rgba(190,215,245,${.16 + .3 * inten})`; g.lineWidth = 1.6; g.beginPath();
    for (let i = 0; i < n; i++) { const p = d[i]; g.moveTo(p.x, p.y); g.lineTo(p.x - p.l * .38, p.y + p.l); p.y += p.v * (1 + inten); p.x -= p.v * .38 * (1 + inten); if (p.y > 1090 || p.x < -40) { p.y = -30; p.x = Math.random() * 2100; } }
    g.stroke(); g.restore(); requestAnimationFrame(loop);
  }
  return { region(r) { reg = r; }, set(v) { tgt = v; if (!run && v > 0) { run = true; requestAnimationFrame(loop); } } };
})();
let flashReg = null;
function flash(v = .9) { const f = $('#flash'); const r = flashReg || [0, 0, 1920, 1080]; f.style.left = r[0] + 'px'; f.style.top = r[1] + 'px'; f.style.width = r[2] + 'px'; f.style.height = r[3] + 'px'; f.style.borderRadius = flashReg ? '22px' : '0'; tween(.55, k => { f.style.opacity = (1 - k) * v * (k < .12 ? k / .12 : 1); }, { ease: ease.lin }); }
/* ---------- charts ---------- */
let uid = 0;
function lineChart(parent, o) {
  const W = o.w, Ht = o.h, m = Object.assign({ l: 70, r: 30, t: 20, b: 44 }, o.m || {}), n = o.n, iw = W - m.l - m.r, ih = Ht - m.t - m.b;
  const X = i => m.l + iw * i / (n - 1), Y = v => m.t + ih * (1 - (v - o.y[0]) / (o.y[1] - o.y[0]));
  const svg = S('svg', { viewBox: `0 0 ${W} ${Ht}`, width: W, height: Ht, style: 'overflow:visible' }, parent); const id = 'cp' + (++uid);
  const ax = S('g', { class: 'axis' }, svg);
  for (let v = o.y[0]; v <= o.y[1] + 1e-9; v += o.y[2]) { S('line', { x1: m.l, x2: W - m.r, y1: Y(v), y2: Y(v), stroke: C.grid }, ax); S('text', { x: m.l - 12, y: Y(v) + 6, 'text-anchor': 'end' }, ax, (o.fmt || (q => q))(v)); }
  o.xl.forEach((t, i) => S('text', { x: X(i), y: Ht - m.b + 30, 'text-anchor': 'middle' }, ax, t));
  const cp = S('clipPath', { id }, S('defs', {}, svg)); const cr = S('rect', { x: 0, y: -40, width: 0, height: Ht + 80 }, cp);
  const body = S('g', { 'clip-path': `url(#${id})` }, svg); const D2 = (vals, a, b) => vals.slice(a, b + 1).map((v, j) => (j ? 'L' : 'M') + X(a + j).toFixed(1) + ',' + Y(v).toFixed(1)).join('');
  o.series.forEach(se => {
    const k = se.dashFrom;
    if (se.area) S('path', { d: D2(se.vals, 0, n - 1) + `L${X(n - 1)},${Y(o.y[0])}L${X(0)},${Y(o.y[0])}Z`, fill: se.color, opacity: .12 }, body);
    if (k == null) S('path', { d: D2(se.vals, 0, n - 1), fill: 'none', stroke: se.color, 'stroke-width': se.w || 4, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', ...(se.dash ? { 'stroke-dasharray': se.dash } : {}) }, body);
    else { S('path', { d: D2(se.vals, 0, k), fill: 'none', stroke: se.color, 'stroke-width': se.w || 4, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, body); S('path', { d: D2(se.vals, k, n - 1), fill: 'none', stroke: se.color, 'stroke-width': se.w || 4, 'stroke-dasharray': '3 11', 'stroke-linecap': 'round' }, body); }
    (se.dots || []).forEach(i => { S('circle', { cx: X(i), cy: Y(se.vals[i]), r: 7, fill: C.bg, stroke: se.color, 'stroke-width': 3 }, body); });
  });
  const over = S('g', {}, svg), cross = S('line', { y1: m.t, y2: Ht - m.b, stroke: 'rgba(6,37,82,.35)', 'stroke-width': 1.5, opacity: 0 }, over);
  const hit = S('rect', { x: m.l, y: m.t, width: iw, height: ih, fill: 'transparent' }, over);
  hit.addEventListener('mousemove', ev => { const r = svg.getBoundingClientRect(), sx = W / r.width, i = clamp(Math.round(((ev.clientX - r.left) * sx - m.l) / iw * (n - 1)), 0, n - 1); cross.setAttribute('x1', X(i)); cross.setAttribute('x2', X(i)); cross.setAttribute('opacity', 1); tip(ev, `<b>${o.xl[i]}</b><br>` + o.series.filter(q => q.vals[i] != null).map(q => `${q.name}: ${(o.tfmt || f1)(q.vals[i])}`).join('<br>')); });
  hit.addEventListener('mouseleave', () => { cross.setAttribute('opacity', 0); tipOff(); });
  return { svg, X, Y, over, reveal: k => cr.setAttribute('width', m.l + iw * k + 6), play: (dur, dl = 0, e) => tween(dur, k => cr.setAttribute('width', m.l + iw * k + 6), { delay: dl, ease: e || ease.io }) };
}
function waterfall(parent, o) {
  const W = o.w, Ht = o.h, m = Object.assign({ l: 24, r: 24, t: 50, b: 84 }, o.m || {}), iw = W - m.l - m.r, ih = Ht - m.t - m.b, n = o.steps.length, bw = iw / n * .66, gap = iw / n;
  const Y = v => m.t + ih * (1 - (v - o.y[0]) / (o.y[1] - o.y[0]));
  const svg = S('svg', { viewBox: `0 0 ${W} ${Ht}`, width: W, height: Ht, style: 'overflow:visible' }, parent);
  S('line', { x1: m.l, x2: W - m.r, y1: Y(o.y[0]), y2: Y(o.y[0]), stroke: 'rgba(6,37,82,.28)' }, svg);
  let run = 0; const bars = [];
  o.steps.forEach((st, i) => {
    const x = m.l + gap * i + (gap - bw) / 2; let a, b;
    if (st.t === 'total') { a = o.y[0]; b = st.v; run = st.v; } else { a = run; b = run + st.v; run = b; }
    const top = Math.min(Y(a), Y(b)), hgt = Math.abs(Y(a) - Y(b)), pos = st.t === 'total' ? null : st.v >= 0;
    const col = st.t === 'total' ? (st.col || C.y) : (pos ? C.c : C.neg);
    const g = S('g', {}, svg); const r = S('rect', { x, y: pos === false ? Y(a) : Y(a), width: bw, height: 0, rx: 5, fill: col }, g);
    const lab = S('text', { x: x + bw / 2, y: top - 12, 'text-anchor': 'middle', style: `font-size:${o.lf || 27}px;font-weight:700;fill:${st.t === 'total' ? C.ink : col}`, opacity: 0 }, g, '');
    String(st.l).split('\n').forEach((ln, j) => S('text', { x: x + bw / 2, y: Ht - m.b + 32 + j * (o.cf ? o.cf + 5 : 24), 'text-anchor': 'middle', style: 'font-size:' + (o.cf || 19) + 'px' }, g, ln));
    if (i < n - 1) S('line', { x1: x + bw, x2: x + gap, y1: Y(b), y2: Y(b), stroke: 'rgba(6,37,82,.28)', 'stroke-dasharray': '4 5' }, svg);
    r.addEventListener('mousemove', ev => tip(ev, `<b>${String(st.l).replace('\n', ' ')}</b><br>${st.t === 'total' ? f1(st.v) : sg(st.v)} GWh${st.sub ? '<br>' + st.sub : ''}`)); r.addEventListener('mouseleave', tipOff);
    bars.push({ r, lab, a, b, pos, st, top, hgt, x });
  });
  const play = (dl = 0, step = .42) => bars.forEach((q, i) => {
    tween(.7, k => {
      const hh = q.hgt * k; if (q.st.t === 'total' || q.pos) q.r.setAttribute('y', Y(q.a) - hh); else q.r.setAttribute('y', Y(q.a)); q.r.setAttribute('height', hh);
      q.lab.setAttribute('opacity', clamp(k * 1.6 - .3, 0, 1)); q.lab.setAttribute('y', (q.st.t === 'total' || q.pos ? Y(q.a) - hh : Y(q.a) + hh + 34) - (q.st.t === 'total' || q.pos ? 12 : 0));
      q.lab.textContent = q.st.t === 'total' ? f1(lerp(o.y[0], q.st.v, k)) : sg(q.st.v * k);
    }, { delay: dl + i * step });
  });
  return { svg, play, Y, bars };
}
function drawMap(parent, o) {
  const bb = MAP.bbox, vb = o.vb || [bb[0] - 30, bb[1] - 30, bb[2] - bb[0] + 60, bb[3] - bb[1] + 60];
  const svg = S('svg', { viewBox: vb.join(' '), width: o.w, height: o.w * vb[3] / vb[2], style: 'overflow:visible' }, parent);
  const defs = S('defs', {}, svg); const f = S('filter', { id: 'gl' + (++uid), x: '-20%', y: '-20%', width: '140%', height: '140%' }, defs); S('feGaussianBlur', { stdDeviation: 9 }, f); const fid = f.getAttribute('id');
  S('path', { d: MAP.outline, fill: 'rgba(0,159,218,.28)', filter: `url(#${fid})` }, svg);
  const cells = {}; const gm = S('g', {}, svg);
  Object.keys(MAP.cells).forEach(k => {
    const c = MAP.cells[k]; const p = S('path', { d: c.d, fill: o.fill ? o.fill(k) : '#1d3f6b', stroke: '#fff', 'stroke-width': 2.6, 'stroke-linejoin': 'round' }, gm); cells[k] = { p, c };
    if (o.hover) { p.addEventListener('mousemove', ev => tip(ev, o.hover(k))); p.addEventListener('mouseleave', tipOff); p.style.cursor = 'pointer'; }
  });
  const lg = S('g', { 'pointer-events': 'none' }, svg); const lab = {};
  if (o.labels) Object.keys(MAP.cells).forEach(k => { const c = MAP.cells[k]; const sh = k === 'Kingston & St Andrew' ? 'Kingston &\nSt Andrew' : k.replace('St. ', 'St '); const t = S('text', { x: c.cx, y: c.cy - (o.val ? 6 : -4), 'text-anchor': 'middle', style: `font-size:${o.lsz || 15}px;font-weight:700;fill:${o.lblc || '#062552'};paint-order:stroke;stroke:${o.lbls || 'rgba(255,255,255,.7)'};stroke-width:3px` }, lg); sh.split('\n').forEach((ln, j) => S('tspan', { x: c.cx, dy: j ? 17 : 0 }, t, ln)); lab[k] = t; });
  const vt = {}; if (o.val) Object.keys(MAP.cells).forEach(k => { const c = MAP.cells[k]; vt[k] = S('text', { x: c.cx, y: c.cy + (k === 'Kingston & St Andrew' ? 30 : 15), 'text-anchor': 'middle', style: `font-size:${(o.lsz || 15) + 3}px;font-weight:700;fill:${o.lblc || '#062552'};paint-order:stroke;stroke:${o.lbls || 'rgba(255,255,255,.7)'};stroke-width:3px` }, lg, ''); });
  return { svg, cells, vt, lab, defs, lg, vb, color(k, col, dur = .6) { const el = cells[k].p, from = el.getAttribute('fill'); el.setAttribute('fill', col); } };
}
/* map colour tween between two value sets */
function mapTo(mp, from, to, dur, lim = 15) {
  tween(dur, k => { Object.keys(mp.cells).forEach(n => { const a = divRGB(from[n], lim), b = divRGB(to[n], lim); const cc = a.map((v, i) => lerp(v, b[i], k)); mp.cells[n].p.setAttribute('fill', rgb(cc)); const dk = lum(cc) < 150; [mp.lab && mp.lab[n], mp.vt[n]].forEach(t => { if (t) { t.style.fill = dk ? '#fff' : '#062552'; t.style.stroke = dk ? 'rgba(6,37,82,.45)' : 'rgba(255,255,255,.6)'; } }); if (mp.vt[n]) { const v = to[n]; mp.vt[n].textContent = v == null ? '' : pc(lerp(from[n] == null ? v : from[n], v, k), 1); } }); });
}
function heatGrid(parent, o) {
  // o: cols[], rows[{l, vals[]}], fmt, color(v), cw, w
  const g = h('div', { class: 'hm', style: `grid-template-columns:${o.first || 150}px repeat(${o.cols.length},1fr);width:${o.w}px` }, parent);
  h('div', { class: 'h' }, g, ''); o.cols.forEach(c => h('div', { class: 'h' }, g, c));
  const cells = [];
  o.rows.forEach((r, ri) => { h('div', { class: 'r' }, g, r.l); r.vals.forEach((v, ci) => { const bgc = v == null ? 'rgba(6,37,82,.05)' : o.color(v, ri, ci); const mm = /rgb\((\d+),\s*(\d+),\s*(\d+)/.exec(bgc); const tc = mm && lum([+mm[1], +mm[2], +mm[3]]) < 150 ? '#fff' : '#062552'; const d = h('div', { style: `background:${bgc};color:${tc};${o.cs ? 'font-size:' + o.cs + 'px;' : ''}` }, g, v == null ? '' : o.fmt(v)); d.addEventListener('mousemove', ev => tip(ev, o.tt ? o.tt(ri, ci, v) : `${r.l} ${o.cols[ci]}: ${o.fmt(v)}`)); d.addEventListener('mouseleave', tipOff); cells.push({ d, ri, ci }); }); });
  return { g, play(dl = 0, step = .012) { cells.forEach((q, i) => later(dl + (q.ci + q.ri * .6) * step * 6, () => q.d.classList.add('in'))); } };
}
/* ---------- deck manager ---------- */
const SL = []; let cur = 0, t0 = null, showNotes = false;
function slide(d) { SL.push(d); }
function initDeck() {
  const root = $('#slides'), prog = $('#prog');
  SL.forEach((d, i) => { d.el = h('section', { class: 'slide', id: 's' + i }, root); const bar = h('i', {}, prog); bar.addEventListener('click', () => go(i)); d.bar = bar; });
  fit(); addEventListener('resize', fit);
  addEventListener('keydown', ev => {
    const k = ev.key; if (k === 'ArrowRight' || k === ' ' || k === 'PageDown' || k === 'Enter') { ev.preventDefault(); go(cur + 1); } else if (k === 'ArrowLeft' || k === 'PageUp' || k === 'Backspace') go(cur - 1);
    else if (k === 'Home') go(0); else if (k === 'End') go(SL.length - 1); else if (k === 's' || k === 'S') toggleSound(); else if (k === 'n' || k === 'N') toggleNotes(); else if (k === 'f' || k === 'F') fs(); else if (k === 'r' || k === 'R') go(cur);
  });
  $('#nav-l').onclick = () => go(cur - 1); $('#nav-r').onclick = () => go(cur + 1); $('#snd').onclick = toggleSound; $('#fsb').onclick = fs; $('#nts').onclick = toggleNotes;
  setInterval(tick, 1000); const q = +location.hash.slice(1); go(q > 0 && q <= SL.length ? q - 1 : 0);
}
function fit() { const s = Math.min(innerWidth / 1920, innerHeight / 1080), st = $('#stage'); st.style.transform = `translate(${(innerWidth - 1920 * s) / 2}px,${(innerHeight - 1080 * s) / 2}px) scale(${s})`; }
function fs() { if (!document.fullscreenElement) document.documentElement.requestFullscreen && document.documentElement.requestFullscreen(); else document.exitFullscreen(); }
function toggleSound() { const on = Snd.toggle(); $('#snd').textContent = on ? 'Sound on' : 'Sound off'; $('#snd').classList.toggle('on', on); Snd.scene(SL[cur].sound || 'off'); if (on && SL[cur].replay) go(cur); }
function toggleNotes() { showNotes = !showNotes; $('#notes').classList.toggle('on', showNotes); $('#nts').classList.toggle('on', showNotes); }
function go(i) {
  i = clamp(i, 0, SL.length - 1); stopAll(); tipOff(); Rain.set(0); Rain.region(null); flashReg = null; cur = i; if (t0 === null && i > 0) t0 = Date.now(); location.hash = i + 1;
  SL.forEach((d, j) => { d.el.classList.toggle('on', j === i); d.bar.className = j < i ? 'done' : j === i ? 'cur' : ''; });
  const d = SL[i]; d.el.innerHTML = `<div class="hd"><div class="kick">${i === 0 ? d.kick : '2027 Sales Outlook | ' + d.kick}</div><div class="ttl">${typeof d.title === 'function' ? d.title() : d.title}</div></div><div class="bd"></div>`;
  $('#fnum').textContent = (i + 1); Snd.scene(d.sound || 'off');
  $('#notes').innerHTML = '<b>Talk track, ' + d.min + ' min.</b> ' + d.notes;
  requestAnimationFrame(() => d.render($('.bd', d.el), d.el));
}
function tick() { const el = $('#tm'); if (t0 === null) { el.textContent = '00:00 / 20:00'; return; } const s = Math.floor((Date.now() - t0) / 1000); const bud = SL.slice(0, cur).reduce((a, d) => a + d.min, 0) * 60; el.textContent = String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0') + ' / 20:00'; el.classList.toggle('late', s > bud + SL[cur].min * 60 + 60); }
