import json, re, statistics
from PIL import Image

ref = Image.open('ref.jpg').convert('RGB'); W, H = ref.size; px = ref.load()
cur = json.load(open('curves.json'))
cream = {int(k): v for k, v in cur['cream'].items()}
edge = {int(k): tuple(v) for k, v in cur['edge'].items()}
upper = {}

def smooth(d, k=7):
    xs = sorted(d)
    out = {}
    for x in xs:
        vals = [d[y] for y in xs if abs(y - x) <= k]
        out[x] = statistics.median(vals)
    return out

def smooth_pair(d, k=7):
    xs = sorted(d)
    out = {}
    for x in xs:
        vals = [d[y] for y in xs if abs(y - x) <= k]
        out[x] = (statistics.median([v[0] for v in vals]), statistics.median([v[1] for v in vals]))
    return out

cream = smooth(cream)
edge = smooth_pair(edge)
upper = smooth_pair(upper)

# ---------- doodle alpha extraction ----------
X0, Y0, X1, Y1 = 0, 12, 252, 216
bg = {}
for y in range(Y0, Y1):
    cols = [px[x, y] for x in range(430, 545)]
    bg[y] = tuple(statistics.median([c[i] for c in cols]) for i in range(3))
ink = (250, 238, 219)
out = Image.new('RGBA', (X1 - X0, Y1 - Y0), (ink[0], ink[1], ink[2], 0))
op = out.load()
for y in range(Y0, Y1):
    b = bg[y]
    for x in range(X0, X1):
        r, g, bl = px[x, y]
        L = 0.299 * r + 0.587 * g + 0.114 * bl
        a = 0.0
        if L <= 190 and (r - bl) >= 18:
            parts = []
            for c, bc in zip((r, g, bl), b):
                den = (ink[0] - bc) if False else None
            for i, c in enumerate((r, g, bl)):
                den = ink[i] - b[i]
                if abs(den) > 8:
                    parts.append((c - b[i]) / den)
            a = max(0.0, min(1.0, sum(parts) / max(1, len(parts))))
        # mask the pill area and the top status strip
        if 112 <= x and 96 <= y <= 178:
            a = 0.0
        if y < 26:
            a = 0.0
        if x >= 118 and y < 76:
            a = 0.0
        if y < 100 and (r - bl) < 22:
            a = 0.0
        if a < 0.04:
            a = 0.0
        op[x - X0, y - Y0] = (ink[0], ink[1], ink[2], int(round(a * 255)))
# doodle.png is produced by mkdoodle.py
print('doodle.png', out.size, 'alpha max', max(p[3] for p in out.getdata()))

# ---------- gold colour stops ----------
stops = []
for f in [i / 12 for i in range(13)]:
    x = int(f * (W - 1))
    best = None
    for dx in range(0, 60):
        for xx in (x - dx, x + dx):
            if xx in edge:
                best = xx; break
        if best is not None: break
    if best is None:
        stops.append(None); continue
    a, b = edge[best]
    mid = (a + b) // 2
    stops.append('#%02x%02x%02x' % px[best, mid])
print('gold stops', stops)

# ---------- svg ----------
def poly_cream():
    pts = [(x, cream[x]) for x in sorted(cream) if x % 4 == 0]
    d = 'M0 %d' % pts[0][1] + ''.join('L%d %d' % (x, y) for x, y in pts[1:])
    return d + 'L1024 232L0 232Z'

def poly_band(d):
    xs = sorted(d)
    if not xs: return ''
    # contiguous segments
    segs = []; s = xs[0]; p = xs[0]
    for x in xs[1:]:
        if x - p > 6:
            segs.append((s, p)); s = x
        p = x
    segs.append((s, p))
    parts = []
    for a, b in segs:
        if b - a < 8: continue
        seq = [x for x in range(a, b + 1, 4) if x in d]
        if len(seq) < 3: continue
        top = 'M%d %d' % (seq[0], d[seq[0]][0] - 3) + ''.join('L%d %d' % (x, d[x][0]) for x in seq[1:])
        bot = ''.join('L%d %d' % (x, d[x][1]) for x in reversed(seq))
        parts.append(top + bot + 'Z')
    return ''.join(parts)

for i, c in enumerate(stops):
    if c is None:
        for j in range(1, len(stops)):
            if i - j >= 0 and stops[i - j]: stops[i] = stops[i - j]; break
            if i + j < len(stops) and stops[i + j]: stops[i] = stops[i + j]; break
stops[0] = stops[1]
ex = [x for x in range(0, 1024, 4) if x in edge]
edge_line = ('M%d %d' % (ex[0], edge[ex[0]][0] - 3) + ''.join('L%d %d' % (x, edge[x][0]) for x in ex[1:])) if ex else ''
gold_stops = ''.join(
    '<stop offset="%.3f" stop-color="%s"/>' % (i / 12, c) for i, c in enumerate(stops))
svg = ('<svg class="bw-wave" viewBox="0 0 1024 232" preserveAspectRatio="none" aria-hidden="true">'
       '<defs><linearGradient id="bwGold" x1="0" y1="0" x2="1" y2="0">' + gold_stops +
       '</linearGradient></defs>'
       '<path fill="url(#bwGold)" d="' + poly_band(edge) + '"/>'
       '<path fill="none" stroke="#fff0d2" stroke-opacity=".38" stroke-width="2" stroke-linecap="round" d="' + edge_line + '"/>'
       '<path fill="var(--bg)" d="' + poly_cream() + '"/></svg>')
open('wave.svg.txt', 'w').write(svg)
print('svg bytes', len(svg))

# ---------- patch index.html ----------
h = open('index.html', encoding='utf-8').read()
h = re.sub(r'<nav class="branchbar".*?</nav>\n', '', h, count=1, flags=re.S)
h = re.sub(r'<svg class="bw-doodle".*?</svg>', '<img class="bw-doodle" src="doodle.png" alt="" width="252" height="208">', h, count=1, flags=re.S)
h = re.sub(r'<svg class="bw-wave".*?</svg>', svg, h, count=1, flags=re.S)
h = re.sub(r'<script>\s*\(function\(\)\{\s*var bar=document\.getElementById\(.branchbar.\).*?</script>\n', '', h, count=1, flags=re.S)
h = h.replace('style.css?v=5', 'style.css?v=6').replace('app.js?v=4', 'app.js?v=5')
open('index.html', 'w', encoding='utf-8').write(h)
print('index patched; branchbar left:', h.count('branchbar'), 'bbTrack left:', h.count('bbTrack'))
