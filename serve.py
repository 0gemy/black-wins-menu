import http.server, socketserver, subprocess, threading, functools, sys
ROOT='/downloads/bw-prep'; PORT=int(sys.argv[1]) if len(sys.argv)>1 else 8805
socketserver.ThreadingTCPServer.allow_reuse_address=True
h=functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
h=functools.partial(Q, directory=ROOT)
srv=socketserver.ThreadingTCPServer(('127.0.0.1',PORT),h); srv.daemon_threads=True
threading.Thread(target=srv.serve_forever,daemon=True).start()
cmd=sys.argv[2:]
cmd=[c.replace('PORT',str(PORT)) for c in cmd]
r=subprocess.run(cmd,capture_output=True,text=True)
out=(r.stdout or '')+(r.stderr or '')
keep=[l for l in out.splitlines() if 'bytes written' in l or 'ERROR' in l and 'dbus' not in l.lower()]
print('\n'.join(keep[:6]))
if len(sys.argv)>2 and '--dump-dom' in cmd:
    import re
    m=re.search(r'<title>(.*?)</title>', out, re.S)
    print('TITLE:', m.group(1)[:1200] if m else 'no title')
srv.shutdown()
