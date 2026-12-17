import json, statistics
from PIL import Image, ImageFilter

ref = Image.open('ref.jpg').convert('RGB'); px = ref.load()
cur = json.load(open('curves.json'))
cream = {int(k): v + 68 for k, v in cur['cream'].items()}

X0, Y0, X1, Y1 = 0, 10, 252, 218
w, h = X1 - X0, Y1 - Y0

# background maroon per row, sampled from a clean column band
bg = {}
for y in range(Y0, Y1):
    cols = [px[x, y] for x in range(430, 545)]
    bg[y] = tuple(statistics.median([c[i] for c in cols]) for i in range(3))

ink = (250, 238, 219)

# mask of crisp white status-bar glyphs, dilated
white = Image.new('L', (w, h), 0)
wp = white.load()
for y in range(Y0, Y1):
    for x in range(X0, X1):
        r, g, b = px[x, y]
        if min(r, g, b) > 190 and max(r, g, b) - min(r, g, b) < 26:
            wp[x - X0, y - Y0] = 255
white = white.filter(ImageFilter.MaxFilter(15))

out = Image.new('RGBA', (w, h), (ink[0], ink[1], ink[2], 0))
op = out.load()
wp = white.load()
kept = 0
for y in range(Y0, Y1):
    b = bg[y]
    for x in range(X0, X1):
        if wp[x - X0, y - Y0] > 0:
            continue
        if 112 <= x and 96 <= y <= 178:      # the pill sits here
            continue
        if y >= cream.get(x, 999) - 26:      # wave / cream area
            continue
        r, g, bl = px[x, y]
        L = 0.299 * r + 0.587 * g + 0.114 * bl
        if L > 175 or (r - bl) < 14:
            continue
        parts = []
        for i, c in enumerate((r, g, bl)):
            den = ink[i] - b[i]
            if abs(den) > 8:
                parts.append((c - b[i]) / den)
        a = max(0.0, min(0.8, sum(parts) / max(1, len(parts))))
        if a < 0.05:
            continue
        op[x - X0, y - Y0] = (ink[0], ink[1], ink[2], int(round(a * 255)))
        kept += 1
out.save('doodle.png')
print('doodle.png', out.size, 'pixels', kept)
chk = Image.new('RGBA', out.size, (74, 6, 8, 255)); chk.alpha_composite(out)
chk.convert('RGB').resize((w * 2, h * 2)).save('doodle-check.png')
