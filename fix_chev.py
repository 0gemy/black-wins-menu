HTML = '/downloads/bw-prep/index.html'
html = open(HTML, encoding='utf-8').read()

# the text glyph » mirrors under RTL, so use a drawn chevron instead
old = '<span class="bb-chev" aria-hidden="true">&#187;</span>'
new = ('<span class="bb-chev" aria-hidden="true">'
       '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" '
       'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
       '<path d="M5 6l6 6-6 6"/><path d="M13 6l6 6-6 6"/></svg></span>')
assert old in html
html = html.replace(old, new, 1)
open(HTML, 'w', encoding='utf-8').write(html)

# scratch copy that scrolls, only for checking the sticky stack
test = html.replace('</body>',
                    '<script>window.addEventListener("load",function(){setTimeout(function(){window.scrollTo(0,760)},400)});</script></body>', 1)
open('/downloads/bw-prep/_scrolltest.html', 'w', encoding='utf-8').write(test)
print('ok')
