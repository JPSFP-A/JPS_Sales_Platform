import re
def rep(s, a, b, n=1):
    assert a in s, a[:90]; return s.replace(a, b, n)
s = open('slides3.js', encoding='utf-8').read()
# three-year end labels
s = rep(s, "[['2024', D.tot.y24[11], '#8A97A8'], ['2025', y25[11], C.mut], ['2026', y26[11], C.c]].forEach(([n, v, col]) => S('text', { x: lc.X(11) + 10, y: lc.Y(v) + 6,", "[['2024', D.tot.y24[11], '#8A97A8', 16], ['2025', y25[11], C.mut, 6], ['2026', y26[11], C.c, -8]].forEach(([n, v, col, dy]) => S('text', { x: lc.X(11) + 10, y: lc.Y(v) + dy,")
# bands
s = rep(s, "title: () => `RT10 is losing the middle: <em>150 to 350 kWh down ${nf(Math.abs(g(bandKwh(2026, '150>350'), bandKwh(2025, '150>350'))), 1)}%</em>, the upper bands up`", "title: () => `RT10 is losing the middle: <em>150 to 350 kWh down ${nf(Math.abs(g(bandKwh(2026, '150>350'), bandKwh(2025, '150>350'))), 1)}%</em>`")
s = rep(s, "S('text', { x: x0, y: y + 54, 'text-anchor': 'middle', style: 'font-size:17px;font-weight:600;fill:' + C.ink }, svg, BAND_LBL[r.b]);", "S('text', { x: x0, y: y + 62, 'text-anchor': 'middle', style: 'font-size:16px;font-weight:700;fill:' + C.ink }, svg, BAND_LBL[r.b]);")
s = rep(s, "const lw = h('div', { class: 'abs card', style: 'left:0;top:520px;width:1060px;padding:8px 10px 0' }, bd);", "const lw = h('div', { class: 'abs card', style: 'left:0;top:548px;width:1060px;padding:6px 10px 0' }, bd);")
s = rep(s, "{ w: 1040, h: 230, n: lab.length, xl: lab, y: [80, 240, 40],", "{ w: 1040, h: 190, n: lab.length, xl: lab, y: [60, 300, 80],")
s = rep(s, "m: { l: 52, r: 120, t: 32, b: 36 }, series: [{ name: 'Under 150 kWh customers'", "m: { l: 52, r: 120, t: 28, b: 30 }, series: [{ name: 'Under 150 kWh customers'")
s = rep(s, "h('div', { class: 'small', style: 'margin-top:8px;font-size:16px' }, tw, 'Platform RT10 including prepaid, parish ALL rows. The Zero row counts premises billed at zero kWh. Net exporters send more to the grid than they draw in the month. Customer counts are monthly averages.');", "h('div', { class: 'small', style: 'margin-top:6px;font-size:15px' }, tw, 'Platform RT10 including prepaid. Zero counts premises billed at zero kWh. Net exporters send more to the grid than they draw in the month. Customers are monthly averages.');")
open('slides3.js', 'w', encoding='utf-8').write(s)
t = open('slides4.js', encoding='utf-8').read()
# industry layout: names on the left
t = rep(t, "const x0 = 520, mx = Math.max(...rows.map(r => Math.abs(r.y26 - r.y25))), sc = 340 / mx, RH = 50;", "const x0 = 700, mx = Math.max(...rows.map(r => Math.abs(r.y26 - r.y25))), sc = 270 / mx, RH = 50;")
t = rep(t, "S('text', { x: x0 - 14, y: y + 30, 'text-anchor': 'end', style: `font-size:20px;font-weight:${special ? 700 : 500};fill:${C.ink}` }, svg, r.n.length > 34 ? r.n.slice(0, 33) + '.' : r.n);", "S('text', { x: 6, y: y + 30, style: `font-size:19px;font-weight:${special ? 700 : 500};fill:${C.ink}` }, svg, r.n.replace('Telemarketing Bureaus and Other Contact Centers', 'Contact centres').replace('Water Supply and Irrigation Systems', 'Water supply and irrigation').replace('Wired and Wireless Telecommunications Carriers (except Satellite)', 'Telecommunications').replace('General Line Grocery Merchant Wholesalers', 'Grocery wholesalers').replace('General Warehousing and Storage', 'Warehousing and storage').slice(0, 32));")
t = rep(t, "show.forEach(r => t += `<tr><td>${r.n.length > 30 ? r.n.slice(0, 29) + '.' : r.n}</td>", "show.forEach(r => t += `<tr><td>${r.n.replace('Small commercial not billed individually', 'Small commercial, pooled').replace('Mining (Alcoa)', 'Alumina (Alcoa)').slice(0, 32)}</td>")
# reliability
t = rep(t, "title: () => `Two big outage events in eight months; the sales effect is small, the <em>behavioural</em> effect is solar`", "title: () => `Outages cost little in sales; the lasting effect is <em>solar</em>`")
t = rep(t, "h('div', { class: 'card', style: 'margin-top:14px;padding:12px 18px;font-size:18px;line-height:1.4;color:#2B3C55' }, bd.querySelector('.card:nth-of-type(2)') || cw, `<b style=\"color:var(--ink)\">Sales.</b> June is the weakest month after April but July is above 2025 again (all classes ${pc(yo(6))}, RT10 ${pc(yr(6))}), so no lasting loss shows in billing.", "h('div', { class: 'abs card', style: 'left:940px;top:420px;width:800px;padding:12px 18px;font-size:18px;line-height:1.4;color:#2B3C55' }, bd, `<b style=\"color:var(--ink)\">Sales.</b> June dipped (all classes ${pc(yo(5))} after ${pc(yo(4))} in May) and July is back to level (${pc(yo(6))}, RT10 ${pc(yr(6))}), so no lasting loss shows in billing; some of the June dip is the billing calendar.")
# EV
t = rep(t, "h('div', { class: 'card', style: 'position:absolute;left:940px;top:640px;width:800px;padding:12px 20px;font-size:19px;line-height:1.4;color:#2B3C55' }, bd,", "h('div', { class: 'card', style: 'position:absolute;left:0;top:640px;width:900px;padding:12px 20px;font-size:19px;line-height:1.4;color:#2B3C55' }, bd,")
t = rep(t, "left:940px;top:140px;width:800px;height:480px;padding:10px 14px' }, bd, '<h4>Charging accounts by parish", "left:940px;top:140px;width:800px;height:560px;padding:10px 14px' }, bd, '<h4>Charging accounts by parish")
t = rep(t, "{ w: 740, fill: () => '#E4EEF7', labels: false })", "{ w: 770, fill: () => '#E4EEF7', labels: false })")
open('slides4.js', 'w', encoding='utf-8').write(t)
u = open('slides2.js', encoding='utf-8').read()
u = rep(u, "r.b.length > 74 ? r.b.slice(0, 72) + '...' : r.b", "r.b.length > 90 ? r.b.slice(0, 88) + '...' : r.b")
open('slides2.js', 'w', encoding='utf-8').write(u)
print('ok')
