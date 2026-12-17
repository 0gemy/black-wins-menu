import re

HTML = '/downloads/bw-prep/index.html'
CSS = '/downloads/bw-prep/style.css'

html = open(HTML, encoding='utf-8').read()

# the hidden duplicate must not be reachable by keyboard
start = html.find('<div class="bb-copy" aria-hidden="true">')
end = html.find('</div>', start)
assert start > 0
chunk = html[start:end]
fixed = chunk.replace('<a class="bb-item" href=', '<a class="bb-item" tabindex="-1" href=')
html = html[:start] + fixed + html[end:]
open(HTML, 'w', encoding='utf-8').write(html)

css = open(CSS, encoding='utf-8').read()
old = '.bb-vp{flex:1;min-width:0;overflow:hidden}'
new = ('.bb-vp{flex:1;min-width:0;overflow:hidden;'
       '-webkit-mask-image:linear-gradient(90deg,transparent,#000 14px,#000 calc(100% - 14px),transparent);'
       'mask-image:linear-gradient(90deg,transparent,#000 14px,#000 calc(100% - 14px),transparent)}')
assert old in css
css = css.replace(old, new, 1)
open(CSS, 'w', encoding='utf-8').write(css)
print('ok', fixed.count('tabindex'))
