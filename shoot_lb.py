import http.server, socketserver, subprocess, threading, functools
ROOT='/downloads/bw-prep'; PORT=8815
socketserver.ThreadingTCPServer.allow_reuse_address=True
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
httpd=socketserver.ThreadingTCPServer(('127.0.0.1',PORT),functools.partial(Q,directory=ROOT))
httpd.daemon_threads=True
threading.Thread(target=httpd.serve_forever,daemon=True).start()
def shot(url,out,W,H,budget=20000):
    r=subprocess.run(['google-chrome','--headless','--disable-gpu','--hide-scrollbars',
      f'--virtual-time-budget={budget}','--force-device-scale-factor=2',
      f'--window-size={W},{H}',f'--screenshot={out}',url],capture_output=True,text=True)
    print(out,[l for l in (r.stdout+r.stderr).splitlines() if 'bytes written' in l][-1:])
shot(f'http://127.0.0.1:{PORT}/frame-lb.html','/downloads/bw-prep/mlb.png',390,844)
shot(f'http://127.0.0.1:{PORT}/frame-lb.html','/downloads/bw-prep/mlb320.png',320,700)
httpd.shutdown()
