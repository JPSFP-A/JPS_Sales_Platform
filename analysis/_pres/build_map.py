# -*- coding: utf-8 -*-
# Schematic map of Jamaica: coastline polygon plus parish regions as a Voronoi partition of approximate parish seats, clipped to the coast.
# Kingston and St Andrew are one region (the platform splits them North and South); Portmore sits in St Catherine.
import json, math
H = r'C:\Projects\Sales_Platform\analysis\_pres'
COAST = [(-78.37, 18.27), (-78.34, 18.33), (-78.27, 18.39), (-78.19, 18.44), (-78.09, 18.46), (-77.98, 18.48), (-77.90, 18.47), (-77.78, 18.49), (-77.65, 18.50),
         (-77.52, 18.48), (-77.40, 18.47), (-77.28, 18.46), (-77.17, 18.43), (-77.05, 18.41), (-76.95, 18.40), (-76.86, 18.36), (-76.78, 18.27), (-76.66, 18.22),
         (-76.52, 18.20), (-76.44, 18.17), (-76.35, 18.11), (-76.26, 18.03), (-76.20, 17.95), (-76.19, 17.89),
         (-76.28, 17.85), (-76.40, 17.86), (-76.55, 17.87), (-76.68, 17.88), (-76.78, 17.89), (-76.83, 17.93), (-76.90, 17.94), (-76.97, 17.88), (-77.02, 17.82), (-77.10, 17.76),
         (-77.15, 17.70), (-77.25, 17.79), (-77.35, 17.84), (-77.45, 17.86), (-77.56, 17.87), (-77.66, 17.86), (-77.76, 17.86), (-77.84, 17.97), (-77.89, 18.04),
         (-77.99, 18.07), (-78.07, 18.14), (-78.15, 18.20), (-78.25, 18.24), (-78.33, 18.24)]
SEATS = {'Hanover': (-78.13, 18.39), 'Westmoreland': (-78.17, 18.16), 'St. James': (-77.93, 18.31), 'Trelawny': (-77.63, 18.37), 'St. Elizabeth': (-77.78, 17.99),
         'Manchester': (-77.50, 18.06), 'Clarendon': (-77.27, 17.95), 'St. Ann': (-77.20, 18.36), 'St. Mary': (-76.93, 18.26), 'Portland': (-76.50, 18.16),
         'St. Thomas': (-76.45, 17.97), 'St. Catherine': (-77.03, 18.03), 'Kingston & St Andrew': (-76.79, 18.04)}
LON0, LAT0, S = -78.45, 18.56, 440.0
KX = math.cos(math.radians(18.2))
def P(lon, lat): return ((lon - LON0) * KX * S, (LAT0 - lat) * S)
def chaikin(pts, n=3):
    for _ in range(n):
        out = []
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]
            out += [(0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]), (0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1])]
        pts = out
    return pts
def clip(poly, p, q):
    # keep the side of the bisector closer to p than to q
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2; nx, ny = q[0] - p[0], q[1] - p[1]
    f = lambda v: (v[0] - mx) * nx + (v[1] - my) * ny
    out = []
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]; fa, fb = f(a), f(b)
        if fa <= 0: out.append(a)
        if (fa < 0 < fb) or (fb < 0 < fa):
            t = fa / (fa - fb); out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
    return out
poly = chaikin([P(*c) for c in COAST])
seat = {k: P(*v) for k, v in SEATS.items()}
def d_of(pts): return 'M' + 'L'.join('%.1f,%.1f' % p for p in pts) + 'Z'
def centroid(pts):
    a = cx = cy = 0
    for i in range(len(pts)):
        x0, y0 = pts[i]; x1, y1 = pts[(i + 1) % len(pts)]; c = x0 * y1 - x1 * y0; a += c; cx += (x0 + x1) * c; cy += (y0 + y1) * c
    a *= 0.5; return (cx / (6 * a), cy / (6 * a))
cells = {}
for k, p in seat.items():
    cell = poly
    for j, q in seat.items():
        if j != k: cell = clip(cell, p, q)
    cx, cy = centroid(cell); cells[k] = {'d': d_of(cell), 'cx': round(cx, 1), 'cy': round(cy, 1), 'sx': round(p[0], 1), 'sy': round(p[1], 1)}
xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
out = {'outline': d_of(poly), 'cells': cells, 'bbox': [round(min(xs), 1), round(min(ys), 1), round(max(xs), 1), round(max(ys), 1)],
       # places, in map pixels (approximate positions, for illustration)
       'places': {k: [round(v, 1) for v in P(*c)] for k, c in {
           'Montego Bay': (-77.93, 18.47), 'Rose Hall': (-77.85, 18.50), 'Runaway Bay': (-77.33, 18.46), 'Whitehouse': (-78.03, 18.09), 'Negril': (-78.34, 18.29),
           'Kingston': (-76.80, 17.97), 'Landfall': (-78.07, 18.13), 'StormStart': (-79.15, 17.20), 'StormExit': (-77.55, 18.52), 'StormFar': (-78.9, 17.45), 'Alcoa': (-77.37, 17.88)}.items()}}
json.dump(out, open(H + r'\map.json', 'w')); print(out['bbox'], {k: (v['cx'], v['cy']) for k, v in cells.items()})
