# -*- coding: utf-8 -*-
# Parish graph as a picture in the original lollipop style (the other three charts stay native and editable).
s = open('_deck_oct.py', encoding='utf-8').read()
i = s.index("# parish chart: native XY scatter lollipop"); j = s.index("settext(s4, 217")
NEW = r"""# parish graph: picture in the original lollipop style (matplotlib, high resolution); the other charts on the slide stay native
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
names = ['Westmoreland', 'St. Elizabeth', 'Hanover', 'Trelawny', 'St. James', 'Manchester', 'St. Catherine', 'St. Thomas']
vals = [round(S4['parish'][n], 1) for n in names]
W_, H_ = 5450000, 1960000
fig = plt.figure(figsize=(W_ / 914400, H_ / 914400), dpi=400)
ax = fig.add_axes([0.255, 0.115, 0.545, 0.72]); ax.set_xlim(-30, 8); ax.set_ylim(-0.6, 7.6); ax.invert_yaxis()
for g in (-30, -20, -10): ax.axvline(g, color='#E2E9F0', lw=0.8, zorder=0)
ax.axvline(0, color='#9AA5B5', lw=1.1, zorder=1)
for k, (n, v) in enumerate(zip(names, vals)):
    col = '#114E91' if k < 5 else '#00A9DE'
    ax.plot([0, v], [k, k], color=col, lw=2.0, solid_capstyle='butt', zorder=2); ax.plot([v], [k], 'o', color=col, ms=7.2, zorder=3)
    fig.text(0.012, 0.835 - 0.72 * (k + 0.6) / 8.2, n, ha='left', va='center', fontsize=7.6, color='#17263B')
    txt = f'+{v:.1f}%' if v >= 0 else f'−{abs(v):.1f}%'
    fig.text(0.985, 0.835 - 0.72 * (k + 0.6) / 8.2, txt, ha='right', va='center', fontsize=7.6, fontweight='bold', color='#1F8A4C' if v >= 0 else '#B33F49')
ax.xaxis.tick_top(); ax.set_xticks([-30, -20, -10, 0]); ax.set_xticklabels(['-30%', '-20%', '-10%', '0%'], fontsize=6.4, color='#5C6B7F')
ax.tick_params(axis='x', length=0, pad=3); ax.set_yticks([])
for sp in ax.spines.values(): sp.set_visible(False)
fig.patch.set_alpha(0); ax.patch.set_alpha(0); fig.savefig(HERE + r'\parish_oct.png', transparent=True); plt.close(fig)
_old = [143, 145, 147, 151, 153, 155, 159, 161, 163, 167, 169, 171, 175, 177, 179, 183, 185, 187, 191, 193, 195, 199, 201, 203] + [141, 149, 157, 165, 173, 181, 189, 197] + [127, 131, 135, 139, 125, 129, 133, 137]
_tree = s4.shapes._spTree; _pos = list(_tree).index(shp(s4, _old[0])._element)
for sid in _old: _tree.remove(shp(s4, sid)._element)
_pic = s4.shapes.add_picture(HERE + r'\parish_oct.png', 6256020, 3640000, W_, H_); _tree.remove(_pic._element); _tree.insert(_pos, _pic._element)
"""
s = s[:i] + NEW + s[j:]
open('_deck_oct.py', 'w', encoding='utf-8').write(s); print('patched')
