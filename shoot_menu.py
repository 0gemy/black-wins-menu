import http.server, socketserver, subprocess, threading, functools
ROOT='/downloads/bw-prep'; PORT=8811
socketserver.ThreadingTCPServer.allow_reuse_address=True
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
httpd=socketserver.ThreadingTCPServer(('127.0.0.1',PORT),functools.partial(Q,directory=ROOT))
httpd.daemon_threads=True
threading.Thread(target=httpd.serve_forever,daemon=True).start()
def shot(page,out,W,H):
    cmd=['google-chrome','--headless','--disable-gpu','--hide-scrollbars',
         '--virtual-time-budget=12000','--force-device-scale-factor=2',
         f'--window-size={W},{H}',f'--screenshot={out}',
         f'http://127.0.0.1:{PORT}/{page}']
    r=subprocess.run(cmd,capture_output=True,text=True)
    print(page,out,[l for l in (r.stdout+r.stderr).splitlines() if 'bytes written' in l][-1:])
shot('frames-test.html?w=390&h=1250&long=1','/downloads/bw-prep/m390.png',390,1250)
shot('frames-test.html?w=320&h=1250&long=1','/downloads/bw-prep/m320.png',320,1250)
shot('frames-test.html?w=390&h=844&lb=1','/downloads/bw-prep/mlb.png',390,844)
httpd.shutdown()
