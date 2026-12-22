"""Tests for simple_http_server."""
import http.client
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
import simple_http_server as shs


class StaticServerTests(unittest.TestCase):
    def test_serves_file_and_listing(self):
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / "hello.txt").write_text("hi there")
            server = ThreadingHTTPServer(("127.0.0.1", 0), shs.make_handler(Path(td)))
            t = threading.Thread(target=server.serve_forever, daemon=True)
            t.start()
            try:
                conn = http.client.HTTPConnection("127.0.0.1", server.server_port)
                conn.request("GET", "/hello.txt")
                self.assertEqual(conn.getresponse().read(), b"hi there")
                conn.request("GET", "/")
                self.assertIn(b"hello.txt", conn.getresponse().read())
                conn.close()
            finally:
                server.shutdown()
                server.server_close()


if __name__ == "__main__":
    unittest.main()
