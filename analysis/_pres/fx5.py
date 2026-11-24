import re
def sub_outside(s, start_marker, end_marker, fn):
    i = s.index(start_marker); j = s.index(end_marker)
    return fn(s[:i]) + s[i:j] + fn(s[j:])
# ---- core.js
c = open('core.js', encoding='utf-8').read()
c = c.replace("const C = { bg: '#06142A', ink: '#EAF2FB', mut: '#93AAC6', dim: '#5E7794', y: '#FFD21F', c: '#27C2EE', b: '#3D7DD8', neg: '#F0644A', ok: '#4FD1A5', grid: 'rgba(255,255,255,.09)' };",
              "const C = { bg: '#FFFFFF', ink: '#062552', mut: '#5F6B7A', dim: '#9AA7B7', y: '#E08A00', c: '#009FDA', b: '#0E4E95', neg: '#C62828', ok: '#2E7D32', grid: 'rgba(6,37,82,.10)' };")
c = c.replace("const NEGc = [240, 100, 74], MIDc = [36, 56, 84], POSc = [39, 194, 238];", "const NEGc = [198, 40, 40], MIDc = [232, 239, 247], POSc = [0, 159, 218];")
c = c.replace("if (v == null) return [30, 44, 66];", "if (v == null) return [225, 231, 240];")
c = c.replace("rgba(255,255,255,.25)", "rgba(6,37,82,.28)").replace("rgba(255,255,255,.35)", "rgba(6,37,82,.35)").replace("rgba(255,255,255,.04)", "rgba(6,37,82,.05)").replace("rgba(255,255,255,.09)", "rgba(6,37,82,.10)")
c = c.replace("stroke: '#06142A', 'stroke-width': 2.4, 'stroke-linejoin': 'round'", "stroke: '#fff', 'stroke-width': 2.6, 'stroke-linejoin': 'round'")
c = c.replace("fill: 'rgba(39,194,238,.35)', filter:", "fill: 'rgba(0,159,218,.28)', filter:")
# label colour by luminance
c = c.replace("const C = {", "const lum = a => .299 * a[0] + .587 * a[1] + .114 * a[2];\nconst C = {", 1)
c = c.replace("style: `font-size:${o.lsz || 15}px;font-weight:600;fill:#fff;paint-order:stroke;stroke:rgba(3,10,24,.55);stroke-width:3px`", "style: `font-size:${o.lsz || 15}px;font-weight:700;fill:${o.lblc || '#062552'};paint-order:stroke;stroke:${o.lbls || 'rgba(255,255,255,.7)'};stroke-width:3px`")
c = c.replace("style: `font-size:${(o.lsz || 15) + 3}px;font-weight:700;fill:#fff;paint-order:stroke;stroke:rgba(3,10,24,.55);stroke-width:3px`", "style: `font-size:${(o.lsz || 15) + 3}px;font-weight:700;fill:${o.lblc || '#062552'};paint-order:stroke;stroke:${o.lbls || 'rgba(255,255,255,.7)'};stroke-width:3px`")
# mapTo: recolour labels by luminance
c = c.replace("mp.cells[n].p.setAttribute('fill', rgb(a.map((v, i) => lerp(v, b[i], k)))); if (mp.vt[n]) {", "const cc = a.map((v, i) => lerp(v, b[i], k)); mp.cells[n].p.setAttribute('fill', rgb(cc)); const dk = lum(cc) < 150; [mp.lab && mp.lab[n], mp.vt[n]].forEach(t => { if (t) { t.style.fill = dk ? '#fff' : '#062552'; t.style.stroke = dk ? 'rgba(6,37,82,.45)' : 'rgba(255,255,255,.6)'; } }); if (mp.vt[n]) {")
c = c.replace("return { svg, cells, vt, defs, lg, vb,", "return { svg, cells, vt, lab, defs, lg, vb,")
# heat grid text colour by luminance
c = c.replace("const d = h('div', { style: `background:${v == null ? 'rgba(6,37,82,.05)' : o.color(v, ri, ci)};${o.cs ? 'font-size:' + o.cs + 'px;' : ''}` }, g, v == null ? '' : o.fmt(v));",
              "const bgc = v == null ? 'rgba(6,37,82,.05)' : o.color(v, ri, ci); const mm = /rgb\((\d+),\s*(\d+),\s*(\d+)/.exec(bgc); const tc = mm && lum([+mm[1], +mm[2], +mm[3]]) < 150 ? '#fff' : '#062552'; const d = h('div', { style: `background:${bgc};color:${tc};${o.cs ? 'font-size:' + o.cs + 'px;' : ''}` }, g, v == null ? '' : o.fmt(v));")
# rain clip region + flash region
c = c.replace("let inten = 0, tgt = 0, run = false;", "let inten = 0, tgt = 0, run = false, reg = null;")
c = c.replace("inten += (tgt - inten) * .06; g.clearRect(0, 0, 1920, 1080);", "inten += (tgt - inten) * .06; g.clearRect(0, 0, 1920, 1080); g.save(); if (reg) { g.beginPath(); g.roundRect(reg[0], reg[1], reg[2], reg[3], 22); g.clip(); }")
c = c.replace("if (inten < .01 && tgt === 0) { run = false; return; }", "if (inten < .01 && tgt === 0) { g.restore(); run = false; return; }")
c = c.replace("g.stroke(); requestAnimationFrame(loop);", "g.stroke(); g.restore(); requestAnimationFrame(loop);")
c = c.replace("return { set(v) { tgt = v;", "return { region(r) { reg = r; }, set(v) { tgt = v;")
c = c.replace("function flash(v = .9) { const f = $('#flash');", "let flashReg = null;\nfunction flash(v = .9) { const f = $('#flash'); const r = flashReg || [0, 0, 1920, 1080]; f.style.left = r[0] + 'px'; f.style.top = r[1] + 'px'; f.style.width = r[2] + 'px'; f.style.height = r[3] + 'px'; f.style.borderRadius = flashReg ? '22px' : '0';")
c = c.replace("i = clamp(i, 0, SL.length - 1); stopAll(); tipOff(); Rain.set(0);", "i = clamp(i, 0, SL.length - 1); stopAll(); tipOff(); Rain.set(0); Rain.region(null); flashReg = null;")
c = c.replace("$('#num').textContent = (i + 1) + ' / ' + SL.length;", "$('#fnum').textContent = (i + 1);")
open('core.js', 'w', encoding='utf-8').write(c)
# ---- slides1.js
s = open('slides1.js', encoding='utf-8').read()
def tok1(t):
    t = t.replace('#fff', '#062552').replace('#CFE0F2', '#2B3C55').replace('#DCE9F7', '#2B3C55')
    t = re.sub(r'rgba\(255,255,255,([.0-9]+)\)', r'rgba(6,37,82,\1)', t)
    return t
s = sub_outside(s, '/* ---------- 2 hurricane', '/* ---------- 3 parish', tok1)
s = s.replace('col: C.y', 'col: C.ink')
open('slides1.js', 'w', encoding='utf-8').write(s)
t = open('slides2.js', encoding='utf-8').read()
t = tok1(t).replace('col: C.y', 'col: C.ink')
open('slides2.js', 'w', encoding='utf-8').write(t)
print('ok')
