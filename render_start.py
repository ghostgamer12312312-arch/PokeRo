"""Render entrypoint: keep a health port open, sync Supabase DBs, then run PokeRo.py."""

from __future__ import annotations

import atexit
import os
import runpy
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        body = b"PokeRo is running.\n"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args) -> None:
        return


def serve_health() -> None:
    port = int(os.environ.get("PORT", "10000"))
    server = ThreadingHTTPServer(("0.0.0.0", port), HealthHandler)
    server.serve_forever()


if __name__ == "__main__":
    threading.Thread(target=serve_health, daemon=True).start()
    root_dir = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, root_dir)

    import turso_sync
    turso_sync.sync_on_startup()
    turso_sync.start_background_sync()
    atexit.register(turso_sync.push_all_safe)

    runpy.run_path(os.path.join(root_dir, "PokeRo.py"), run_name="__main__")
