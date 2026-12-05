"""Application HTTP pédagogique TeachMeMore : dépendances standard uniquement."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse
from services import liste_etudiants, statistiques

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/health":
            return self.respond(200, {"status": "ok"})
        if path == "/students":
            return self.respond(200, {"students": liste_etudiants()})
        if path == "/stats":
            return self.respond(200, statistiques())
        return self.respond(404, {"error": "not found"})

    def respond(self, code, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        return  # Evite le bruit de console pendant les demos.

if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
