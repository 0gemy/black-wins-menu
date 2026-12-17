import http.server
import socketserver
import subprocess
import threading
import functools
import os

ROOT = '/downloads/bw-prep'
PORT = 8765

handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
httpd = socketserver.ThreadingTCPServer(('127.0.0.1', PORT), handler)
httpd.daemon_threads = True
threading.Thread(target=httpd.serve_forever, daemon=True).start()

def shot(page, out, h=880, budget=9000):
    cmd = ['google-chrome', '--headless', '--disable-gpu', '--hide-scrollbars',
           f'--virtual-time-budget={budget}', f'--window-size=390,{h}',
           '--force-device-scale-factor=2', f'--screenshot={out}',
           f'http://127.0.0.1:{PORT}/{page}']
    r = subprocess.run(cmd, capture_output=True, text=True)
    line = [l for l in r.stdout.splitlines() if 'bytes written' in l]
    print(page, '->', out, line[-1] if line else 'no output')

shot('index.html', '/downloads/bw-prep/shot-top.png')
shot('scrolltest.html', '/downloads/bw-prep/shot-scrolled.png')
httpd.shutdown()
print('done')
