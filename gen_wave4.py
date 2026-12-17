import math, re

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

# ---------- geometry measured from his mockup (1024 wide) ----------
CREAM = [(0,148),(40,137),(80,131),(120,128),(170,127),(220,128),(270,133),(320,140),
         (370,151),(420,162),(470,174),(520,186),(570,197),(620,205),(670,211),(710,212),
         (750,209),(790,203),(830,196),(870,189),(900,182),(925,172),(950,158),(975,149),
         (1000,145),(1024,144)]

# lower edge of the gold band: hugs the cream on the left, lifts off gradually to the
# right so the band floats above the cream with a maroon gap at the right edge
GLOW_LOW = [(0,148),(40,137),(80,131),(120,128),(170,127),(220,128),(270,133),(320,140),
            (370,151),(420,162),(470,174),(520,186),(570,197),(620,205),(670,211),(710,211),
            (750,206),(790,199),(830,187),(865,170),(895,155),(925,145),(955,138),(985,134),(1024,131)]

# perpendicular thickness of the band (viewBox units, 1 unit = 0.381 css px at 390 wide)
T = [(0,21),(60,22),(140,23),(240,24),(340,24),(440,24),(540,24),(620,24),(700,24),
     (780,24),(850,24),(910,24),(970,24),(1024,24)]

TX = [t[0] for t in T]; TY = [t[1] for t in T]
def thick(x): return lerp(TX, TY, x)

def normals(pts):
    n = len(pts); out = []
    for i in range(n):
        a = pts[max(0, i-1)]; b = pts[min(n-1, i+1)]
        tx, ty = b[0]-a[0], b[1]-a[1]
        L = math.hypot(tx, ty) or 1.0
        out.append((ty/L, -tx/L))          # rotate tangent +90deg -> points up (smaller y)
    return out

NORM = normals(GLOW_LOW)

def off(pts, dist):
    out = []
    for (x, y), (nx, ny) in zip(pts, NORM):
        d = dist(x) if callable(dist) else dist
        out.append((x + nx*d, y + ny*d))
    return out

# band: constant perpendicular thickness, no wedge
TOP = off(GLOW_LOW, thick)
band_d = catmull(TOP) + f"L{GLOW_LOW[-1][0]:.1f} {GLOW_LOW[-1][1]:.1f}" + tail(list(reversed(GLOW_LOW))) + "Z"

cream_d = catmull(CREAM) + "L1024 232L0 232Z"
top_d   = catmull(TOP)
low_d   = catmull(GLOW_LOW)

# thin companion line: follows the reference - nearly flat above the band, converging
# into the band near the right edge so the gold never breaks at the edge
def top_y(x):
    xs=[p[0] for p in TOP]; ys=[p[1] for p in TOP]
    return lerp(xs, ys, x)

LINE_T = 7.0
PROFILE = [(0,27),(120,27),(240,27),(400,27),(560,27),(700,27),(800,26),
           (860,23),(910,18),(950,12),(985,5),(1010,0),(1024,-6)]
line_pts = [(float(x), top_y(x)-g) for x, g in PROFILE]
line_d = catmull(line_pts)

svg = (
 '<svg class="bw-wave" viewBox="0 0 1024 232" preserveAspectRatio="none" aria-hidden="true">'
 '<defs>'
 '<linearGradient id="bwCream" x1="0" y1="0" x2="0" y2="1"><stop class="c1" offset="0"/><stop class="c2" offset="1"/></linearGradient>'
 '<linearGradient id="bwBandBase" x1="0" y1="0" x2="1" y2="0">'
 '<stop offset="0" stop-color="#cd9038"/><stop offset="0.35" stop-color="#d8a047"/>'
 '<stop offset="0.7" stop-color="#ddaa52"/><stop offset="1" stop-color="#d59a44"/></linearGradient>'
 '<linearGradient id="bwFade" x1="0" y1="0" x2="1" y2="0">'
 '<stop offset="0" stop-color="#f8efdf" stop-opacity="0.9"/>'
 '<stop offset="0.66" stop-color="#f8efdf" stop-opacity="0.8"/>'
 '<stop offset="0.82" stop-color="#f8efdf" stop-opacity="0"/>'
 '<stop offset="1" stop-color="#f8efdf" stop-opacity="0"/></linearGradient>'
 '<clipPath id="bwClip" clipPathUnits="userSpaceOnUse"><path d="' + band_d + '"/></clipPath>'
 '<filter id="bwAA" x="-3%" y="-15%" width="106%" height="130%"><feGaussianBlur stdDeviation="1.5"/></filter>'
 '<filter id="bwB2" x="-6%" y="-40%" width="112%" height="180%"><feGaussianBlur stdDeviation="2"/></filter>'
 '<filter id="bwB3" x="-6%" y="-40%" width="112%" height="180%"><feGaussianBlur stdDeviation="3.4"/></filter>'
 '</defs>'
 f'<path class="bw-cream" fill="url(#bwCream)" d="{cream_d}"/>'
 '<g class="bw-gold-g">'
 f'<path class="bw-sweep" fill="none" stroke="#d09a44" stroke-width="{LINE_T}" stroke-linecap="butt" d="{line_d}"/>'
 f'<path class="bw-gold" fill="url(#bwBandBase)" filter="url(#bwAA)" d="{band_d}"/>'
 '<g clip-path="url(#bwClip)">'
 f'<path fill="none" stroke="#a15a1e" stroke-opacity="0.5" stroke-width="15" filter="url(#bwB3)" d="{top_d}"/>'
 f'<path fill="none" stroke="#9c5418" stroke-opacity="0.9" stroke-width="6" filter="url(#bwB2)" d="{top_d}"/>'
 f'<path fill="none" stroke="#f0d09b" stroke-opacity="0.9" stroke-width="10" filter="url(#bwB3)" d="{low_d}"/>'
 f'<path fill="none" stroke="#fae8c6" stroke-width="4" filter="url(#bwB2)" d="{low_d}"/>'
 '</g>'
 f'<path class="bw-feather" fill="none" stroke="url(#bwFade)" stroke-width="7" filter="url(#bwB3)" d="{low_d}"/>'
 '</g></svg>'
)

p = '/downloads/bw-prep/index.html'
s = open(p, encoding='utf-8').read()
m = re.search(r'<svg class="bw-wave".*?</svg>', s, re.S)
assert m, 'wave svg not found'
open(p, 'w', encoding='utf-8').write(s[:m.start()] + svg + s[m.end():])
print('wave replaced', len(svg))
