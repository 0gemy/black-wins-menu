import http.server, socketserver, subprocess, threading, functools, sys
ROOT='/downloads/bw-prep'; PORT=8821
socketserver.ThreadingTCPServer.allow_reuse_address=True
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
httpd=socketserver.ThreadingTCPServer(('127.0.0.1',PORT),functools.partial(Q,directory=ROOT))
httpd.daemon_threads=True
threading.Thread(target=httpd.serve_forever,daemon=True).start()

idx=open(ROOT+'/index.html',encoding='utf-8').read()
inj='<style>#preloader{display:none!important}</style>'
fi=idx.replace('</head>', inj+'</head>',1)
open(ROOT+'/frame-index.html','w',encoding='utf-8').write(fi)
click='<script>setTimeout(function(){var t=document.querySelector(".card .thumb");if(t)t.click();},30);</script>'
open(ROOT+'/frame-lb.html','w',encoding='utf-8').write(fi.replace('</body>',click+'</body>',1))

def shot(url,out,W,H,budget=20000):
    r=subprocess.run(['google-chrome','--headless','--disable-gpu','--hide-scrollbars',
      f'--virtual-time-budget={budget}','--force-device-scale-factor=2',
      f'--window-size={W},{H}',f'--screenshot={out}',url],capture_output=True,text=True)
    print(out,[l for l in (r.stdout+r.stderr).splitlines() if 'bytes written' in l][-1:])

B=f'http://127.0.0.1:{PORT}'
shot(f'{B}/frames-test.html?w=390&h=1250&long=1','/downloads/bw-prep/m390.png',390,1250)
shot(f'{B}/frames-test.html?w=320&h=1250&long=1','/downloads/bw-prep/m320.png',320,1250)
shot(f'{B}/frame-lb.html','/downloads/bw-prep/mlb.png',390,844)
shot(f'{B}/frames-test.html?w=900&h=1000&long=1','/downloads/bw-prep/m900.png',900,1000)
httpd.shutdown()
