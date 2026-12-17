import re

c = open('style.css', encoding='utf-8').read()

# 1) drop the moving-strip CSS, keep the --bbh variable at 0
c = re.sub(r':root\{--bbh:40px\}\n.*?(?=/\* ===== 2026-12 header redesign)',
           ':root{--bbh:0px}\n\n', c, count=1, flags=re.S)

NEW = r'''/* ===== header v2: banner, wave and gold line traced from the reference screenshot ===== */
@font-face{font-family:'BW Display';src:url(fonts/ArchivoVar.woff2) format('woff2');
  font-weight:100 900;font-stretch:62% 125%;font-display:swap}
.bw-banner{position:relative;z-index:30;width:100%;aspect-ratio:1024/250;overflow:visible;border-radius:0;
  background:radial-gradient(118% 88% at 46% 100%,rgba(198,30,26,.52),rgba(198,30,26,0) 62%),
             linear-gradient(180deg,#3b0303 0%,#4e0505 30%,#680a0d 66%,#7a1014 100%)}
.bw-deco{position:absolute;top:0;left:0;width:100%;height:120%;z-index:1;pointer-events:none}
.bw-wave{position:absolute;inset:0;width:100%;height:100%;display:block;pointer-events:none}
.bw-doodle{position:absolute;top:calc(10 * var(--u));left:0;width:calc(252 * var(--u));height:auto;
  z-index:1;pointer-events:none}
.bw-row{position:absolute;top:0;left:0;right:0;z-index:2;display:flex;align-items:flex-start;
  justify-content:space-between;
  padding:calc(101 * var(--u)) calc(51 * var(--u)) 0 calc(117 * var(--u))}
.bw-brand{display:flex;align-items:center;gap:calc(26 * var(--u));text-decoration:none;
  direction:ltr;line-height:1}
.bw-brand img{border-radius:50%;width:calc(136 * var(--u));height:calc(136 * var(--u));
  box-shadow:0 calc(3 * var(--u)) calc(14 * var(--u)) rgba(0,0,0,.45)}
.bw-brand span{font-family:'BW Display',var(--font);font-weight:800;font-stretch:70%;
  font-size:calc(62 * var(--u));color:#fdf3e2;white-space:nowrap;letter-spacing:calc(.3 * var(--u))}
.bw-contact{display:inline-flex;align-items:center;justify-content:center;gap:calc(9 * var(--u));
  min-width:calc(238 * var(--u));height:calc(70 * var(--u));padding:0 calc(20 * var(--u));
  border-radius:999px;border:calc(2.4 * var(--u)) solid rgba(253,240,222,.92);
  background:rgba(38,0,0,.2);color:#fdf0dd;font:inherit;font-size:calc(34 * var(--u));font-weight:700;
  direction:ltr;cursor:pointer;transition:background .18s,border-color .18s}
.bw-contact svg{width:calc(34 * var(--u));height:calc(34 * var(--u));flex:0 0 auto}
.bw-contact .bw-chev{width:calc(27 * var(--u));height:calc(27 * var(--u));transition:transform .2s}
.bw-contact:active{background:rgba(38,0,0,.4)}
.bw-contact[aria-expanded="true"]{background:rgba(38,0,0,.44)}
.bw-contact[aria-expanded="true"] .bw-chev{transform:rotate(180deg)}
.bw-panel{position:absolute;z-index:45;top:calc(186 * var(--u));inset-inline-end:calc(117 * var(--u));
  width:min(252px,calc(100vw - 24px));max-height:calc(100vh - 110px);overflow:auto;
  background:var(--card);border:1px solid var(--line);border-radius:16px;padding:10px;
  box-shadow:0 16px 44px rgba(0,0,0,.3);display:flex;flex-direction:column;gap:8px}
.bw-panel[hidden]{display:none}
.bw-panel .hero-branches{flex-direction:column;margin-top:0;gap:6px}
.bw-panel .hb{background:var(--bg2);width:100%;padding:8px 12px}
.bw-panel .hero-branches .calls a{padding:7px 10px;font-size:13.5px}
'''
c = re.sub(r'\.bw-banner\{position:relative;z-index:30;min-height:100px.*?font-size:13\.5px\}\n',
           NEW, c, count=1, flags=re.S)

# 3) actions row pulled up onto the cream, like the reference
c = c.replace('.top{position:static;justify-content:flex-end;padding:9px 16px 0;background:none;',
              '.top{position:static;justify-content:flex-end;margin-top:calc(-26 * var(--u));padding:0 16px;background:none;')

# 4) the px-of-width unit + font
c = c.replace(":root{--r:16px;", ":root{--u:calc(1vw / 10.24);--r:16px;")

# 5) scroll padding no longer needs the strip height
c = c.replace('html{scroll-behavior:auto;scroll-padding-top:122px}',
              'html{scroll-behavior:auto;scroll-padding-top:70px}')

open('style.css', 'w', encoding='utf-8').write(c)
print('bb rules left:', c.count('.branchbar'), '| new banner:', 'aspect-ratio:1024/250' in c, '| u var:', '--u:calc(1vw' in c)
