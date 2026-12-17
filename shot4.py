import http.server, socketserver, subprocess, threading, functools, sys
ROOT='/downloads/bw-prep'; PORT=8801
socketserver.ThreadingTCPServer.allow_reuse_address=True
h=functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
srv=socketserver.ThreadingTCPServer(('127.0.0.1',PORT),h); srv.daemon_threads=True
threading.Thread(target=srv.serve_forever,daemon=True).start()
def shot(page,out,w=390,hgt=1400):
    subprocess.run(['google-chrome','--headless','--disable-gpu','--hide-scrollbars',
      '--virtual-time-budget=9000',f'--window-size={w},{hgt}','--force-device-scale-factor=2',
      f'--screenshot={out}',f'http://127.0.0.1:{PORT}/{page}'],capture_output=True,text=True)
    print('shot',out)
shot('index.html','/downloads/bw-prep/v2-top.png',390,1000)
srv.shutdown()
