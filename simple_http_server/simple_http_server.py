"""Tiny static file server built on http.server."""
import argparse
import functools
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


def make_handler(directory):
    class Handler(SimpleHTTPRequestHandler):
        def list_directory(self, path):
            try:
                entries = sorted(Path(path).iterdir())
            except OSError:
                self.send_error(404, "No permission to list directory")
                return None
            items = "".join(f'<li><a href="{e.name}">{e.name}</a></li>\n' for e in entries)
            body = f"<html><body><h1>Index of {self.path}</h1><ul>\n{items}</ul></body></html>".encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return None
    return functools.partial(Handler, directory=str(directory))


def serve(directory=".", port=8000, host="127.0.0.1"):
    server = ThreadingHTTPServer((host, port), make_handler(Path(directory).resolve()))
    print(f"Serving {directory} at http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server")
    finally:
        server.server_close()


def main():
    p = argparse.ArgumentParser(description="Serve a directory over HTTP")
    p.add_argument("--directory", default=".")
    p.add_argument("--port", type=int, default=8000)
    p.add_argument("--host", default="127.0.0.1")
    a = p.parse_args()
    serve(a.directory, a.port, a.host)


if __name__ == "__main__":
    main()
