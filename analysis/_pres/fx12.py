import re
def rep(s, a, b, n=1):
    assert a in s, a[:90]; return s.replace(a, b, n)
s = open('slides1.js', encoding='utf-8').read()
# ---- parish slide: January to September
i = s.index('/* ---------- 3 parish recovery'); j = s.index('/* ---------- 4 2026 landing')
blk = s[i:j]
blk = blk.replace("MON.slice(0, 10).forEach((m, i)", "MON.slice(0, 9).forEach((m, i)").replace("if (mi >= 9) set(0)", "if (mi >= 8) set(0)").replace("if (mi >= 9) { stopPlay(); return; }", "if (mi >= 8) { stopPlay(); return; }")
blk = blk.replace("n: 10, xl: MON.slice(0, 10)", "n: 9, xl: MON.slice(0, 9)").replace("D.cls.RT10.y26.slice(0, 10).map((v, i) => (v / D.cls.RT10.y25[i] - 1) * 100)", "D.cls.RT10.y26.slice(0, 9).map((v, i) => (v / D.cls.RT10.y25[i] - 1) * 100)")
blk = blk.replace("const ser = D.cls.RT10.y26.slice(0, 10)", "const ser = D.cls.RT10.y26.slice(0, 9)").replace("['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October'][i]", "['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September'][i]")
blk = blk.replace("notes: 'Play the months. January and February 2026 were 12 to 15% below prior year across the island. By May the east and centre are above prior year. <b>Westmoreland is still 8.5% below in October, Hanover 4.5%, St James 2.6%, St Elizabeth 1.9%</b>. This is residential RT10 only. The remaining gap in the west is where 2027 recovery volume sits.',", "notes: 'Play the months. January and February 2026 were 12 to 15% below prior year across the island. By May the east and centre are above prior year. <b>In September Westmoreland is still 6.9% below, St Elizabeth 5.1% and Hanover 4.5%; St James and Trelawny are close to level</b>. This is residential RT10 only, January to September. The remaining gap in the west is where 2027 recovery volume sits.',")
assert 'slice(0, 10)' not in blk, 'left over'
s = s[:i] + blk + s[j:]
# ---- hurricane: 2024 line and September wording
s = rep(s, "series: [{ name: '2025', color: C.c, vals: y25, w: 5, area: true }], m: { l: 56, r: 20, t: 30, b: 44 } }", "series: [{ name: '2024', color: '#A9B5C4', vals: D.tot.y24, w: 3 }, { name: '2025', color: C.c, vals: y25, w: 5, area: true }], m: { l: 56, r: 20, t: 30, b: 44 } }")
s = rep(s, "are still ${MN}4% to ${MN}8% below a year ago in October 2026.", "are still below a year ago in September 2026 (${pc(PAR['Westmoreland'].yoy[8], 0)}, ${pc(PAR['St. Elizabeth'].yoy[8], 0)}, ${pc(PAR['Hanover'].yoy[8], 0)}). The grey line is 2024, before the storm.")
# ---- bridge slide is the forecast
s = rep(s, "kick: '2026 to 2027 bridge',", "kick: 'The forecast: 2026 to 2027 bridge',")
# ---- recon card without account names
s = rep(s, "`Account table: Alcoa ${sg(D.def.find(r => r.n.startsWith('Alcoa')).chg)}, MBJ, PAC and seven smaller customers. The AOP note also carries Windalco ${MN}11.5; here it is held at run rate and sized as a ${MN}12 GWh risk.`", "`Alumina self-generation is about ${nf(D.def.find(r => r.n.startsWith('Alcoa')).chg / defTotal * 100, 0)}% of it; airports and food processors installing solar make up the rest. The AOP note also carries Windalco ${MN}11.5; here it is held at run rate and sized as a ${MN}12 GWh risk.`")
# ---- cover: basis line
s = rep(s, "h('div', { class: 'abs pill', style: 'left:900px;top:40px' }, bd, 'Arrow keys to move, S sound, N talk track, F full screen');", "h('div', { class: 'abs pill', style: 'left:900px;top:40px' }, bd, 'Arrow keys to move, S sound, N talk track, F full screen'); h('div', { class: 'abs small', style: 'left:0;top:520px;width:900px' }, bd, 'Actuals analysed to September 2026, with 2024 and 2025 for comparison. Forecast from the November 2026 run.');")
open('slides1.js', 'w', encoding='utf-8').write(s)
t = open('slides2.js', encoding='utf-8').read()
t = rep(t, "const RATE = 53.8;", "const RATE = 52.6;")
t = rep(t, "['KAM defection levels', -((.77 - .47) * MBJr.y26 + (.80 - .15) * SUTr.y26), 'MBJ at the KAM\u2019s 77% off instead of our 47%, Sutherland at 80% instead of 15%.']", "['Large customers self-generate more', -((.77 - .47) * MBJr.y26 + (.80 - .15) * SUTr.y26), 'Airports and food processing install solar at a higher share than assumed.']")
t = rep(t, "'Below 30% of pre-storm, nothing until a KAM gives a date. Not sized.'", "'Below 30% of pre-storm, nothing until a reopening date is confirmed. Not sized.'")
t = rep(t, "const RISKS = [['Windalco pilot'", "const RISKS = [['Rooftop solar, 10 MW more', -13.5, 'Behind the meter at about 1,350 kWh per kW a year (269 GWh from about 200 MW).'], ['Windalco pilot'")
t = rep(t, "`Revenue at J$${RATE}/kWh`", "`Revenue at J$${RATE}/kWh`")
open('slides2.js', 'w', encoding='utf-8').write(t)
print('ok')
