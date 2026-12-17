HTML = '/downloads/bw-prep/index.html'
html = open(HTML, encoding='utf-8').read()
spacer = '<div style="height:2400px"></div>'
inject = ('<script>window.addEventListener("load",function(){'
          'var d=document.createElement("div");d.style.height="2400px";'
          'document.body.appendChild(d);'
          'setTimeout(function(){window.scrollTo(0,700)},300);});</script>')
open('/downloads/bw-prep/scrolltest.html', 'w', encoding='utf-8').write(
    html.replace('</body>', inject + '</body>', 1))
print('ok')
