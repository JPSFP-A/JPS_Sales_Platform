# Stage 1 edits to the web deck sources: renames, five 2027 outlook lines, forecast slide, Q1 narrative, explanations.
import re, shutil
def rd(f): return open(f, encoding='utf-8').read()
def wr(f, s): open(f, 'w', encoding='utf-8').write(s)
def sub(s, old, new, count=1):
    assert old in s, old[:80]
    return s.replace(old, new, count)

for f in ('slides1.js', 'slides3.js', 'slides5.js', 'slides7.js'):
    shutil.copy(f, f + '.bak')

# ---------- slides1.js: AOP object gets the combined commercial line
s = rd('slides1.js')
s = sub(s, "def: -71.4, oth: -14.7, storm: 140.3 };", "def: -71.4, oth: -14.7, com: -86.1, storm: 140.3 };")
wr('slides1.js', s)

# ---------- slides5.js
s = rd('slides5.js')
i = s.index("/* the forecast: the AOP bridge */"); j = s.index("/* what is inside each line */")
new_fc = r'''/* the forecast: the AOP bridge */
slide({
  kick: 'The forecast: 2026 to 2027 AOP', title: () => `+${nf(aopMove)} GWh to <em>${f1(AOP.end)}</em>: normalisation does the work`, min: 1.5, sound: 'off',
  notes: 'This is the August forecast as held in the AOP: <b>3,299.7 GWh expected for 2026 and 3,439.5 for 2027, up 139.8 GWh or 4.2%</b>. Five lines make the movement. Storm normalisation is the biggest at +140.3 and underlying residential demand adds 83.6. Temperature adds 7.1. Commercial load reductions take off 86.1: 71.4 from major customers generating their own power, mainly Alcoa at 52.7, and 14.7 from other commercial change, mainly Windalco maintenance at 11.5. Residential solar takes off 5.1. Each line has been covered in the slides before this one, and the risks and opportunities slide sizes what could move it.',
  render(bd) {
    h('div', { class: 'callout', style: 'font-size:27px;line-height:1.4;margin-bottom:16px;padding:14px 24px' }, bd, `<b>Objective: hold the ${f1(AOP.end)} GWh AOP for 2027, ${sg(aopMove)} GWh (${pc(g(FY.y27, FY.y26))}) on the ${f1(FY.y26)} GWh expected for 2026.</b> Storm normalisation (${sg(AOP.storm)}) and underlying residential demand (${sg(AOP.und)}) add ${nf(AOP.storm + AOP.und, 1)} GWh. Commercial load reductions (${sg(AOP.com)}) and residential solar (${sg(AOP.sol)}) take back ${nf(-(AOP.com + AOP.sol), 1)} GWh, and temperature adds ${sg(AOP.temp)}.`);
    const box = h('div', { class: 'card', style: 'padding:4px 14px 0' }, bd);
    const steps = [{ l: '2026', v: FY.y26, t: 'total', col: C.ink }].concat([['und', 'Underlying\nresidential demand'], ['temp', 'Temperature'], ['sol', 'Residential\nsolar'], ['com', 'Commercial\nload reductions'], ['storm', 'Storm\nnormalisation']].map(([k, l]) => ({ l, v: AOP[k] }))).concat([{ l: '2027', v: FY.y27, t: 'total', col: C.ink }]);
    const wf = waterfall(box, { w: 1690, h: 500, y: [3250, 3460], steps, m: { l: 24, r: 24, t: 40, b: 70 }, lf: 26 }); wf.play(.1, .4);
    S('text', { x: 24, y: 20, style: 'font-size:16px' }, wf.svg, '2026 expected sales to 2027 AOP, GWh. The axis starts at 3,250.');
  }
});

'''
s = s[:i] + new_fc + s[j:]
s = sub(s, "kick: 'What sits inside each AOP line', title: () => `Nine drivers sit inside the <em>six AOP lines</em>`", "kick: 'What sits inside each 2027 outlook line', title: () => `Eight drivers sit inside the <em>five 2027 outlook lines</em>`")
i = s.index("notes: 'One bar per driver"); j = s.index("',\n  render", i)
s = s[:i] + "notes: 'One bar per driver, each starting where the last one finished. <b>Underlying residential demand of 83.6 is customer acquisition 13.8, prepaid 0.9 and bucket migration 81.7, less load decline of 12.8.</b> Bucket migration is households moving up the consumption bands as the economy grows. Temperature 7.1 and solar 5.1 are residential. <b>Commercial load reductions of 86.1 are Alcoa 52.7, MBJ 12.4 and PAC 6.4, who are generating their own power, plus Windalco 11.5 for maintenance and 3.2 across everything else.</b> Normalisation is anchored to the 265.7 GWh of commercial load that Hurricane Melissa suppressed between November 2025 and May 2026, and it recovers a little over half of it." + s[j:]
s = sub(s, "['Commercial\\ndefection', AOP.def], ['Commercial\\nload adj.', AOP.oth], ['Normalisation', AOP.storm]]", "['Commercial load\\nreductions', AOP.com], ['Normalisation', AOP.storm]]")
s = sub(s, "[['Underlying demand', AOP.und, true]", "[['Underlying residential demand', AOP.und, true]")
s = sub(s, "['Commercial defection', AOP.def, true], ['  Alcoa (self-generation)', AD.def[0].chg], ['  MBJ Airports (6 MW PV)', AD.def[1].chg], ['  PAC Kingston (4 MW PV)', AD.def[2].chg], ['Other commercial change', AOP.oth, true], ['  Windalco (maintenance)', SUBV('Windalco')], ['  Everything else', SUBV('Everything else')]", "['Commercial load reductions', AOP.com, true], ['  Alcoa (self-generation)', AD.def[0].chg], ['  MBJ Airports (6 MW PV)', AD.def[1].chg], ['  PAC Kingston (4 MW PV)', AD.def[2].chg], ['  Windalco (maintenance)', SUBV('Windalco')], ['  Everything else', SUBV('Everything else')]")
s = sub(s, "kick: 'Underlying demand: bucket migration'", "kick: 'Underlying residential demand: bucket migration'")
s = sub(s, "['Medium term', 'Billed GWh of RT40 and RT70 large accounts against the AOP', `${sg(AOP.def)} GWh of major-customer reductions are already in the AOP.`", "['Medium term', 'Billed GWh of RT40 and RT70 large accounts against the AOP', `${sg(AOP.com)} GWh of commercial load reductions are already in the AOP, ${sg(AOP.def)} from major customers.`")
wr('slides5.js', s)

# ---------- slides7.js: underlying residential demand explainer
s = rd('slides7.js')
s = sub(s, "kick: 'What sits inside each AOP line: underlying demand', title: () => `Underlying demand adds <em>${sg(AOP.und)} GWh</em> from four customer decisions`", "kick: 'What sits inside each 2027 outlook line: underlying residential demand', title: () => `Underlying residential demand adds <em>${sg(AOP.und)} GWh</em> from four customer decisions`")
s = sub(s, "'Underlying demand, GWh'", "'Underlying residential demand, GWh'")
s = sub(s, "{ l: 'Underlying\\ndemand', v: AOP.und, t: 'total', col: C.ink }", "{ l: 'Underlying\\nresidential', v: AOP.und, t: 'total', col: C.ink }")
s = sub(s, "'Customers move between consumption bands as they add equipment or the household grows. Temperature is excluded. Under 150 and 150 to 350 kWh lose 8,191 customers and the bands from 350 up gain 7,940.'", "'Economic growth is the main driver. As incomes and activity recover, customers add equipment and use more, and households grow, so they move up the consumption bands. Temperature is excluded. Under 150 and 150 to 350 kWh lose 8,191 customers and the bands from 350 up gain 7,940.'")
s = sub(s, "'Use per customer falls at the two ends of the book through energy saving, price response and one-off events that do not repeat, such as the 2026 World Cup. The middle bands are flat.'", "'Use per customer falls at the two ends of the book. Customers adopt energy efficient practices, one-off events do not repeat, such as the 2026 World Cup, and some cut use because of the high tariff and energy bill. The middle bands are flat.'")
s = s.replace("height:350px;padding:12px 18px;opacity:.4", "height:380px;padding:12px 18px;opacity:.4")
s = sub(s, "card(2, 600, 370,", "card(2, 600, 390,"); s = sub(s, "card(3, 1180, 370,", "card(3, 1180, 390,")
i = s.index("notes: 'Underlying demand is the long-run trend"); j = s.index("',\n  render", i)
s = s[:i] + "notes: 'Underlying residential demand is the long-run trend in the residential and small commercial book, RT10 and RT20. It is the combined effect of what customers decide for themselves, with the wider economy acting through those decisions. Temperature, solar, the storm recovery and large customers are taken out and have their own lines. <b>Walk the four in order.</b> New premises connect and add their customer charge, with some use moving over from the household they left. Prepaid is part conversion, which moves volume without adding it, and part new facilities. Bucket migration is customers using more and changing bands, mainly because economic growth changes how they behave; it is the largest piece because 2027 starts from the late-2026 level, which already includes the residential recovery, and the July count in the driver report gives +78.0 against the +81.7 carried. Load decline is the other direction: energy efficient practices, one-off events that do not repeat, such as the 2026 World Cup, and customers cutting use because of the high tariff and energy bill. The four add to +83.6." + s[j:]
wr('slides7.js', s)

# ---------- slides3.js: three-year slide
s = rd('slides3.js')
s = sub(s, "kick: 'Underlying demand: three years to September'", "kick: 'Underlying performance: three years to September'")
s = sub(s, "'2025 was growing before the storm. January to September 2025 was about 1% above 2024. 2026 gave that back and more, down 4.7% on 2025 to September, mostly the storm and RT70.", "'2025 was growing before the storm. January to September 2025 was about 1% above 2024. <b>2026 started weak: Q1 2026 was 92.3 GWh, 11.4%, below Q1 2025 as the country was still recovering from the hurricane. The gap narrowed to 2.2% in Q2 and 1.0% in Q3.</b> Over the nine months 2026 is down 4.7% on 2025, mostly the storm and RT70.")
s = sub(s, " 2024 carries no prepaid, so 2025 growth on 2024 is overstated by about 0.3 points in RT10.", " 2024 includes prepaid from the monthly prepaid transaction reports, so the three years are on the same basis.")
s = sub(s, "[[3, 5, C.y, 'Q2', 128,", "[[0, 2, C.neg, 'Q1', 0, null], [3, 5, C.y, 'Q2', 128,")
s = sub(s, "      const gl = S('g', {}, lc.over); S('rect', { x: x0, y: 46,", "      if (!lines) return; const gl = S('g', {}, lc.over); S('rect', { x: x0, y: 46,")
s = sub(s, "    const tw = h('div', { class: 'abs card', style: 'left:940px;top:150px;width:800px;padding:14px 20px' }, bd, '<h4>January to September by class, GWh</h4>');", """    { const q1 = (a, b) => [sum(y26.slice(a, b)) - sum(y25.slice(a, b)), g(sum(y26.slice(a, b)), sum(y25.slice(a, b)))]; const [d1, p1] = q1(0, 3), [, p2b] = q1(3, 6), [, p3b] = q1(6, 9);
      h('div', { class: 'abs card', style: 'left:0;top:655px;width:900px;height:110px;padding:12px 20px;background:var(--call);border-color:var(--neg)' }, bd, `<div style="font-size:21px;line-height:1.4;color:#2B3C55"><b style="color:var(--ink)">2026 against 2025.</b> Q1 2026 was ${nf(-d1, 1)} GWh (${nf(-p1, 1)}%) below Q1 2025, the residual impact of Hurricane Melissa as the country recovers. The gap narrowed to ${nf(-p2b, 1)}% in Q2 and ${nf(-p3b, 1)}% in Q3.</div>`); }
    const tw = h('div', { class: 'abs card', style: 'left:940px;top:150px;width:800px;padding:14px 20px' }, bd, '<h4>January to September by class, GWh</h4>');""")
wr('slides3.js', s)
print('stage 1 web edits applied')
