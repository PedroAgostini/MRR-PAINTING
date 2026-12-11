"""Local dev server that mimics the .htaccess clean URLs: /page -> page.html, missing -> 404.html (status 404)."""
import http.server, os, sys
ROOT = sys.argv[1]; PORT = int(sys.argv[2])
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def send_head(self):
        path = self.path.split('?', 1)[0].split('#', 1)[0]
        fs = os.path.join(ROOT, path.lstrip('/'))
        if path != '/' and not os.path.exists(fs) and os.path.exists(fs + '.html'):
            self.path = path + '.html'
        elif path != '/' and not os.path.exists(fs):
            self.send_response(404); self.send_header('Content-Type', 'text/html; charset=utf-8'); self.end_headers()
            return open(os.path.join(ROOT, '404.html'), 'rb')
        return super().send_head()
http.server.ThreadingHTTPServer(('127.0.0.1', PORT), H).serve_forever()
