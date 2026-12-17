import http.server, socketserver, subprocess, threading, functools

ROOT = '/downloads/bw-prep'
PORT = 8791
socketserver.ThreadingTCPServer.allow_reuse_address = True
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
httpd = socketserver.ThreadingTCPServer(('127.0.0.1', PORT), handler)
httpd.daemon_threads = True
threading.Thread(target=httpd.serve_forever, daemon=True).start()

def shot(page, out, h=880):
    cmd = ['google-chrome', '--headless', '--disable-gpu', '--hide-scrollbars',
           '--virtual-time-budget=9000', f'--window-size=390,{h}',
           '--force-device-scale-factor=2', f'--screenshot={out}',
           f'http://127.0.0.1:{PORT}/{page}']
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(page, [l for l in r.stdout.splitlines() if 'bytes written' in l][-1:])

shot('index.html', '/downloads/bw-prep/shot-top.png', 900)
shot('stuck.html', '/downloads/bw-prep/shot-stuck.png')
httpd.shutdown()
