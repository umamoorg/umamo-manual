#!/usr/bin/env python3
"""Serve build/site the way GitHub Pages does, to preview the published manual.

Run `make site` first, then `make serve-site`, and open http://127.0.0.1:8000.
Unlike `python -m http.server`, it answers an address that has no file with
404.html, so the redirects for old addresses can be tried out, and it does not
list the files of a folder that has no index.html.
"""

from __future__ import annotations

import argparse
import http.server
from functools import partial
from pathlib import Path

SITE_DIR = Path(__file__).resolve().parent.parent / "build" / "site"


class PagesHandler(http.server.SimpleHTTPRequestHandler):
    def send_error(self, code: int, message: str | None = None, explain: str | None = None) -> None:
        page = Path(self.directory) / "404.html"
        if code != 404 or not page.is_file():
            super().send_error(code, message, explain)
            return
        body = page.read_bytes()
        self.send_response(404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def list_directory(self, path: str) -> None:
        # GitHub Pages does not list the files of a folder.
        self.send_error(404)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--port", type=int, default=8000, help="the port to serve on (default: 8000)")
    args = parser.parse_args()
    if not (SITE_DIR / "index.html").is_file():
        parser.exit(1, f"{SITE_DIR} has no site in it.  Run `make site` first.\n")

    handler = partial(PagesHandler, directory=str(SITE_DIR))
    try:
        server = http.server.ThreadingHTTPServer(("127.0.0.1", args.port), handler)
    except OSError as error:
        parser.exit(1, f"Cannot serve on port {args.port}: {error.strerror}.  Pick another port, for example `make serve-site PORT=8001`.\n")
    with server:
        print(f"Serving {SITE_DIR} at http://127.0.0.1:{args.port}/ (press Ctrl+C to stop)")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()