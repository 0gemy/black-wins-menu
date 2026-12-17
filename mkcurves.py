import json, bisect
from PIL import Image

im = Image.open('ref.jpg').convert('RGB'); W, H = im.size; px = im.load()

def cls(p):
    r, g, b = p
    if r > 235 and g > 226 and b > 205:      # cream field
        return 'C'
    if r > 140 and 95 < g < 218 and b < 200 and (r - b) > 55 and g > b:   # gold
        return 'G'
    return 'M'

cream = {}
for x in range(W):
    for y in range(196, 340):
        if cls(px[x, y]) == 'C' and all(cls(px[x, y + k]) == 'C' for k in range(0, 20, 2)):
            cream[x] = y; break
    else:
        cream[x] = None

ok = sorted([x for x in cream if cream[x]])
for x in [x for x in cream if cream[x] is None]:
    i = bisect.bisect(ok, x)
    a = ok[max(0, i - 1)]; b = ok[min(len(ok) - 1, i)]
    cream[x] = round(cream[a] + (cream[b] - cream[a]) * (x - a) / max(1, (b - a)))

goldruns = {}
for x in range(W):
    lo = 180 if x >= 780 else 196
    if 540 <= x <= 715:
        lo = 200
    runs = []; st = None
    for y in range(lo, 320):
        k = cls(px[x, y]) == 'G'
        if k and not st: st = y
        if not k and st:
            if y - st >= 3: runs.append((st, y - 1))
            st = None
    if st and 320 - st >= 3: runs.append((st, 319))
    goldruns[x] = runs

edge = {}; upper = {}
for x, runs in goldruns.items():
    if not runs: continue
    near = [r for r in runs if abs(r[1] - cream[x]) <= 16]
    far = [r for r in runs if r[1] < cream[x] - 22]
    if near: edge[x] = near[-1]
    if far: upper[x] = far[0]

S = 68                      # phone status bar height in the reference screenshot
cream = {x: y - S for x, y in cream.items()}
edge = {x: (a - S, b - S) for x, (a, b) in edge.items()}
json.dump({'H': 232, 'cream': {str(k): v for k, v in cream.items()},
           'edge': {str(k): list(v) for k, v in edge.items()}}, open('curves.json', 'w'))
print('cream', min(cream.values()), max(cream.values()), 'edge', len(edge), 'upper', len(upper))
print('thickness samples', [(x, edge[x][1] - edge[x][0]) for x in (100, 300, 520, 800, 940) if x in edge])
