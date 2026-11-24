// Helpers for the PowerPoint build: deck context, formatting, frame, waterfall, bars, tables, maps.
const fs = require('fs'), vm = require('vm');
const pptxgen = require('pptxgenjs');
const ROOT = 'C:/Projects/Sales_Platform/analysis/_pres/';
// ---- context: run the deck scripts so every number comes from the same code as the web deck
const html = fs.readFileSync('C:/Projects/Sales_Platform/analysis/_deliverables_Nov2026/JPS_2027_Sales_Outlook_Presentation.html', 'utf8');
const scripts = [...html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m => m[1]);
const mk = () => { const f = function () { }; return new Proxy(f, { get: (t, k) => (k === Symbol.toPrimitive ? () => '' : k === 'length' ? 0 : k === 'then' ? undefined : mk()), apply: () => mk(), construct: () => mk(), set: () => true }); };
const ctx = { console, setTimeout: () => 0, clearTimeout() { }, setInterval: () => 0, clearInterval() { }, requestAnimationFrame: () => 0, cancelAnimationFrame() { }, Math, JSON, Date, Array, Object, String, Number, parseFloat, parseInt, isNaN, Set, Map, Promise, RegExp, Error, Infinity, NaN };
ctx.window = ctx; ctx.document = mk(); ctx.location = { search: '', hash: '' }; ctx.navigator = mk(); ctx.localStorage = mk(); ctx.AudioContext = function () { return mk(); }; ctx.addEventListener = () => { }; ctx.innerWidth = 1920; ctx.innerHeight = 1080; ctx.getComputedStyle = () => mk();
vm.createContext(ctx);
scripts.forEach((s, i) => { try { vm.runInContext(s, ctx, { filename: 'script' + i }); } catch (e) { /* DOM-only code stops here */ } });
const ev = expr => JSON.parse(vm.runInContext('JSON.stringify(' + expr + ')', ctx));
const EX = JSON.parse(fs.readFileSync(ROOT + 'deck_export.json', 'utf8'));
const MAPJ = JSON.parse(fs.readFileSync(ROOT + 'map.json', 'utf8'));
const LOGO = 'image/png;base64,' + fs.readFileSync(ROOT + 'logo.b64', 'utf8').trim();
// ---- formatting, same conventions as the web deck
const MN = '\u2212';
const nf = (v, d = 1) => Math.abs(v).toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d });
const f1 = v => (v < 0 ? MN : '') + nf(v, 1);
const sg = (v, d = 1) => (Math.abs(v) < Math.pow(10, -d) / 2 ? '' : v > 0 ? '+' : MN) + nf(v, d);
const pc = (v, d = 1) => sg(v, d) + '%';
const sum = a => a.reduce((x, y) => x + y, 0);
const g = (a, b) => (a / b - 1) * 100;
const strip = h => String(h || '').replace(/<br\s*\/?>/gi, ' ').replace(/<[^>]+>/g, '').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&#9679;/g, '\u25CF').replace(/\s+/g, ' ').trim();
// ---- palette
const C = { ink: '062552', cyan: '009FDA', blue: '0E4E95', neg: 'C62828', ok: '2E7D32', amber: 'E08A00', mut: '5F6B7A', dim: '9AA7B7', grid: 'E3EAF2', panel: 'F4F8FC', call: 'E6F4FB', white: 'FFFFFF', txt: '2B3C55', lblue: '8FD3EE', grey: '9DB4D0' };
const FONT = 'Calibri';
const pres = new pptxgen();
pres.layout = 'LAYOUT_WIDE'; pres.author = 'JPS Financial Planning'; pres.title = '2027 Sales Outlook';
const shadow = () => ({ type: 'outer', color: '000000', blur: 6, offset: 1.5, angle: 90, opacity: 0.10 });
// runs from a title with <em> parts
function titleRuns(h, size, color) { const out = []; String(h).replace(/<br\s*\/?>/gi, '\n').split(/(<em>.*?<\/em>)/g).forEach(p => { if (!p) return; const em = /^<em>/.test(p); const t = p.replace(/<[^>]+>/g, '').replace(/&amp;/g, '&'); if (t) out.push({ text: t, options: { color: em ? C.cyan : color, bold: true, fontSize: size, fontFace: FONT } }); }); return out; }
let PAGE = 0;
function frame(n, opts = {}) {
  const sl = pres.addSlide(); sl.background = { color: C.white }; PAGE = n;
  // the parts are written in the original 19 slide order; the deck now has 16 slides in the order set in order.js
  const OLD2NEW = { 1: 1, 12: 2, 5: 3, 3: 4, 4: 5, 6: 6, 7: 7, 8: 8, 20: 9, 21: 10, 13: 11, 14: 12, 15: 13, 17: 14, 22: 15, 18: 16, 2: 17, 19: 18 };
  const pos = OLD2NEW[n];
  const e = pos ? EX.slides[pos - 1] : { kick: 'dropped', title: 'dropped', notes: '' };
  sl.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: 0.5, w: 0.09, h: 0.95, fill: { color: C.cyan }, line: { color: C.cyan, width: 0 } });
  sl.addText('2027 SALES OUTLOOK  |  ' + strip(e.kick).toUpperCase(), { x: 0.72, y: 0.46, w: 9.6, h: 0.3, fontFace: FONT, fontSize: 11, bold: true, color: C.cyan, charSpacing: 2, margin: 0 });
  sl.addText(titleRuns(e.title, 26, C.ink), { x: 0.72, y: 0.78, w: 10.4, h: 0.7, fontFace: FONT, valign: 'top', margin: 0, fit: 'shrink' });
  sl.addImage({ data: LOGO, x: 11.55, y: 0.38, w: 1.28, h: 0.44 });
  sl.addText((pos || n) + '   Jamaica Public Service  |  2027 Sales Outlook', { x: 0.5, y: 7.08, w: 6, h: 0.28, fontFace: FONT, fontSize: 10, bold: true, color: C.ink, margin: 0 });
  sl.addText('CONFIDENTIAL', { x: 5.2, y: 7.04, w: 2.9, h: 0.34, fontFace: FONT, fontSize: 14, bold: true, color: 'C9D1DC', align: 'center', charSpacing: 3, margin: 0 });
  if (e.notes) sl.addNotes(strip(e.notes));
  return sl;
}
function card(sl, x, y, w, h, o = {}) { sl.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill: { color: o.fill || C.white }, line: { color: o.line || C.grid, width: 0.75 }, shadow: o.shadow === false ? undefined : shadow() }); }
function kpi(sl, x, y, w, h, label, value, detail, accent = C.blue, o = {}) {
  card(sl, x, y, w, h); sl.addShape(pres.shapes.RECTANGLE, { x, y, w: 0.07, h, fill: { color: accent }, line: { color: accent, width: 0 } });
  sl.addText(label.toUpperCase(), { x: x + 0.2, y: y + 0.07, w: w - 0.3, h: 0.25, fontFace: FONT, fontSize: o.lf || 9.5, bold: true, color: C.mut, charSpacing: 1, margin: 0 });
  const dh = o.dh || 0.3;
  sl.addText(value, { x: x + 0.2, y: y + 0.27, w: w - 0.3, h: Math.max(h - 0.27 - dh, 0.28), fontFace: FONT, fontSize: o.vf || 24, bold: true, color: o.vc || C.ink, margin: 0, valign: 'middle' });
  if (detail) sl.addText(detail, { x: x + 0.2, y: y + h - dh, w: w - 0.3, h: dh - 0.04, fontFace: FONT, fontSize: o.df || 10, color: o.dc || C.mut, margin: 0, valign: 'top' });
}
function head(sl, x, y, w, text, o = {}) { sl.addText(text.toUpperCase(), { x, y, w, h: 0.28, fontFace: FONT, fontSize: o.size || 10.5, bold: true, color: C.mut, charSpacing: 1, margin: 0 }); }
function callout(sl, x, y, w, h, text, o = {}) { sl.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill: { color: o.fill || C.call }, line: { color: o.line || C.cyan, width: 1 } }); sl.addText(text, { x: x + 0.15, y, w: w - 0.3, h, fontFace: FONT, fontSize: o.size || 14, bold: o.bold !== false, color: C.ink, valign: 'middle', margin: 0 }); }
// ---- shape waterfall
function waterfall(sl, o) {
  const { x, y, w, h, steps, yMin, yMax } = o, n = steps.length, gap = w / n, bw = gap * 0.62, top = y + (o.topPad || 0.35), bot = y + h - (o.botPad || 0.7), Y = v => bot - (bot - top) * (v - yMin) / (yMax - yMin);
  sl.addShape(pres.shapes.LINE, { x, y: bot, w, h: 0, line: { color: 'B8C4D2', width: 0.75 } });
  let run = 0;
  steps.forEach((s, i) => {
    const bx = x + gap * i + (gap - bw) / 2; let a, b;
    if (s.t === 'total') { a = yMin; b = s.v; run = s.v; } else { a = run; b = run + s.v; run = b; }
    const col = s.t === 'total' ? (s.col || C.ink) : (s.v >= 0 ? C.cyan : C.neg), ty = Math.min(Y(a), Y(b)), hh = Math.max(Math.abs(Y(a) - Y(b)), 0.02);
    sl.addShape(pres.shapes.RECTANGLE, { x: bx, y: ty, w: bw, h: hh, fill: { color: col }, line: { color: col, width: 0 } });
    const lab = s.t === 'total' ? f1(s.v) : sg(s.v);
    const below = s.t !== 'total' && s.v < 0;
    sl.addText(lab, { x: bx - 0.3, y: below ? ty + hh + 0.02 : ty - 0.3, w: bw + 0.6, h: 0.28, fontFace: FONT, fontSize: o.lf || 12, bold: true, color: s.t === 'total' ? C.ink : col, align: 'center', margin: 0 });
    sl.addText(String(s.l).replace(/\n/g, '\n'), { x: bx - 0.3, y: bot + 0.06, w: bw + 0.6, h: 0.6, fontFace: FONT, fontSize: o.cf || 10, color: C.txt, align: 'center', valign: 'top', margin: 0 });
    if (i < n - 1) sl.addShape(pres.shapes.LINE, { x: bx + bw, y: Y(b), w: gap - bw, h: 0, line: { color: 'B8C4D2', width: 0.75, dashType: 'dash' } });
  });
}
// ---- horizontal diverging bars from shapes
function hbars(sl, o) {
  const { x, y, w, rows, rh = 0.3, labW = 2, max, fmt = v => sg(v), lf = 11 } = o, mx = max || Math.max(...rows.map(r => Math.abs(r.v))), cx = x + labW + (w - labW) / 2, half = (w - labW) / 2 - 0.65;
  sl.addShape(pres.shapes.LINE, { x: cx, y: y - 0.02, w: 0, h: rows.length * rh + 0.04, line: { color: 'B8C4D2', width: 0.75 } });
  rows.forEach((r, i) => {
    const yy = y + i * rh, bw = Math.max(Math.abs(r.v) / mx * half, 0.02), col = r.col || (r.v < 0 ? C.neg : C.cyan);
    sl.addText(r.l, { x, y: yy, w: labW - 0.1, h: rh, fontFace: FONT, fontSize: lf, color: C.txt, valign: 'middle', margin: 0 });
    sl.addShape(pres.shapes.RECTANGLE, { x: r.v < 0 ? cx - bw : cx, y: yy + rh * 0.18, w: bw, h: rh * 0.64, fill: { color: col }, line: { color: col, width: 0 } });
    sl.addText(r.text || fmt(r.v), { x: r.v < 0 ? cx - bw - 0.75 : cx + bw + 0.05, y: yy, w: 0.7, h: rh, fontFace: FONT, fontSize: lf, bold: true, color: r.v < 0 ? C.neg : C.blue, align: r.v < 0 ? 'right' : 'left', valign: 'middle', margin: 0 });
  });
}
// ---- tables
const bd = (c = C.grid, pt = 0.75) => ({ type: 'solid', pt, color: c });
const nob = { type: 'none' };
function table(sl, rows, o) {
  // rows: array of arrays of strings or {text, options}; first row header
  const body = rows.map((r, ri) => r.map((c, ci) => { const cell = typeof c === 'object' && c !== null && 'text' in c ? c : { text: String(c) }; const op = Object.assign({ fontFace: FONT, fontSize: o.fs || 11, color: ri === 0 ? C.mut : C.txt, bold: ri === 0, align: ci === 0 ? 'left' : 'right', valign: 'middle', border: [nob, nob, bd(ri === 0 ? C.ink : C.grid, ri === 0 ? 1.25 : 0.5), nob], margin: [0.02, 0.08, 0.02, 0.08] }, cell.options || {}); if (ri === 0) { cell.text = String(cell.text).toUpperCase(); op.fontSize = o.hfs || 9; } return { text: cell.text, options: op }; }));
  sl.addTable(body, { x: o.x, y: o.y, w: o.w, colW: o.colW, rowH: o.rowH || 0.27, autoPage: false });
}
const cl = v => ({ options: { color: v < 0 ? C.neg : C.blue, bold: false } });
// ---- map from the deck's own parish shapes
function mapShapes(sl, o) {
  const { x, y, w, fills = {}, labels = {}, lsz = 8, dark = {}, dots } = o, bb = o.view || MAPJ.bbox, sc = w / (bb[2] - bb[0]), hgt = (bb[3] - bb[1]) * sc;
  const parse = d => (d.match(/-?\d+\.?\d*/g) || []).map(Number).reduce((a, v, i) => { if (i % 2 === 0) a.push([v]); else a[a.length - 1].push(v); return a; }, []);
  Object.keys(MAPJ.cells).forEach(nm => {
    const pts = parse(MAPJ.cells[nm].d), xs = pts.map(p => p[0]), ys = pts.map(p => p[1]), x0 = Math.min(...xs), y0 = Math.min(...ys), x1 = Math.max(...xs), y1 = Math.max(...ys);
    const bw = (x1 - x0) * sc, bh = (y1 - y0) * sc;
    const geo = pts.map((p, i) => ({ x: (p[0] - x0) * sc, y: (p[1] - y0) * sc, moveTo: i === 0 })); geo.push({ close: true });
    sl.addShape(pres.shapes.CUSTOM_GEOMETRY, { x: x + (x0 - bb[0]) * sc, y: y + (y0 - bb[1]) * sc, w: bw, h: bh, points: geo, fill: { color: fills[nm] || 'E4EEF7' }, line: { color: o.edge || 'FFFFFF', width: 1 } });
  });
  Object.keys(MAPJ.cells).forEach(nm => {
    const c = MAPJ.cells[nm], tx = x + (c.cx - bb[0]) * sc, ty = y + (c.cy - bb[1]) * sc, short = nm === 'Kingston & St Andrew' ? 'Kingston &\nSt Andrew' : nm.replace('St. ', 'St ');
    const colr = dark[nm] ? C.white : C.ink;
    if (o.names !== false) sl.addText(short, { x: tx - 0.6, y: ty - (labels[nm] ? 0.2 : 0.14), w: 1.2, h: 0.2 + (nm === 'Kingston & St Andrew' ? 0.14 : 0), fontFace: FONT, fontSize: lsz, bold: true, color: colr, align: 'center', valign: 'middle', margin: 0 });
    if (labels[nm]) sl.addText(labels[nm], { x: tx - 0.6, y: ty + (nm === 'Kingston & St Andrew' ? 0.1 : 0.04), w: 1.2, h: 0.2, fontFace: FONT, fontSize: lsz + 1, bold: true, color: colr, align: 'center', valign: 'middle', margin: 0 });
  });
  if (dots) dots.forEach(d => { const c = MAPJ.cells[d.n]; if (!c) return; const tx = x + (c.cx - bb[0]) * sc, ty = y + (c.cy - bb[1]) * sc; sl.addShape(pres.shapes.OVAL, { x: tx - d.r, y: ty - d.r, w: 2 * d.r, h: 2 * d.r, fill: { color: d.col || C.cyan, transparency: 12 }, line: { color: 'FFFFFF', width: 1.5 } }); if (d.text) sl.addText(d.text, { x: tx - d.r, y: ty - d.r, w: 2 * d.r, h: 2 * d.r, fontFace: FONT, fontSize: 9, bold: true, color: C.white, align: 'center', valign: 'middle', margin: 0 }); });
  return { sc, bb, hgt, px: (xx) => x + (xx - bb[0]) * sc, py: (yy) => y + (yy - bb[1]) * sc, MAPJ };
}

function polyline(sl, pts, o = {}) { // pts in inches (absolute)
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]), x0 = Math.min(...xs), y0 = Math.min(...ys), w = Math.max(Math.max(...xs) - x0, 0.01), h = Math.max(Math.max(...ys) - y0, 0.01);
  sl.addShape(pres.shapes.CUSTOM_GEOMETRY, { x: x0, y: y0, w, h, points: pts.map((p, i) => ({ x: p[0] - x0, y: p[1] - y0, moveTo: i === 0 })), fill: { color: 'FFFFFF', transparency: 100 }, line: { color: o.color || 'FFFFFF', width: o.width || 2, dashType: o.dash || 'solid', endArrowType: o.arrow ? 'triangle' : undefined } });
}
const ll2xy = (lo, la) => [414.1638 * lo - 1.317446 * la + 32517.3966, 0.490014 * lo - 442.787585 * la + 8255.5483];
const seq = (v, mx) => { const t = Math.pow(Math.max(0, Math.min(1, v / mx)), 0.8), a = [251, 233, 201], b = [224, 112, 27]; return a.map((q, i) => Math.round(q + (b[i] - q) * t).toString(16).padStart(2, '0')).join('').toUpperCase(); };
const divc = (v, lim) => { const t = Math.pow(Math.min(1, Math.abs(v) / lim), 0.8), mid = [232, 239, 247], to = v < 0 ? [198, 40, 40] : [0, 159, 218]; return mid.map((q, i) => Math.round(q + (to[i] - q) * t).toString(16).padStart(2, '0')).join('').toUpperCase(); };
const lumHex = h => { const r = parseInt(h.slice(0, 2), 16), gg = parseInt(h.slice(2, 4), 16), b = parseInt(h.slice(4, 6), 16); return .299 * r + .587 * gg + .114 * b; };
module.exports = { polyline, ll2xy, LOGO, pres, ev, EX, MAPJ, C, FONT, nf, f1, sg, pc, sum, g, MN, strip, titleRuns, frame, card, kpi, head, callout, waterfall, hbars, table, cl, mapShapes, seq, divc, lumHex, bd, nob, shadow };
