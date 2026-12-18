"""Local-only HTTP server (127.0.0.1). Stdlib http.server."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import analyze, demo_result
from .web import PAGE_HTML

PORT = 19260
ENDPOINT = "/api/balance"


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _send(self, status, body, ctype="application/json"):
        data = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(status)
        self.send_header("content-type", ctype)
        self.send_header("content-length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/":
            self._send(200, PAGE_HTML, "text/html; charset=utf-8")
        elif path == "/api/health":
            self._send(200, json.dumps({"ok": True, "agente": "ara1926", "porta": PORT}))
        elif path == "/api/demo":
            self._send(200, json.dumps(demo_result()))
        else:
            self._send(404, json.dumps({"error": "not found"}))

    def do_POST(self):
        path = self.path.split("?")[0]
        if path != ENDPOINT:
            self._send(404, json.dumps({"error": "not found"}))
            return
        length = int(self.headers.get("content-length") or 0)
        raw = self.rfile.read(min(length, 100000)) if length else b"{}"
        try:
            result = analyze(json.loads(raw.decode("utf-8") or "{}"))
            self._send(200, json.dumps(result))
        except Exception as exc:  # honest 400 with the reason
            self._send(400, json.dumps({"error": str(exc)}))


def make_server(port=PORT):
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def serve(port=PORT):
    server = make_server(port)
    print("ARA 1926 at http://127.0.0.1:%d" % port)
    server.serve_forever()
