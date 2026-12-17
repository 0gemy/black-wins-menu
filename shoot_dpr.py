import http.server, socketserver, subprocess, threading, functools, sys
ROOT='/downloads/bw-prep'; PORT=8834
socketserver.ThreadingTCPServer.allow_reuse_address=True
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
httpd=socketserver.ThreadingTCPServer(('127.0.0.1',PORT),functools.partial(Q,directory=ROOT))
httpd.daemon_threads=True
threading.Thread(target=httpd.serve_forever,daemon=True).start()
idx=open(ROOT+'/index.html',encoding='utf-8').read()
fi=idx.replace('</head>','<style>#preloader{display:none!important}.card{opacity:1!important;transform:none!important}</style></head>',1)
open(ROOT+'/frame-index.html','w',encoding='utf-8').write(fi)
dpr=sys.argv[1]; out=sys.argv[2]
r=subprocess.run(['google-chrome','--headless','--disable-gpu','--hide-scrollbars',
  '--virtual-time-budget=15000',f'--force-device-scale-factor={dpr}',
  '--window-size=390,900',f'--screenshot={out}',f'http://127.0.0.1:{PORT}/frames.html'],capture_output=True,text=True)
print(out,[l for l in (r.stdout+r.stderr).splitlines() if 'bytes written' in l][-1:])
httpd.shutdown()
