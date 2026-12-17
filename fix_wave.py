import re

HTML = '/downloads/bw-prep/index.html'
h = open(HTML, encoding='utf-8').read()

NEW_WAVE = '''<svg class="bw-wave" viewBox="0 0 390 84" preserveAspectRatio="none" aria-hidden="true">
          <defs>
            <linearGradient id="bwGold" x1="0" y1="0" x2="1" y2="0">
              <stop offset="0" stop-color="#6d4312"/>
              <stop offset=".14" stop-color="#b8833c"/>
              <stop offset=".36" stop-color="#f3d79f"/>
              <stop offset=".58" stop-color="#e2b976"/>
              <stop offset=".78" stop-color="#c1903f"/>
              <stop offset="1" stop-color="#6b4110"/>
            </linearGradient>
            <linearGradient id="bwCream2" x1="0" y1="0" x2="1" y2="0">
              <stop offset="0" stop-color="#fdf5e8"/>
              <stop offset=".5" stop-color="#fff9ef"/>
              <stop offset="1" stop-color="#fbf0dd"/>
            </linearGradient>
          </defs>
          <path fill="url(#bwCream2)" d="M232 66C258 56 292 46 330 42c22-2.5 42-2.5 60-2L390 50c-18-.5-38-.5-60 2-36 4-70 10-98 14z"/>
          <path fill="url(#bwGold)" opacity=".55" d="M232 66C258 56 292 46 330 42c22-2.5 42-2.5 60-2l0 3.4c-18-.5-38-.4-60 2.2-36 4-70 10-98 14z"/>
          <path fill="url(#bwGold)" d="M0 55c20-4 30-7 50-9 30-3.5 60-2.5 90 .5 30 3 70 9.5 100 15 25 4.5 50 6.5 75 6.5 30 0 55-7 75-17l0 6c-20 10-45 17-75 17-25 0-50-2-75-6.5-30-5.5-70-12-100-15-30-3.5-60-4.5-90-1-20 2-30 5-50 9z"/>
          <path fill="var(--bg)" d="M0 58c20-4 30-7 50-9 30-3.5 60-2.5 90 .5 30 3 70 9.5 100 15 25 4.5 50 6.5 75 6.5 30 0 55-7 75-17v30H0z"/>
        </svg>'''

start = h.index('<svg class="bw-wave"')
end = h.index('</svg>', h.index('<path fill="var(--bg)"')) + len('</svg>')
h = h[:start] + NEW_WAVE + h[end:]

# redraw the doodle: clearer burger, fewer parallel arcs
NEW_DOODLE = '''<svg class="bw-doodle" viewBox="0 0 110 110" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M14 54C16 34 32 21 54 21s38 13 41 33"/>
          <path d="M14 54c14 5 28 7 41 7 14 0 27-2 40-7"/>
          <ellipse cx="34" cy="36" rx="3.1" ry="2" transform="rotate(-22 34 36)"/>
          <ellipse cx="52" cy="29" rx="3.3" ry="2.1" transform="rotate(-6 52 29)"/>
          <ellipse cx="70" cy="33" rx="3.2" ry="2.1" transform="rotate(12 70 33)"/>
          <ellipse cx="85" cy="42" rx="2.9" ry="1.9" transform="rotate(26 85 42)"/>
          <ellipse cx="60" cy="44" rx="3.1" ry="2"/>
          <path d="M10 63c7 5 14 3.5 21 7.5 7 4 14-2 21 2 7 4 14-2 21 1.5 6 3 11 1 16-1.5"/>
          <path d="M13 75c16 6 34 7 50 3.5 8-1.7 15-4.6 21-8.5"/>
          <path d="M15 84c17 4.5 35 4.5 51 .5 8-2 15-5 21-9"/>
          <path d="M18 93c18 3 36 1.5 52-4 6-2 11-4.5 15-7.5"/>
        </svg>'''
s2 = h.index('<svg class="bw-doodle"')
e2 = h.index('</svg>', s2) + len('</svg>')
h = h[:s2] + NEW_DOODLE + h[e2:]

# CTA cloche: bigger, bolder, flat maroon button
h = h.replace('<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.7"',
              '<svg viewBox="0 0 24 24" width="27" height="27" fill="none" stroke="currentColor" stroke-width="2.1"', 1)
open(HTML, 'w', encoding='utf-8').write(h)

c = open('/downloads/bw-prep/style.css', encoding='utf-8').read()
rep = [
 ('.bw-banner{position:relative;z-index:30;min-height:104px;padding:11px 16px 0;overflow:visible;',
  '.bw-banner{position:relative;z-index:30;min-height:84px;padding:8px 16px 0;overflow:visible;'),
 ('.bw-wave{position:absolute;inset:auto 0 0 0;width:100%;height:104px;',
  '.bw-wave{position:absolute;inset:auto 0 0 0;width:100%;height:84px;'),
 ('.bw-brand img{border-radius:50%;box-shadow:0 2px 12px rgba(0,0,0,.45)}',
  '.bw-brand img{border-radius:50%;width:48px;height:48px;box-shadow:0 2px 12px rgba(0,0,0,.45)}'),
 ('.bw-contact{display:inline-flex;align-items:center;gap:7px;height:33px;padding:0 12px;',
  '.bw-contact{display:inline-flex;align-items:center;gap:7px;height:32px;padding:0 12px;'),
 ('background:linear-gradient(180deg,#a9161d 0%,#8c0f16 100%);\n  box-shadow:0 7px 20px rgba(120,10,20,.26);border:0}',
  'background:#9c151c;\n  box-shadow:0 6px 16px rgba(120,10,20,.22);border:0}'),
 ('.hero .bw-title{display:flex;align-items:center;gap:11px;font-size:17.5px;font-weight:700;',
  '.hero .bw-title{display:flex;align-items:center;gap:10px;font-size:16.5px;font-weight:700;'),
]
for a,b in rep:
    if a not in c: print('MISS:', a[:70])
    c = c.replace(a,b,1)
open('/downloads/bw-prep/style.css','w',encoding='utf-8').write(c)
print('wave + doodle + sizes updated')
