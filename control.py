import http.server, socketserver, subprocess, threading, functools, os, shutil

# control: the live page, untouched, with the same scroll injection
SRC = '/downloads/bw-prep'
CTL = '/tmp/bwctl'
os.makedirs(CTL, exist_ok=True)
for f in ['index.html', 'style.css', 'app.js', 'data.js', 'bwapi.js', 'logo.js', 'admin.css']:
    p = os.path.join(SRC, f)
    if os.path.exists(p):
        shutil.copy(p, CTL)

# strip my change back to the live version for the control
live = subprocess.run(['git', '-C', SRC, 'show', 'HEAD:index.html'],
                      capture_output=True, text=True).stdout
live = live.replace('style.css?v=3', 'style.css?v=4')
inject = ('<script>window.addEventListener("load",function(){'
          'var d=document.createElement("div");d.style.height="2400px";'
          'document.body.appendChild(d);'
          'setTimeout(function(){window.scrollTo(0,700)},300);});</script>')
open(os.path.join(CTL, 'ctl.html'), 'w', encoding='utf-8').write(live.replace('</body>', inject + '</body>', 1))

handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=CTL)
httpd = socketserver.ThreadingTCPServer(('127.0.0.1', 8766), handler)
httpd.daemon_threads = True
threading.Thread(target=httpd.serve_forever, daemon=True).start()

cmd = ['google-chrome', '--headless', '--disable-gpu', '--hide-scrollbars',
       '--virtual-time-budget=9000', '--window-size=390,880',
       '--force-device-scale-factor=2', '--screenshot=/downloads/bw-prep/ctl-scrolled.png',
       'http://127.0.0.1:8766/ctl.html']
r = subprocess.run(cmd, capture_output=True, text=True)
print([l for l in r.stdout.splitlines() if 'bytes written' in l][-1:])
httpd.shutdown()
