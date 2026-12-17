import io, re

HTML = '/downloads/bw-prep/index.html'
CSS = '/downloads/bw-prep/style.css'

html = open(HTML, encoding='utf-8').read()

PHONE = ('<svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor" aria-hidden="true">'
         '<path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11 11 0 0 0 3.6.6 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.6 3.6a1 1 0 0 1-.25 1z"/>'
         '</svg>')

NUMBERS = [
    ('فرع كفر علام', '01004134380'),
    ('فرع الكردي', '01041411027'),
    ('فرع كفر علام', '01006737882'),
    ('فرع الكردي', '01041411029'),
]

def items(hidden=False):
    out = []
    for i, (name, num) in enumerate(NUMBERS):
        if i:
            out.append('<i class="bb-sep" aria-hidden="true">|</i>')
        out.append(f'<a class="bb-item" href="tel:{num}">{name}: <span>{num}</span></a>')
    body = ''.join(out)
    if hidden:
        return f'<div class="bb-copy" aria-hidden="true">{body}</div>'
    return f'<div class="bb-copy">{body}</div>'

bar = f'''
<nav class="branchbar" id="branchbar" aria-label="أرقام الفروع">
  <span class="bb-chev" aria-hidden="true">&#187;</span>
  <div class="bb-vp">
    <div class="bb-track" id="bbTrack">{items()}{items(hidden=True)}</div>
  </div>
  <span class="bb-ico" aria-hidden="true">{PHONE}</span>
</nav>
'''

# 1. bar as the first thing on the page
assert '<body>\n<div id="preloader"' in html
html = html.replace('<body>\n<div id="preloader"', '<body>' + bar + '<div id="preloader"', 1)

# 2. the branches block leaves the hero
start = html.find('  <div class="hero-branches">')
end = html.find('</section>', start)
assert start > 0 and end > start
html = html[:start] + html[end:]

# 3. cache-bust the stylesheet
html = html.replace('href="style.css?v=3"', 'href="style.css?v=4"', 1)

# 4. pause while a finger is down
js = '''
<script>
(function(){
  var bar=document.getElementById('branchbar'), tr=document.getElementById('bbTrack');
  if(!bar||!tr) return;
  var t=null;
  function pause(){ if(t){clearTimeout(t);t=null;} tr.classList.add('paused'); }
  function resume(){ if(t) clearTimeout(t); t=setTimeout(function(){ tr.classList.remove('paused'); t=null; },900); }
  bar.addEventListener('pointerdown',pause);
  ['pointerup','pointercancel','pointerleave'].forEach(function(e){ bar.addEventListener(e,resume); });
  bar.addEventListener('touchstart',pause,{passive:true});
  ['touchend','touchcancel'].forEach(function(e){ bar.addEventListener(e,resume,{passive:true}); });
  bar.addEventListener('mouseenter',pause);
  bar.addEventListener('mouseleave',resume);
  bar.addEventListener('focusin',pause);
  bar.addEventListener('focusout',resume);
})();
</script>
'''
html = html.replace('</body>', js + '</body>', 1)
open(HTML, 'w', encoding='utf-8').write(html)

css = open(CSS, encoding='utf-8').read()
css = css.replace('.top{position:sticky;top:0;', '.top{position:sticky;top:var(--bbh);', 1)
css = css.replace('#catnav{position:sticky;top:63px;', '#catnav{position:sticky;top:calc(var(--bbh) + 63px);', 1)
css = css.replace('#toast{position:fixed;top:76px;', '#toast{position:fixed;top:calc(var(--bbh) + 76px);', 1)

css += '''
/* ---- branch phone strip (top of page, above the header) ---- */
:root{--bbh:40px}
.branchbar{position:sticky;top:0;z-index:31;height:var(--bbh);display:flex;align-items:center;
  background:linear-gradient(90deg,#891014 0%,#9e1a1c 22%,#b03124 50%,#9e1a1c 78%,#891014 100%);
  color:#fff;border-bottom:1px solid rgba(0,0,0,.28);overflow:hidden;
  font-family:var(--font);-webkit-tap-highlight-color:transparent}
.branchbar .bb-chev{flex:none;padding:0 11px 0 9px;font-size:19px;font-weight:700;line-height:1;opacity:.9;letter-spacing:-1px}
.branchbar .bb-ico{flex:none;padding:0 4px 0 12px;opacity:.92;display:grid;place-items:center}
.bb-vp{flex:1;min-width:0;overflow:hidden}
.bb-track{display:flex;width:max-content;direction:ltr;animation:bbmove 32s linear infinite;will-change:transform}
.bb-track.paused{animation-play-state:paused}
.bb-copy{display:flex;align-items:center}
@keyframes bbmove{from{transform:translateX(0)}to{transform:translateX(-50%)}}
.bb-item{display:inline-flex;align-items:center;gap:5px;height:var(--bbh);padding:0 12px;color:#fff;text-decoration:none;
  font-size:13px;font-weight:700;white-space:nowrap;direction:rtl}
.bb-item span{direction:ltr;unicode-bidi:isolate;font-weight:900;letter-spacing:.3px}
.bb-item:active{background:rgba(0,0,0,.18)}
.bb-sep{display:inline-flex;align-items:center;height:var(--bbh);font-style:normal;font-size:12px;color:rgba(255,255,255,.5)}
@media(prefers-reduced-motion:reduce){
  .bb-track{animation:none}
  .bb-vp{overflow-x:auto;scrollbar-width:none}
  .bb-vp::-webkit-scrollbar{display:none}
}
'''
open(CSS, 'w', encoding='utf-8').write(css)
print('patched')
