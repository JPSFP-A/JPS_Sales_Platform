def rep(s, a, b, n=1):
    assert a in s, a[:90]; return s.replace(a, b, n)
s = open('slides5.js', encoding='utf-8').read()
s = rep(s, "const wf = waterfall(box, { w: 1690, h: 400, y: [3250, 3460], steps, m: { l: 24, r: 24, t: 44, b: 70 } }); wf.play(.1, .4);", "const wf = waterfall(box, { w: 1690, h: 318, y: [3250, 3460], steps, m: { l: 24, r: 24, t: 40, b: 62 }, lf: 25 }); wf.play(.1, .4);")
s = rep(s, "    h('div', { class: 'callout', style: 'font-size:18px;font-weight:600;margin-top:10px;padding:8px 18px;background:#EEF3F9;border-color:#062552' }, bd, `Jamalco accounts", """    const C_ = AD.class, cb = AD.carib;
    const CR = [['RT10 residential', C_.RT10.fy26, C_.RT10.fy27, 'Underlying, temperature, solar'], ['RT20 small commercial', C_.RT20.fy26, C_.RT20.fy27, 'Residential cohorts, commercial'], ['RT40 commercial', C_.RT40.fy26, C_.RT40.fy27, 'Normalisation, new accounts'], ['RT50 ex cement', cb.oth26, cb.oth27, 'Hotels, poultry, restaurants'], ['Caribbean Cement', cb.fy26, cb.fy27, 'Not in normalisation'], ['RT60 street lighting', C_['RT60-ST'].fy26, C_['RT60-ST'].fy27, 'Pooled accounts'], ['RT70 industrial', C_.RT70.fy26, C_.RT70.fy27, 'Alcoa, MBJ, PAC, Windalco']];
    const cs = h('div', { class: 'row', style: 'gap:8px;margin-top:8px' }, bd);
    CR.forEach((r, i) => { const dv = r[2] - r[1]; h('div', { class: 'kpi rise', style: `animation-delay:${.6 + i * .08}s;padding:6px 10px 6px 16px;min-width:0` }, cs, `<div class="l" style="font-size:13px;letter-spacing:.02em">${r[0]}</div><div class="v" style="font-size:27px;color:${dv < 0 ? C.neg : C.ink}">${sg(dv)}<small style="font-size:14px">${pc(g(r[2], r[1]))}</small></div><div class="d" style="font-size:13px;line-height:1.2">${r[3]}</div>`); cs.lastChild.style.setProperty('--b', dv < 0 ? C.neg : C.c); cs.lastChild.querySelector('.l').insertAdjacentHTML('afterbegin', ''); });
    h('div', { class: 'small', style: 'font-size:14px;margin-top:4px' }, bd, 'FY2027 change by rate class, GWh. Each AOP line is not split by class in the forecast: defections are all RT70 and normalisation carries no class split, so the class totals are shown as published.');
    h('div', { class: 'callout', style: 'font-size:16px;font-weight:600;margin-top:6px;padding:6px 16px;background:#EEF3F9;border-color:#062552' }, bd, `Jamalco accounts""")
s = rep(s, "Jamalco is 52.7 of the defections, grid purchases falling from 54.0 to 1.3 GWh after TG4.", "Jamalco is 52.7 of the defections, grid purchases falling from 54.0 to 1.3 GWh after TG4. Along the bottom is the same movement by rate class: RT70 falls 73.5, RT50 without cement adds 57.8 and RT40 66.7.")
open('slides5.js', 'w', encoding='utf-8').write(s)
c = open('pres.css', encoding='utf-8').read()
if '.kpi.rise' not in c: c += "\n.kpi .v small{margin-left:5px}\n"
open('pres.css', 'w', encoding='utf-8').write(c)
print('ok')
