import json, secrets, sqlite3, threading, webbrowser
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from lab import ROOT,run

base=ROOT/'runs'
token=secrets.token_urlsafe()
lock=threading.Lock()

def latest():
    return max(base.glob('*-*/manifest.json'),key=lambda f:f.stat().st_mtime_ns,default=None)

def status():
    f=latest()
    if not f:
        return {'mode':'DEMO','rows':[],'done':True}
    folder=f.parent
    data=json.loads(f.read_text())
    rows=[]
    if (folder/'audit.sqlite').exists():
        db=sqlite3.connect(folder/'audit.sqlite')
        try:
            for item, in db.execute('select payload from runs order by id'):
                rows.append(json.loads(item))
        except sqlite3.OperationalError:
            pass
        finally:
            db.close()
    return dict(mode=data['mode'],rows=rows,done=(folder/'DONE').exists(),name=folder.name)

class Handler(BaseHTTPRequestHandler):
    def send(self,data,mime='text/html'):
        self.send_response(200)
        self.send_header('Content-Type',mime+'; charset=utf-8')
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Frame-Options','DENY')
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        if self.headers.get('Host')!=host:
            return self.send_error(403)
        if self.path=='/':
            return self.send((ROOT/'index.html').read_text().replace('TOKEN_VALUE',token).encode())
        if self.path=='/state':
            return self.send(json.dumps(status()).encode(),'application/json')
        if self.path in ['/results.csv','/traces.jsonl','/SHA256SUMS'] and latest():
            f=latest().parent/self.path[1:]
            if f.exists():
                return self.send(f.read_bytes(),'application/octet-stream')
        self.send_error(404)
    def do_POST(self):
        if self.headers.get('Host')!=host or self.headers.get('X-Lab')!=token:
            return self.send_error(403)
        if self.path=='/stop' and latest():
            (latest().parent/'STOP').touch()
        elif self.path=='/demo' and status()['done'] and lock.acquire(False):
            def worker():
                try:
                    run(delay=.08)
                finally:
                    lock.release()
            threading.Thread(target=worker,daemon=True).start()
        else:
            return self.send_error(409)
        self.send(b'ok','text/plain')
    def log_message(self,*args):
        pass

if __name__=='__main__':
    server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
    host='127.0.0.1:'+str(server.server_port)
    print('http://'+host,flush=True)
    webbrowser.open('http://'+host)
    server.serve_forever()
