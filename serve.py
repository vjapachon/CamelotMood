#!/usr/bin/env python3
"""Mini serveur local pour CamelotMood (optionnel).

Sert index.html et fait proxy de /rest/*, /auth/* et /api/* vers Navidrome : plus de problème CORS,
et l'appli peut rester sur un autre navigateur/appareil du réseau.

Usage :   python serve.py http://192.168.1.10:4533  [--port 8080] [--host 127.0.0.1]
Puis ouvre http://localhost:8080  (laisse l'URL Navidrome vide dans les Réglages).
"""
import argparse, http.client, os, sys, urllib.parse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

HOP = {'connection', 'keep-alive', 'proxy-authenticate', 'proxy-authorization', 'te',
       'trailers', 'transfer-encoding', 'upgrade', 'content-encoding'}


class Handler(SimpleHTTPRequestHandler):
    upstream = None

    def log_message(self, fmt, *args):
        sys.stderr.write('[%s] %s\n' % (self.log_date_time_string(), fmt % args))

    def is_api(self):
        return self.path.startswith(('/rest/', '/auth/', '/api/'))

    def do_GET(self):
        self.proxy() if self.is_api() else super().do_GET()

    def do_HEAD(self):
        self.proxy() if self.is_api() else super().do_HEAD()

    def do_POST(self):
        if self.is_api():
            self.proxy()
        else:
            self.send_error(405)

    def proxy(self):
        up = self.upstream
        cls = http.client.HTTPSConnection if up.scheme == 'https' else http.client.HTTPConnection
        body = None
        n = int(self.headers.get('Content-Length') or 0)
        if n:
            body = self.rfile.read(n)
        headers = {k: v for k, v in self.headers.items()
                   if k.lower() in ('range', 'if-range', 'content-type', 'accept', 'if-none-match', 'x-nd-authorization', 'authorization')}
        try:
            conn = cls(up.netloc, timeout=60)
            conn.request(self.command, up.path.rstrip('/') + self.path, body, headers)
            r = conn.getresponse()
        except Exception as e:
            self.send_error(502, 'Navidrome injoignable : %s' % e)
            return
        self.send_response(r.status)
        has_len = False
        for k, v in r.getheaders():
            if k.lower() in HOP:
                continue
            if k.lower() == 'content-length':
                has_len = True
            self.send_header(k, v)
        if not has_len:
            self.send_header('Connection', 'close')
            self.close_connection = True
        self.end_headers()
        if self.command == 'HEAD':
            conn.close()
            return
        try:
            while True:
                chunk = r.read(65536)
                if not chunk:
                    break
                self.wfile.write(chunk)
        except (BrokenPipeError, ConnectionResetError):
            pass
        finally:
            conn.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('navidrome', help='URL de Navidrome, ex. http://192.168.1.10:4533')
    ap.add_argument('--port', type=int, default=8080)
    ap.add_argument('--host', default='127.0.0.1', help='0.0.0.0 pour ouvrir au réseau local')
    a = ap.parse_args()
    Handler.upstream = urllib.parse.urlsplit(a.navidrome)
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    srv = ThreadingHTTPServer((a.host, a.port), Handler)
    print('CamelotMood : http://%s:%d   (proxy /rest -> %s)   Ctrl+C pour arrêter'
          % ('localhost' if a.host in ('127.0.0.1', '0.0.0.0') else a.host, a.port, a.navidrome))
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
