import re, io

HTML = '/downloads/bw-prep/index.html'
CSS  = '/downloads/bw-prep/style.css'
APP  = '/downloads/bw-prep/app.js'

html = open(HTML, encoding='utf-8').read()

# ---------- 1. pull the existing strip out into a separate, re-addable piece ----------
m = re.search(r'<nav class="branchbar".*?</nav>\n', html, re.S)
assert m, 'strip not found'
strip = m.group(0)
open('/downloads/bw-prep/strip.html', 'w', encoding='utf-8').write(
    '<!-- Moving branch strip. Self-contained: insert immediately after <body> to add it back,\n'
    '     remove this block to drop it. Its CSS is the .branchbar block in style.css. -->\n' + strip)
html = html.replace(strip, '', 1)

# ---------- 2. new banner header ----------
old_header_start = html.index('<header class="top">')
old_hero_end = html.index('</section>', html.index('<section class="hero">')) + len('</section>')

BURGER = '''<svg class="bw-doodle" viewBox="0 0 120 120" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
        <path d="M6 62c2-22 16-34 33-36 12-1.4 24 1.5 33 8 7 5.3 11 12.6 12 21"/>
        <path d="M6 62c14 4.6 30 6.4 47 5.6 12-.6 23-3 33-7.2"/>
        <ellipse cx="30" cy="40" rx="2.6" ry="1.7" transform="rotate(-18 30 40)"/>
        <ellipse cx="47" cy="34" rx="2.8" ry="1.8" transform="rotate(-8 47 34)"/>
        <ellipse cx="64" cy="36" rx="2.8" ry="1.8" transform="rotate(8 64 36)"/>
        <ellipse cx="80" cy="42" rx="2.6" ry="1.7" transform="rotate(16 80 42)"/>
        <ellipse cx="56" cy="47" rx="2.6" ry="1.7"/>
        <path d="M6 68c9 3 19 4.4 30 4.2 8-.2 15-1.6 22-4.2"/>
        <path d="M8 76c11 3.4 22 4.8 33 4.2 10-.6 19-3 26-7"/>
        <path d="M10 84c12 2.6 24 3.2 35 1.8 9-1.2 17-3.8 23-7.8"/>
        <path d="M12 92c13 2.4 26 2.6 37 1 8-1.2 15-3.4 21-6.6"/>
        <path d="M14 100c14 2 28 1.6 39-.8 8-1.8 14-4.4 19-7.6"/>
      </svg>'''

BANNER = '''<div class="bw-banner" id="top">
      ''' + BURGER + '''
      <div class="bw-row">
        <a class="bw-brand" href="#top"><img data-logo="sm" alt="Black Wins" width="46" height="46"><span>Black Wins</span></a>
        <button type="button" class="bw-contact" id="contactBtn" aria-expanded="false" aria-controls="branchPanel">
          <svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11 11 0 0 0 3.6.6 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.6 3.6a1 1 0 0 1-.25 1z"/></svg>
          <span>اتصل بنا</span>
          <svg class="bw-chev" viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9.5l6 6 6-6"/></svg>
        </button>
      </div>
      <svg class="bw-wave" viewBox="0 0 390 108" preserveAspectRatio="none" aria-hidden="true">
        <defs>
          <linearGradient id="bwGold" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0" stop-color="#8a5a1e"/>
            <stop offset=".28" stop-color="#d8a559"/>
            <stop offset=".55" stop-color="#f4d7a0"/>
            <stop offset=".78" stop-color="#d9a251"/>
            <stop offset="1" stop-color="#8f5c1c"/>
          </linearGradient>
          <linearGradient id="bwGold2" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0" stop-color="#c98f3e" stop-opacity="0"/>
            <stop offset=".35" stop-color="#e8bd77"/>
            <stop offset=".7" stop-color="#f7dda9"/>
            <stop offset="1" stop-color="#a9701f"/>
          </linearGradient>
        </defs>
        <path class="bw-ribbon2" fill="url(#bwGold2)" d="M226 79.5c26-3.4 54-5.6 84-6.2 30-.6 56 .2 80 2.2v9.4c-24-2.4-50-3.4-79-2.8-30 .6-59 2.8-85 6.2z"/>
        <path class="bw-gold" fill="url(#bwGold)" d="M0 85.4c10 0 20-1.6 30-5.4 22-8.4 45-12.6 70-12.6 26 0 50 3.2 72 9.6 22 6.4 45 9.6 69 9.6 25 0 48-3.2 69-9.6 22-6.4 45-9.6 80-9.6v6.6c-33 0-55 3-76 9.2-22 6.4-46 9.8-73 9.8s-51-3.4-73-9.8c-21-6.2-43-9.2-68-9.2-24 0-46 4-67 12.2C22 92.4 11 94 0 94z"/>
        <path class="bw-cream" fill="var(--bg)" d="M0 94.4c11 0 22-1.6 33-5.6 21-8.2 43-12.4 67-12.4 25 0 47 3.2 68 9.4 22 6.4 46 9.8 73 9.8s51-3.4 73-9.8c21-6.2 43-9.2 76-9.2v24H0z"/>
      </svg>
      <div class="bw-panel" id="branchPanel" hidden>
        <div class="hb"><b>فرع كفر علام</b><small>الطريق الرئيسي</small>
          <div class="calls"><a href="tel:01004134380"><svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11 11 0 0 0 3.6.6 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.6 3.6a1 1 0 0 1-.25 1z"/></svg>اتصل <span>01004134380</span></a><a href="tel:01006737882"><svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11 11 0 0 0 3.6.6 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.6 3.6a1 1 0 0 1-.25 1z"/></svg>اتصل <span>01006737882</span></a></div></div>
        <div class="hb"><b>فرع الكردي</b><small>بجوار ملعب العلاج الشامل</small>
          <div class="calls"><a href="tel:01041411027"><svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11 11 0 0 0 3.6.6 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.6 3.6a1 1 0 0 1-.25 1z"/></svg>اتصل <span>01041411027</span></a><a href="tel:01041411029"><svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11 11 0 0 0 3.6.6 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.6 3.6a1 1 0 0 1-.25 1z"/></svg>اتصل <span>01041411029</span></a></div></div>
      </div>
    </div>

    <header class="top">
      <div class="top-actions">
        <button id="themeBtn" class="icon-btn" aria-label="تغيير الثيم"><svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>
        <button id="cartBtn" class="icon-btn" aria-label="السلة"><svg viewBox="0 0 24 24" width="21" height="21" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/><path d="M2 3h3l2.7 12.4a2 2 0 0 0 2 1.6h7.7a2 2 0 0 0 2-1.5L21 8H6"/></svg><b id="cartBadge" class="badge" hidden>0</b></button>
      </div>
    </header>

    <section class="hero">
      <h1 class="bw-title"><i aria-hidden="true"></i><span>طعم أصيل... تجربة مختلفة</span><i aria-hidden="true"></i></h1>
      <a class="bw-cta" href="#grill-chicken" id="heroMenu">
        <svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="5.2" r="1.5" fill="currentColor" stroke="none"/><path d="M5.2 16.5a6.8 6.8 0 0 1 13.6 0"/><path d="M3.2 16.5h17.6"/><path d="M2.4 19.4h19.2"/></svg>
        <span>شوف المنيو</span>
      </a>
      <ul class="perks"><li>الطلب على واتساب</li><li>فرعين لخدمتك</li><li>توصيل أو استلام من الفرع</li></ul>
    </section>'''

html = html[:old_header_start] + BANNER + html[old_hero_end:]

# version bumps
html = html.replace('style.css?v=4', 'style.css?v=5')
html = html.replace('app.js?v=3', 'app.js?v=4')

open(HTML, 'w', encoding='utf-8').write(html)
print('index.html rewritten; strip saved separately')

# ---------- 3. app.js: guard the share button that the new hero drops ----------
app = open(APP, encoding='utf-8').read()
old = "$('#shareBtn').onclick=()=>{m.hidden=false};"
if old in app:
    app = app.replace(old, "const sb=$('#shareBtn'); if(sb) sb.onclick=()=>{m.hidden=false};", 1)
    open(APP, 'w', encoding='utf-8').write(app)
    print('app.js guarded #shareBtn')
else:
    print('WARN: shareBtn binding not found')
