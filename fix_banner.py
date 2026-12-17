import re

HTML = '/downloads/bw-prep/index.html'
h = open(HTML, encoding='utf-8').read()

start = h.index('<div class="bw-banner"')
end = h.index('<header class="top">')
old = h[start:end]

# keep the panel block (branch list) exactly as it is
pm = re.search(r'<div class="bw-panel".*?\n      </div>\n', old, re.S)
panel = pm.group(0) if pm else ''

Doodle = '''<svg class="bw-doodle" viewBox="0 0 110 110" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M8 52c1-9 5-17 12-23 8-7 19-10 30-9 12 1 22 6 28 14 4 5 6 11 7 18"/>
          <path d="M8 52c16 4 33 6 50 5 16-1 30-4 42-9"/>
          <ellipse cx="27" cy="34" rx="3" ry="2" transform="rotate(-20 27 34)"/>
          <ellipse cx="44" cy="27" rx="3.2" ry="2.1" transform="rotate(-6 44 27)"/>
          <ellipse cx="61" cy="30" rx="3.2" ry="2.1" transform="rotate(10 61 30)"/>
          <ellipse cx="77" cy="37" rx="3" ry="2" transform="rotate(22 77 37)"/>
          <ellipse cx="52" cy="41" rx="3" ry="2"/>
          <path d="M7 60c6 4 13 6 20 6.4 5 .3 10-.2 15-1.4"/>
          <path d="M9 69c13 4.6 27 5.6 40 3.2 9-1.7 17-5 24-9.6"/>
          <path d="M11 78c14 3.4 28 3.6 41 .8 9-2 17-5.6 23-10.4"/>
          <path d="M14 87c15 2.6 30 2 44-1.6 8-2.2 15-5.4 21-9.6"/>
          <path d="M17 96c17 2 34 .4 48-4.6 6-2.2 11-4.8 15-7.8"/>
        </svg>'''

Wave = '''<svg class="bw-wave" viewBox="0 0 390 104" preserveAspectRatio="none" aria-hidden="true">
          <defs>
            <linearGradient id="bwGold" x1="0" y1="0" x2="1" y2="0">
              <stop offset="0" stop-color="#7d4f18"/>
              <stop offset=".18" stop-color="#c08f45"/>
              <stop offset=".42" stop-color="#f2d59c"/>
              <stop offset=".62" stop-color="#e5bd7c"/>
              <stop offset=".82" stop-color="#b07a2c"/>
              <stop offset="1" stop-color="#6f4514"/>
            </linearGradient>
            <linearGradient id="bwCream" x1="0" y1="0" x2="1" y2="0">
              <stop offset="0" stop-color="#fdf4e6"/>
              <stop offset="1" stop-color="#fdf1df"/>
            </linearGradient>
          </defs>
          <path fill="url(#bwCream)" d="M196 78.5c30-2.6 62-3.4 94-2.2 36 1.3 66 4.4 100 8.2v12c-32-4-62-6.6-97-7.4-33-.8-65 .6-97 3.4z"/>
          <path fill="url(#bwGold)" d="M196 76.5c30-2.6 62-3.4 94-2.2 36 1.3 66 4.4 100 8.2l-.4 2.4c-32-4-61.6-6.6-96.6-7.4-33-.8-65 .6-97 3.4z"/>
          <path fill="url(#bwGold)" d="M0 86.6c14-1.2 28-4.4 42-9.2 20-7.2 41-11 63-11 24 0 45 3 65 8.6 12 3.4 24 5.8 36 7.2l.4 7.8c-13-1.4-26-3.9-39-7.5-19-5.2-39-7.8-61-7.8-21 0-41 3.6-60 10.6-14 5-28 8.2-46 9.4z"/>
          <path fill="var(--bg)" d="M0 94.6c18-1.2 32-4.4 46-9.4 19-7 39-10.6 60-10.6 22 0 42 2.6 61 7.8 13 3.6 26 6.1 39 7.5 26 2.8 50 2.4 74-.6 4-.4 7-1 10-1.5v18H0z"/>
        </svg>'''

NEW = f'''<div class="bw-banner" id="top">
      <div class="bw-deco" aria-hidden="true">
        {Doodle}
        {Wave}
      </div>
      <div class="bw-row">
        <a class="bw-brand" href="#top"><img data-logo="sm" alt="Black Wins" width="46" height="46"><span>Black Wins</span></a>
        <button type="button" class="bw-contact" id="contactBtn" aria-expanded="false" aria-controls="branchPanel">
          <svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11 11 0 0 0 3.6.6 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.6 3.6a1 1 0 0 1-.25 1z"/></svg>
          <span>اتصل بنا</span>
          <svg class="bw-chev" viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9.5l6 6 6-6"/></svg>
        </button>
      </div>
      {panel}    </div>

    '''

h = h[:start] + NEW + h[end:]
open(HTML, 'w', encoding='utf-8').write(h)
print('banner rebuilt; panel kept:', bool(panel))
