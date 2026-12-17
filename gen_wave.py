import re

def catmull(pts):
    p = list(pts)
    ext = [p[0]] + p + [p[-1]]
    d = [f"M{p[0][0]:.1f} {p[0][1]:.1f}"]
    for i in range(len(p) - 1):
        p0, p1, p2, p3 = ext[i], ext[i+1], ext[i+2], ext[i+3]
        c1 = (p1[0] + (p2[0]-p0[0])/6.0, p1[1] + (p2[1]-p0[1])/6.0)
        c2 = (p2[0] - (p3[0]-p1[0])/6.0, p2[1] - (p3[1]-p1[1])/6.0)
        d.append(f"C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}")
    return "".join(d)

def tail(pts):
    d = catmull(pts)
    return d[d.index('C'):]

def lerp(xs, ys, x):
    if x <= xs[0]: return ys[0]
    if x >= xs[-1]: return ys[-1]
    for i in range(len(xs)-1):
        if xs[i] <= x <= xs[i+1]:
            t = (x-xs[i])/(xs[i+1]-xs[i])
            return ys[i]*(1-t)+ys[i+1]*t
    return ys[-1]

def band(lower, thick, frac=1.0):
    """filled shape between lower edge and (lower - thick*frac), left->right"""
    tx = [t[0] for t in thick]; ty = [t[1] for t in thick]
    up = [(x, y - lerp(tx, ty, x)*frac) for x, y in lower]
    low = list(reversed(lower))
    return catmull(up) + f"L{low[0][0]:.1f} {low[0][1]:.1f}" + tail(low) + "Z"

def ribbon(center, thick):
    cx = [p[0] for p in center]; cy = [p[1] for p in center]
    tx = [t[0] for t in thick];  ty = [t[1] for t in thick]
    up = [(x, y - lerp(tx, ty, x)/2) for x, y in center]
    dn = [(x, y + lerp(tx, ty, x)/2) for x, y in center]
    dn.reverse()
    return catmull(up) + f"L{dn[0][0]:.1f} {dn[0][1]:.1f}" + tail(dn) + "Z"

# ---------- geometry from the reference (1024 wide) ----------
CREAM = [(0,148),(40,137),(80,131),(120,128),(170,127),(220,128),(270,133),(320,140),
         (370,151),(420,162),(470,174),(520,186),(570,197),(620,205),(670,211),(710,212),
         (750,209),(790,203),(830,196),(870,189),(900,182),(925,172),(950,158),(975,149),
         (1000,145),(1024,144)]

GLOW_LOW = [(0,148),(40,137),(80,131),(120,128),(170,127),(220,128),(270,133),(320,140),
            (370,151),(420,162),(470,174),(520,186),(570,197),(620,205),(670,211),(710,211),
            (750,206),(790,199),(830,187),(865,170),(895,155),(925,145),(955,138),(985,134),(1024,131)]

# gold band thickness in viewBox units (1 unit = 0.381 css px at 390 wide)
T = [(0,21),(60,22),(140,23),(240,24),(340,24),(440,24),(540,24),(620,24),(700,24),
     (780,24),(850,24),(910,23),(970,21),(1024,20)]

SWEEP_C = [(762,129),(800,121),(840,116),(885,112),(930,113),(975,118),(1024,124)]
SWEEP_T = [(762,0.6),(800,4),(860,7),(920,8),(980,7.5),(1024,6)]

cream_d = catmull(CREAM) + "L1024 232L0 232Z"
deep_d  = band(GLOW_LOW, T, 1.0)
light_d = band(GLOW_LOW, T, 0.5)
sweep_d = ribbon(SWEEP_C, SWEEP_T)
edge_d  = catmull(GLOW_LOW)          # feather follows the cream edge

top_edge_d = catmull([(x, y - lerp([t[0] for t in T], [t[1] for t in T], x)) for x, y in GLOW_LOW])

svg = (
 '<svg class="bw-wave" viewBox="0 0 1024 232" preserveAspectRatio="none" aria-hidden="true">'
 '<defs>'
 '<linearGradient id="bwCream" x1="0" y1="0" x2="0" y2="1"><stop class="c1" offset="0"/><stop class="c2" offset="1"/></linearGradient>'
 '<linearGradient id="bwBandBase" x1="0" y1="0" x2="1" y2="0">'
 '<stop offset="0" stop-color="#cd9038"/><stop offset="0.35" stop-color="#d8a047"/>'
 '<stop offset="0.7" stop-color="#ddaa52"/><stop offset="1" stop-color="#d59a44"/></linearGradient>'
 '<linearGradient id="bwRibbon" x1="0" y1="0" x2="1" y2="0">'
 '<stop offset="0" stop-color="#c08535"/><stop offset="0.5" stop-color="#d9a44c"/>'
 '<stop offset="1" stop-color="#c98f3a"/></linearGradient>'
 '<clipPath id="bwClip" clipPathUnits="userSpaceOnUse"><path d="' + deep_d + '"/></clipPath>'
 '<filter id="bwAA" x="-3%" y="-15%" width="106%" height="130%"><feGaussianBlur stdDeviation="0.8"/></filter>'
 '<filter id="bwB2" x="-5%" y="-30%" width="110%" height="160%"><feGaussianBlur stdDeviation="2"/></filter>'
 '<filter id="bwB3" x="-5%" y="-30%" width="110%" height="160%"><feGaussianBlur stdDeviation="3.4"/></filter>'
 '</defs>'
 f'<path class="bw-cream" fill="url(#bwCream)" d="{cream_d}"/>'
 '<g class="bw-gold-g">'
 f'<path class="bw-sweep" fill="url(#bwRibbon)" d="{sweep_d}"/>'
 f'<path class="bw-gold" fill="url(#bwBandBase)" filter="url(#bwAA)" d="{deep_d}"/>'
 '<g clip-path="url(#bwClip)">'
 f'<path fill="none" stroke="#a15a1e" stroke-opacity="0.55" stroke-width="15" filter="url(#bwB3)" d="{top_edge_d}"/>'
 f'<path fill="none" stroke="#9c5418" stroke-opacity="0.9" stroke-width="6" filter="url(#bwB2)" d="{top_edge_d}"/>'
 f'<path fill="none" stroke="#f0d09b" stroke-opacity="0.9" stroke-width="10" filter="url(#bwB3)" d="{edge_d}"/>'
 f'<path fill="none" stroke="#fae8c6" stroke-width="4" filter="url(#bwB2)" d="{edge_d}"/>'
 '</g>'
 f'<path class="bw-feather" fill="none" stroke="#f8efdf" stroke-opacity="0.85" stroke-width="7" filter="url(#bwB3)" d="{edge_d}"/>'
 '</g></svg>'
)

p = '/downloads/bw-prep/index.html'
s = open(p, encoding='utf-8').read()
m = re.search(r'<svg class="bw-wave".*?</svg>', s, re.S)
assert m, 'wave svg not found'
open(p, 'w', encoding='utf-8').write(s[:m.start()] + svg + s[m.end():])
print('wave replaced', len(svg))
