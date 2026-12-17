import http.server, socketserver, subprocess, threading, functools
ROOT='/downloads/bw-prep'; PORT=8831
socketserver.ThreadingTCPServer.allow_reuse_address=True
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
httpd=socketserver.ThreadingTCPServer(('127.0.0.1',PORT),functools.partial(Q,directory=ROOT))
httpd.daemon_threads=True
threading.Thread(target=httpd.serve_forever,daemon=True).start()
idx=open(ROOT+'/index.html',encoding='utf-8').read()
fi=idx.replace('</head>','<style>#preloader{display:none!important}.card{opacity:1!important;transform:none!important}</style></head>',1)
open(ROOT+'/frame-index.html','w',encoding='utf-8').write(fi)
def shot(url,out,W,H,budget=15000):
    r=subprocess.run(['google-chrome','--headless','--disable-gpu','--hide-scrollbars',
      f'--virtual-time-budget={budget}','--force-device-scale-factor=2',
      f'--window-size={W},{H}',f'--screenshot={out}',url],capture_output=True,text=True)
    print(out,[l for l in (r.stdout+r.stderr).splitlines() if 'bytes written' in l][-1:])
shot(f'http://127.0.0.1:{PORT}/frames.html','/downloads/bw-prep/top390.png',390,900)
httpd.shutdown()
