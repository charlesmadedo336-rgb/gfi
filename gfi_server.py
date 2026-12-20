import os, json
from http.server import BaseHTTPRequestHandler, HTTPServer

KEY_NAMES = ["FOOTBALL_API_KEY", "API_KEY", "API_FOOTBALL_KEY", "RAPIDAPI_KEY"]

def key_status():
    for name in KEY_NAMES:
        if os.environ.get(name):
            return {"configured": True, "variable": name}
    return {"configured": False, "variable": None}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("/", "/health", "/status"):
            body = json.dumps({
                "service": "GFI - Global Football Intelligence",
                "status": "online",
                "api_key": key_status(),
            }).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404); self.end_headers()
    def log_message(self, *args):
        pass

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "10000"))
    print(f"GFI server listening on port {port}", flush=True)
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()
