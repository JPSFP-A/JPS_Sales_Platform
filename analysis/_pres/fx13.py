import re
def rep(s, a, b, n=1):
    assert a in s, a[:90]; return s.replace(a, b, n)
s = open('slides1.js', encoding='utf-8').read()
s = rep(s, "<b>In September Westmoreland is still 6.9% below, St Elizabeth 5.1% and Hanover 4.5%; St James and Trelawny are close to level</b>", "<b>In September Westmoreland is still 7.0% below, Hanover 4.9% and St Elizabeth 1.5%; St James, St Ann and Trelawny are level</b>")
s = s.replace(" (${pc(PAR['Westmoreland'].yoy[8], 0)}, ${pc(PAR['St. Elizabeth'].yoy[8], 0)}, ${pc(PAR['Hanover'].yoy[8], 0)})", " (Westmoreland ${pc(PAR['Westmoreland'].yoy[8], 0)}, Hanover ${pc(PAR['Hanover'].yoy[8], 0)})")
s = s.replace("<b style=\"color:#062552\">${WEST.slice(0, 3).join(', ')}</b>", "<b style=\"color:#062552\">Westmoreland and Hanover</b>")
open('slides1.js', 'w', encoding='utf-8').write(s)
t = open('slides2.js', encoding='utf-8').read()
# R&O layout for nine rows
t = rep(t, "const RH = 60;", "const RH = 52;")
t = rep(t, "y: y + 30, style: 'font-size:23px;font-weight:600;fill:#062552'", "y: y + 24, style: 'font-size:21px;font-weight:700;fill:#062552'")
t = rep(t, "y: y + 56, style: 'font-size:16px'", "y: y + 43, style: 'font-size:14px'")
t = rep(t, "y: y + 40, style: `font-size:21px;fill:${C.c};font-style:italic`", "y: y + 31, style: `font-size:20px;fill:${C.c};font-style:italic`")
t = rep(t, "y: y + 12, width: 0, height: 34", "y: y + 8, width: 0, height: 30")
t = rep(t, "y: y + 38, style: `font-size:23px;font-weight:700;fill:${r.v < 0 ? C.neg : C.c}`", "y: y + 31, style: `font-size:21px;font-weight:700;fill:${r.v < 0 ? C.neg : C.c}`")
t = rep(t, "y: y + 38, 'text-anchor': 'end', style: 'font-size:22px;font-variant-numeric:tabular-nums;fill:#2B3C55'", "y: y + 31, 'text-anchor': 'end', style: 'font-size:20px;font-variant-numeric:tabular-nums;fill:#2B3C55'") if "fill:#2B3C55'" in t and "y: y + 38, 'text-anchor': 'end', style: 'font-size:22px;font-variant-numeric:tabular-nums;fill:#2B3C55'" in t else t
t = re.sub(r"y: y \+ 38, 'text-anchor': 'end', style: 'font-size:22px;font-variant-numeric:tabular-nums;fill:[^']*'", "y: y + 31, 'text-anchor': 'end', style: 'font-size:20px;font-variant-numeric:tabular-nums;fill:#2B3C55'", t)
t = rep(t, "title: () => `Risks <em>${MN}${nf(-sum(RISKS.map(r => r[1])), 0)} GWh</em>, upside <em>+${nf(OPPS[0][1] + OPPS[1][1], 0)} GWh</em>: small next to the run rate`", "title: () => `Named risks <em>${MN}${nf(-sum(RISKS.map(r => r[1])), 0)} GWh</em>, upside <em>+${nf(OPPS[0][1] + OPPS[1][1], 0)}</em>: net ${nf(-(sum(RISKS.map(r => r[1])) + OPPS[0][1] + OPPS[1][1]) / FY.y27 * 100, 1)}% of 2027`")
t = rep(t, "<b>Largest risk is the Windalco pilot at 12 GWh, then KAM defection levels and a normal-temperature year at about 5.7 each.</b>", "<b>Largest risk is faster rooftop solar, 13.5 GWh for every extra 10 MW, then the Windalco pilot at 12, then large customers self-generating more and a normal-temperature year at about 5.7 each.</b>")
t = rep(t, "That includes fuel, so it is revenue, not margin. The bigger exposure is the base itself: 1% on the run rate is 34 GWh.", "That includes fuel, so it is revenue, not margin. The AOP sits between the downside and upside cases, and the base itself is the bigger exposure: 1% on the run rate is 34 GWh.")
# KPI row: four cards
i = t.index("h('div', { class: 'abs row', style: 'left:0;top:645px;width:1740px' }, bd, `<div class=\"kpi n\""); j = t.index("\n", i)
new = "h('div', { class: 'abs row', style: 'left:0;top:645px;width:1740px' }, bd, [['n', 'Named risks', sg(sum(RISKS.map(r => r[1]))) + ' GWh', 'J$' + nf(-sum(RISKS.map(r => r[1])) * RATE / 1000, 2) + 'bn'], ['', 'Named upside, sized', sg(OPPS[0][1] + OPPS[1][1]) + ' GWh', 'J$' + nf((OPPS[0][1] + OPPS[1][1]) * RATE / 1000, 2) + 'bn'], ['y', 'Forecast with named items', f1(FY.y27 + sum(RISKS.map(r => r[1])) + OPPS[0][1] + OPPS[1][1]) + ' GWh', 'AOP ' + f1(AOP.end)], ['g', '1% on the run rate', nf(FY.y27 * .01, 1) + ' GWh', 'J$' + nf(FY.y27 * .01 * RATE / 1000, 2) + 'bn']].map(q => `<div class=\"kpi ${q[0]}\" style=\"padding:12px 18px 12px 24px\"><div class=\"l\">${q[1]}</div><div class=\"v\" style=\"font-size:32px\">${q[2]}<small>${q[3]}</small></div></div>`).join(''));"
t = t[:i] + new + t[j:]
# KAM wording
for a, b in [("KAM reopening dates", "Hotel reopening announcements"), ("until a KAM gives a reopening date", "until a reopening date is confirmed"), ("until a KAM gives a date", "until a reopening date is confirmed"), ("MBJ, PAC, West Meat Packers billing", "Large self-generation customers: billing"), ("KAM account review, ", ""), ("Get reopening dates for 40 hotels", "Get reopening dates for 40 hotels")]:
    t = t.replace(a, b)
# class slide: Carib
t = rep(t, "Hotels here recover property by property; Caribbean Cement (31% of RT50) was not hit by the storm and gets none.", "Hotels here recover property by property. Caribbean Cement, a third of RT50, was not hit by the storm and is held flat; RT50 excluding it is ${f1(D.fy_cls.RT50.y26 - D.carib_fc.fy27 / 1e6 * 0 - (D.carib_fc.ytd26 + D.carib_fc.nov26 + D.carib_fc.dec26) / 1e6)} to ${f1(D.fy_cls.RT50.y27 - D.carib_fc.fy27 / 1e6)} GWh.")
open('slides2.js', 'w', encoding='utf-8').write(t)
print([m.start() for m in re.finditer('KAM', t)][:10])
