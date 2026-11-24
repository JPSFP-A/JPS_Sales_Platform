/* what "underlying demand" means: four customer decisions that add up to the AOP line */
slide({
  kick: 'What sits inside each 2027 outlook line: underlying residential demand', title: () => `Underlying residential demand adds <em>${sg(AOP.und)} GWh</em> from four decisions`, min: 1, sound: 'off',
  notes: 'Underlying residential demand is the long-run trend in the residential and small commercial book, RT10 and RT20. It is the combined effect of what customers decide for themselves, with the wider economy acting through those decisions. Temperature, solar, the storm recovery and large customers are taken out and have their own lines. <b>Walk the four in order.</b> New premises connect and add their customer charge, with some use moving over from the household they left. Prepaid is part conversion, which moves volume without adding it, and part new facilities. Bucket migration is customers using more and changing bands, mainly because economic growth changes how they behave; it is the largest piece because 2027 starts from the late-2026 level, which already includes the residential recovery, and the July count in the driver report gives +78.0 against the +81.7 carried. Load decline is the other direction: energy efficient practices, one-off events that do not repeat, such as the 2026 World Cup, and customers cutting use because of the high tariff and energy bill. The four add to +83.6.',
  render(bd) {
    const SV = n => SUBV(n), T0 = .6, STEP = 4.2;
    const left = h('div', { class: 'abs card', style: 'left:0;top:0;width:560px;height:560px;padding:6px 8px 0' }, bd);
    const wf = waterfall(left, { w: 540, h: 540, y: [0, 100], lf: 24, cf: 16, m: { l: 14, r: 14, t: 52, b: 84 }, steps: [{ l: 'Customer\nacquisition', v: SV('Customer acquisition') }, { l: 'Prepaid', v: SV('Prepaid') }, { l: 'Bucket\nmigration', v: SV('Bucket migration') }, { l: 'Load\ndecline', v: SV('Load decline') }, { l: 'Underlying\nresidential', v: AOP.und, t: 'total', col: C.ink }] });
    S('text', { x: 14, y: 26, style: 'font-size:18px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;fill:#5F6B7A' }, wf.svg, 'Underlying residential demand, GWh'); wf.play(T0 + .3, STEP);
    h('div', { class: 'abs card', style: 'left:0;top:580px;width:560px;height:130px;padding:14px 22px;background:var(--call);border-color:var(--c)' }, bd, `<div style="font-size:21px;line-height:1.4;color:#2B3C55"><b style="color:var(--ink)">The residential and small commercial book (RT10 and RT20).</b> Temperature, solar, the storm recovery and large customers each have their own line.</div>`);
    const card = (i, x, y, num, name, val, cap) => {
      const t = T0 + STEP * i, el = h('div', { class: 'abs card', style: `left:${x}px;top:${y}px;width:560px;height:370px;padding:12px 18px;opacity:.4;transition:opacity .5s,border-color .5s,box-shadow .5s` }, bd);
      h('div', { style: 'display:flex;align-items:baseline;justify-content:space-between' }, el, `<div style="font-size:22px;font-weight:700;color:var(--ink)"><span style="color:var(--c);margin-right:10px">${num}</span>${name}</div><div class="vv" style="font-size:28px;font-weight:700;color:${val < 0 ? C.neg : C.c};font-variant-numeric:tabular-nums">0.0</div>`);
      const svg = S('svg', { viewBox: '0 0 520 170', width: 520, height: 170, style: 'display:block;margin-top:6px;overflow:visible' }, el);
      h('div', { style: 'font-size:18px;line-height:1.38;color:#2B3C55;margin-top:6px' }, el, cap);
      later(t, () => { el.style.opacity = 1; el.style.borderColor = '#009FDA'; el.style.boxShadow = '0 4px 18px rgba(0,159,218,.22)'; });
      count($('.vv', el), val, 1.2, { sign: true, delay: t, suf: ' GWh' });
      return { svg, t };
    };
    const tw = (c, s, dur, fn, o) => tween(dur, fn, Object.assign({ delay: c.t + s }, o || {}));
    const house = (g, x, col, roof) => { S('rect', { x, y: 105, width: 70, height: 45, rx: 3, fill: col }, g); S('polygon', { points: `${x - 8},105 ${x + 35},72 ${x + 78},105`, fill: roof }, g); S('rect', { x: x + 28, y: 124, width: 14, height: 26, fill: 'rgba(255,255,255,.7)' }, g); S('rect', { x: x + 8, y: 118, width: 12, height: 12, fill: 'rgba(255,255,255,.6)' }, g); };
    const bandN = ['Under 150', '150 to 350', '350 to 550', '550 to 750', '750 to 950', 'Over 950'], CX = i => 55 + i * 82;

    // 1 customer acquisition
    const c1 = card(0, 600, 0, '1', 'Customer acquisition', SV('Customer acquisition'), 'A new premises connects, like a young adult moving out on their own. Some use shifts from the old household, but the connection and its customer charge are new. Plan: 820 RT10 premises a month.');
    {
      const g = c1.svg; S('line', { x1: 10, x2: 510, y1: 150, y2: 150, stroke: C.dim, 'stroke-width': 3 }, g); S('line', { x1: 40, x2: 40, y1: 150, y2: 60, stroke: C.ink, 'stroke-width': 4 }, g); S('line', { x1: 24, x2: 56, y1: 70, y2: 70, stroke: C.ink, 'stroke-width': 4 }, g);
      const ga = S('g', {}, g); house(ga, 120, '#B8C7DB', '#8EA3BF'); S('path', { d: 'M40,70 Q95,98 155,72', stroke: C.ink, 'stroke-width': 2, fill: 'none' }, g);
      const gb = S('g', { opacity: 0 }, g); house(gb, 340, '#8FD3EE', C.c); const wire = S('path', { d: 'M40,70 Q190,125 375,72', stroke: C.c, 'stroke-width': 2.5, fill: 'none', 'stroke-dasharray': 400, 'stroke-dashoffset': 400 }, g);
      const bA = S('rect', { x: 120, y: 24, width: 140, height: 14, rx: 3, fill: '#8EA3BF' }, g), bB = S('rect', { x: 340, y: 24, width: 0, height: 14, rx: 3, fill: C.c }, g);
      const arr = S('path', { d: 'M268,31 L330,31 M322,25 L331,31 L322,37', stroke: C.mut, 'stroke-width': 2, fill: 'none', opacity: 0 }, g), mv = S('text', { x: 299, y: 20, 'text-anchor': 'middle', style: 'font-size:13px;fill:#5F6B7A', opacity: 0 }, g, 'use moves');
      S('text', { x: 155, y: 168, 'text-anchor': 'middle', style: 'font-size:15px;fill:#5F6B7A' }, g, 'Existing household'); S('text', { x: 375, y: 168, 'text-anchor': 'middle', style: 'font-size:15px;fill:#5F6B7A' }, g, 'New premises');
      const coin = S('g', { transform: 'translate(465,100) scale(0)' }, g); S('circle', { r: 24, fill: C.y }, coin); S('text', { y: 8, 'text-anchor': 'middle', style: 'font-size:22px;font-weight:700;fill:#fff' }, coin, '+1'); const cl = S('text', { x: 465, y: 142, 'text-anchor': 'middle', style: 'font-size:14px;fill:#5F6B7A', opacity: 0 }, g, 'customer charge');
      tw(c1, .2, .9, k => { gb.setAttribute('opacity', k); gb.setAttribute('transform', `translate(${(1 - k) * 110},0)`); });
      tw(c1, 1.1, .8, k => wire.setAttribute('stroke-dashoffset', 400 * (1 - k)), { ease: ease.io });
      tw(c1, 1.9, 1.1, k => { bA.setAttribute('width', 140 - 36 * k); bB.setAttribute('width', 78 * k); arr.setAttribute('opacity', k); mv.setAttribute('opacity', k); }, { ease: ease.io });
      tw(c1, 3, .5, k => { coin.setAttribute('transform', `translate(465,100) scale(${k})`); cl.setAttribute('opacity', k); }, { ease: ease.back });
    }

    // 2 prepaid
    const c2 = card(1, 1180, 0, '2', 'Prepaid', SV('Prepaid'), 'Some prepaid growth is customers converting from postpaid, which moves volume without adding any. The rest is new facilities. The plan grows prepaid 2.9% a year against 10.9% seen.');
    {
      const g = c2.svg, B0 = 140; S('line', { x1: 10, x2: 510, y1: B0, y2: B0, stroke: C.dim, 'stroke-width': 3 }, g);
      const pp = S('rect', { x: 70, y: B0 - 90, width: 120, height: 90, rx: 4, fill: '#8EA3BF' }, g), pr = S('rect', { x: 250, y: B0 - 36, width: 120, height: 36, rx: 4, fill: C.y }, g);
      S('text', { x: 130, y: 162, 'text-anchor': 'middle', style: 'font-size:16px;fill:#5F6B7A' }, g, 'Postpaid'); S('text', { x: 310, y: 162, 'text-anchor': 'middle', style: 'font-size:16px;fill:#5F6B7A' }, g, 'Prepaid');
      const chip = S('rect', { width: 56, height: 12, rx: 3, fill: C.y, opacity: 0 }, g), la = S('text', { x: 70, y: 28, style: 'font-size:14px;font-weight:600;fill:#5F6B7A', opacity: 0 }, g, 'Conversion: volume moves, none added');
      const ng = S('g', { opacity: 0 }, g); S('rect', { x: 432, y: 98, width: 44, height: 28, rx: 3, fill: '#8FD3EE' }, ng); S('polygon', { points: '425,98 454,76 483,98', fill: C.c }, ng); S('rect', { x: 448, y: 108, width: 10, height: 18, fill: 'rgba(255,255,255,.7)' }, ng);
      const lb = S('text', { x: 505, y: 28, 'text-anchor': 'end', style: 'font-size:14px;font-weight:600;fill:#5F6B7A', opacity: 0 }, g, 'New facility: volume added');
      tw(c2, .3, 1.3, k => { const x = lerp(75, 255, k), y = lerp(B0 - 96, B0 - 52, k) - Math.sin(Math.PI * k) * 34; chip.setAttribute('x', x); chip.setAttribute('y', y); chip.setAttribute('opacity', k < .98 ? 1 : 0); pp.setAttribute('y', B0 - 90 + 14 * k); pp.setAttribute('height', 90 - 14 * k); pr.setAttribute('y', B0 - 36 - 14 * k); pr.setAttribute('height', 36 + 14 * k); la.setAttribute('opacity', clamp(k * 2 - 1, 0, 1)); }, { ease: ease.io });
      tw(c2, 2, .7, k => ng.setAttribute('opacity', k));
      tw(c2, 2.6, 1, k => { const x = lerp(440, 305, k), y = lerp(86, B0 - 78, k); chip.setAttribute('x', x); chip.setAttribute('y', y); chip.setAttribute('opacity', k < .97 ? 1 : 0); pr.setAttribute('y', B0 - 50 - 28 * k); pr.setAttribute('height', 50 + 28 * k); lb.setAttribute('opacity', clamp(k * 2 - .6, 0, 1)); }, { ease: ease.io });
    }

    // 3 bucket migration: customers change by band, real July on July counts
    const c3 = card(2, 600, 385, '3', 'Bucket migration', SV('Bucket migration'), 'Economic growth is the main driver. As incomes and activity recover, customers add equipment and use more, and households grow, so they move up the consumption bands. Temperature is excluded. Under 150 and 150 to 350 kWh lose 8,191 customers and the bands from 350 up gain 7,940.');
    {
      const g = c3.svg, BL = 88, SC = 60 / 4582, BO = ['<150', '150>350', '350>550', '550>750', '750>950', 'over 950'], ch = BO.map(b => D.bands['2026-09'][b][1] - D.bands['2025-09'][b][1]); S('line', { x1: 10, x2: 510, y1: BL, y2: BL, stroke: C.dim, 'stroke-width': 2 }, g);
      bandN.forEach((n, i) => S('text', { x: CX(i), y: 14, 'text-anchor': 'middle', style: 'font-size:13px;fill:#5F6B7A' }, g, n));
      const bars = ch.map((v, i) => S('rect', { x: CX(i) - 23, y: BL, width: 46, height: 0, rx: 3, fill: v < 0 ? C.neg : C.c }, g));
      const vl = ch.map((v, i) => S('text', { x: CX(i), y: v < 0 ? BL + Math.abs(v) * SC + 18 : BL - v * SC - 6, 'text-anchor': 'middle', style: `font-size:15px;font-weight:700;fill:${v < 0 ? C.neg : C.ink}`, opacity: 0 }, g, (v < 0 ? MN : '+') + nf(v, 0)));
      const dest = [2, 2, 2, 2, 2, 3, 3, 3, 4, 4, 5, 5], dots = dest.map(() => S('circle', { r: 5, fill: C.c, cx: CX(0), cy: BL + 26, opacity: 0 }, g));
      dots.forEach((dt, i) => { const d = dest[i], tx = CX(d), ty = BL - ch[d] * SC - 16; tw(c3, .4 + i * .13, 1, k => { dt.setAttribute('cx', lerp(CX(i % 2), tx, k)); dt.setAttribute('cy', lerp(BL + 26, ty, k) - Math.sin(Math.PI * k) * 38); dt.setAttribute('opacity', clamp(k * 6, 0, 1) * clamp((1 - k) * 8, 0, 1)); }, { ease: ease.io }); });
      bars.forEach((r, i) => tw(c3, .8, 1.8, k => { const v = ch[i], hh = Math.abs(v) * SC * k; r.setAttribute('height', hh); r.setAttribute('y', v < 0 ? BL : BL - hh); }, { ease: ease.io }));
      vl.forEach(t => tw(c3, 2.6, .5, k => t.setAttribute('opacity', k)));
    }

    // 4 load decline: use per customer by band
    const c4 = card(3, 1180, 385, '4', 'Load decline', SV('Load decline'), 'Use per customer falls at the two ends of the book. Customers adopt energy efficient practices, one-off events do not repeat, such as the 2026 World Cup, and some cut use because of the high tariff and energy bill. The middle bands are flat.');
    {
      const g = c4.svg, BL = 52, SC = 9, kc = ['<150', '150>350', '350>550', '550>750', '750>950', 'over 950'].map(b => { const x = D.bands['2025-09'][b], y = D.bands['2026-09'][b]; return Math.round(((y[0] / y[1]) / (x[0] / x[1]) * 100 - 100) * 10) / 10; }); S('line', { x1: 10, x2: 510, y1: BL, y2: BL, stroke: C.dim, 'stroke-width': 2 }, g);
      bandN.forEach((n, i) => S('text', { x: CX(i), y: 14, 'text-anchor': 'middle', style: 'font-size:13px;fill:#5F6B7A' }, g, n));
      const bars = kc.map((v, i) => S('rect', { x: CX(i) - 23, y: BL, width: 46, height: 0, rx: 3, fill: v < 0 ? C.neg : C.y }, g));
      const vl = kc.map((v, i) => S('text', { x: CX(i), y: v < 0 ? BL + Math.abs(v) * SC + 16 : BL - v * SC - 5, 'text-anchor': 'middle', style: `font-size:14px;font-weight:700;fill:${v < 0 ? C.neg : C.ink}`, opacity: 0 }, g, pc(v)));
      bars.forEach((r, i) => tw(c4, .4, 1.4, k => { const v = kc[i], hh = Math.abs(v) * SC * k; r.setAttribute('height', hh); r.setAttribute('y', v < 0 ? BL : BL - hh); }, { ease: ease.io }));
      vl.forEach(t => tw(c4, 1.7, .5, k => t.setAttribute('opacity', k)));
      const tags = [['Energy saving and efficiency', 0], ['Response to higher prices', 0], ['Other changes in behaviour', 1], ['One-off events, e.g. 2026 World Cup', 1]], rx = [10, 10];
      tags.forEach(([t, r], i) => { const w = t.length * 6.6 + 22, x = rx[r], y = 126 + r * 24; rx[r] += w + 10; const tg = S('g', { opacity: 0 }, g); S('rect', { x, y, width: w, height: 20, rx: 10, fill: '#FFF4E0', stroke: C.y }, tg); S('text', { x: x + w / 2, y: y + 14.5, 'text-anchor': 'middle', style: 'font-size:13.5px;font-weight:600;fill:#7A4B00' }, tg, t); tw(c4, 1.8 + i * .45, .5, k => { tg.setAttribute('opacity', k); tg.setAttribute('transform', `translate(0,${(1 - k) * 8})`); }); });
    }
    h('div', { class: 'abs btn', style: 'left:0;top:735px' }, bd, '&#8635; Replay').onclick = () => go(cur);
  }
});
