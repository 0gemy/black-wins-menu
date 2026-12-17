import os

SRC = '/downloads/bw-prep/index.html'
html = open(SRC, encoding='utf-8').read()
# shift the page up by 700px: sticky elements clamp to their top offsets, which is
# exactly the pinned state a real scroll produces, without relying on scrollTo repaint
html = html.replace('</head>', '<style>body{margin-top:-700px}</style></head>', 1)
open('/downloads/bw-prep/stuck.html', 'w', encoding='utf-8').write(html)
print('ok')
