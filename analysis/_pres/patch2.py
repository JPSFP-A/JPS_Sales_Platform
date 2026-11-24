# Stage 2: risks and opportunities slide: normalisation first, green and amber highlights, USD non-fuel and net income columns.
import shutil
f = 'slides5.js'; shutil.copy(f, f + '.bak2')
s = open(f, encoding='utf-8').read()
i = s.index("/* risks and opportunities on the AOP */"); j = s.index("/* close */")
new = r'''/* risks and opportunities on the AOP */
const RATE2 = 52.6, per01 = AOP.temp / (sum(D.anom) / 12 / .1);
// US$ effect per GWh: Finance Presentation P&L, September 2026 LE, non-fuel revenue January to September 2026 (US$260.818M) over the GWh billed in the same months; fuel is a pass-through, so non-fuel revenue is the EBITDA effect. Net income applies Finance's tax factor of 0.664.
const NF_USDM_YTD = 260.818, NI_FACTOR = 0.664, NFPG = NF_USDM_YTD / ytdT('y26');
const RISKS2 = [['Normalisation 10% short', -AOP.storm * .1, 'Recovery of the storm gap 10% slower than the 140.3 GWh in the plan.'], ['Rooftop solar, 10 MW more', -13.5, 'Behind the meter at about 1,350 kWh per kW a year (269 GWh from about 200 MW).'], ['Normal-temperature year', -AOP.temp, 'If 2027 matches the 2023 to 2025 average, the temperature line comes out.']];
const OPPS2 = [['Zero-consumption premises return', .013 * AD.class.RT10.fy27, 'About 1.3% of RT10: about 7,700 premises above the pre-storm level, full year.'], ['Windalco turbines return', -SUBV('Windalco'), 'The plan carries 11.5 GWh off for maintenance, an operational event.'], ['Faster customer connections', 4.3, 'December to July rate of 1,059 RT10 premises a month gives 18.1 against 13.8.', 'g'], ['Prepaid at the observed rate', 2.0, 'Plan holds prepaid at 2.9% growth; observed was 10.9%.', 'a'], ['Stronger El Niño', per01, 'Weather sensitivity, not in the upside total. Per 0.1 °C of anomaly, full year.']];
slide({
  kick: 'Risks and opportunities', title: () => `Named risks <em>${MN}${nf(-sum(RISKS2.map(r => r[1])), 0)} GWh</em>, named upside <em>+${nf(sum(OPPS2.slice(0, 4).map(r => r[1])), 0)}</em> against the AOP`, min: 1.5, sound: 'off',
  notes: 'Everything is sized against the AOP of 3,439.5, with normalisation first because it is the biggest line. Risks: <b>normalisation 10% short takes 14.0 GWh, every extra 10 MW of rooftop solar takes about 13.5 and a normal-temperature year takes out the 7.1.</b> Opportunities: zero-consumption premises coming back is worth about 16.6 for a full year, about half if they return by mid-year, Windalco returning 11.5, faster connections 4.3 and prepaid at the observed rate 2.0. Those four add to 34.4; the stronger El Niño sensitivity of 3.7 is a weather case shown separately and is not in that total. <b>Two of them are ours to act on. Faster customer connections is green because JPS controls it. Prepaid is amber because it is a strategic decision the business has to give input on.</b> In US dollars, each GWh is worth about US$0.107 million of non-fuel revenue, which is the EBITDA effect because fuel is a pass-through, and about US$0.071 million of net income after tax. The J$ values are indicative gross billed revenue at the company average of 52.6 per kWh, January to September, before GCT and including fuel. They are not margin, and customer rates differ. One percent on the run rate is 34 GWh.',
  render(bd) {
    const all = RISKS2.map(r => ({ n: r[0], v: r[1], b: r[2] })).concat(OPPS2.map(r => ({ n: r[0], v: r[1], b: r[2], tag: r[3] }))), W = 1740, x0 = 880, sc = 380 / 20, RH = 56, CG = '#1E8E3E', CA = '#D97706';
    const card = h('div', { class: 'abs card', style: 'left:0;top:0;width:1740px;height:620px;padding:12px 20px' }, bd), svg = S('svg', { viewBox: `0 0 ${W - 40} 596`, width: W - 40, height: 596 }, card);
    S('text', { x: 10, y: 24, style: 'font-size:19px;font-weight:700;letter-spacing:.06em;text-transform:uppercase' }, svg, 'GWh in 2027, against the 3,439.5 AOP');
    const C1 = 1420, C2 = 1565, C3 = 1700;
    [[C1, 'Billed revenue', 'J$M, before GCT'], [C2, 'Non-fuel revenue', 'US$M, EBITDA effect'], [C3, 'Net income', 'US$M, after tax']].forEach(([x, a, b]) => { S('text', { x, y: 14, 'text-anchor': 'end', style: 'font-size:14px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;fill:#5F6B7A' }, svg, a); S('text', { x, y: 32, 'text-anchor': 'end', style: 'font-size:14px;fill:#5F6B7A' }, svg, b); });
    [-20, -10, 0, 10, 20].forEach(v => { S('line', { x1: x0 + v * sc - 20, x2: x0 + v * sc - 20, y1: 40, y2: 548, stroke: v === 0 ? 'rgba(6,37,82,.4)' : C.grid }, svg); S('text', { x: x0 + v * sc - 20, y: 566, 'text-anchor': 'middle', style: 'font-size:16px' }, svg, v === 0 ? '0' : sg(v, 0)); });
    all.forEach((r, i) => {
      const y = 46 + i * RH + (i >= RISKS2.length ? 14 : 0), col = r.tag === 'g' ? CG : r.tag === 'a' ? CA : (r.v < 0 ? C.neg : C.c);
      S('text', { x: 10, y: y + 24, style: `font-size:21px;font-weight:700;fill:${r.tag === 'g' ? CG : r.tag === 'a' ? CA : '#062552'}` }, svg, r.n); S('text', { x: 10, y: y + 43, style: 'font-size:14px' }, svg, r.b.length > 90 ? r.b.slice(0, 88) + '...' : r.b);
      if (r.tag) { const tg = r.tag === 'g' ? 'JPS CONTROLS' : 'BUSINESS DECISION', tw_ = r.tag === 'g' ? 128 : 160; S('rect', { x: 470 - tw_, y: y + 6, width: tw_, height: 22, rx: 11, fill: col }, svg); S('text', { x: 470 - tw_ / 2, y: y + 22, 'text-anchor': 'middle', style: 'font-size:13px;font-weight:700;fill:#fff;letter-spacing:.04em' }, svg, tg); }
      const b = S('rect', { x: x0 - 20, y: y + 8, width: 0, height: 30, rx: 5, fill: col }, svg), t = S('text', { y: y + 31, style: `font-size:21px;font-weight:700;fill:${col}` }, svg, '');
      const mk = x => S('text', { x, y: y + 31, 'text-anchor': 'end', style: 'font-size:19px;font-variant-numeric:tabular-nums;fill:#2B3C55' }, svg, ''), j1 = mk(C1), j2 = mk(C2), j3 = mk(C3);
      b.addEventListener('mousemove', ev => tip(ev, `<b>${r.n}</b><br>${r.b}`)); b.addEventListener('mouseleave', tipOff);
      tween(1, k => { const w = r.v * sc * k; b.setAttribute('x', r.v < 0 ? x0 - 20 + w : x0 - 20); b.setAttribute('width', Math.abs(w)); t.setAttribute('x', r.v < 0 ? x0 - 20 + w - 12 : x0 - 20 + w + 12); t.setAttribute('text-anchor', r.v < 0 ? 'end' : 'start'); t.textContent = sg(r.v * k, 1); const sgn = r.v < 0 ? MN : '+', a = Math.abs(r.v * k); j1.textContent = sgn + 'J$' + nf(a * RATE2, 0) + 'M'; j2.textContent = sgn + 'US$' + nf(a * NFPG, 1) + 'M'; j3.textContent = sgn + 'US$' + nf(a * NFPG * NI_FACTOR, 1) + 'M'; }, { delay: .3 + i * .12 });
    });
    [[CG, 'Green: JPS controls it'], [CA, 'Amber: strategic decision, business input needed']].forEach(([c, tx], k) => { const lx = 10 + k * 240; S('circle', { cx: lx + 6, cy: 588, r: 6, fill: c }, svg); S('text', { x: lx + 18, y: 593, style: 'font-size:15px;fill:#2B3C55' }, svg, tx); });
    S('text', { x: 1700, y: 593, 'text-anchor': 'end', style: 'font-size:14px;fill:#5F6B7A' }, svg, `Non-fuel US$${nf(NFPG * 1000, 0)} per MWh: Finance September LE, Jan to Sep 2026. Net income at a tax factor of ${NI_FACTOR}.`);
    const ro = sum(RISKS2.map(r => r[1])), up = sum(OPPS2.slice(0, 4).map(r => r[1])), us = v => 'US$' + nf(Math.abs(v) * NFPG, 1) + 'M non-fuel, US$' + nf(Math.abs(v) * NFPG * NI_FACTOR, 1) + 'M net income';
    h('div', { class: 'abs row', style: 'left:0;top:634px;width:1740px' }, bd, [['n', 'Named risks', sg(ro) + ' GWh', 'J$' + nf(-ro * RATE2 / 1000, 2) + 'bn', us(ro)], ['', 'Named upside, four items', sg(up) + ' GWh', 'J$' + nf(up * RATE2 / 1000, 2) + 'bn', us(up)], ['y', 'AOP with risks only', f1(AOP.end + ro) + ' GWh', 'AOP ' + f1(AOP.end), ''], ['g', '1% on the run rate', nf(AOP.end * .01, 1) + ' GWh', 'J$' + nf(AOP.end * .01 * RATE2 / 1000, 2) + 'bn', us(AOP.end * .01)]].map(q => `<div class="kpi ${q[0]}" style="padding:10px 18px 10px 24px"><div class="l">${q[1]}</div><div class="v" style="font-size:30px">${q[2]}<small>${q[3]}</small></div><div class="d" style="font-size:15px">${q[4] || '&nbsp;'}</div></div>`).join(''));
  }
});

'''
s = s[:i] + new + s[j:]
open(f, 'w', encoding='utf-8').write(s)
print('stage 2 applied')
