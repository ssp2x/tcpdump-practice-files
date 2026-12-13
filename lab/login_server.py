#!/usr/bin/env python3
"""Tiny lab login server for the TCPdump hook (loopback only).
Accepts POST /login and answers 200. The password is never logged or
stored here — it only exists in the captured packets on the wire.
Run from /tmp/tcplab:  python3 login_server.py &
"""
import http.server


class H(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        ln = int(self.headers.get("Content-Length", 0))
        self.rfile.read(ln)  # discard body; never log it
        body = b"<html><body><h1>Login received</h1></body></html>"
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


http.server.HTTPServer(("127.0.0.1", 8000), H).serve_forever()
