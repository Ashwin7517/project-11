"""Tests for http_header_fetch."""
import unittest
import http_header_fetch as hf


RAW = "Content-Type: text/html\r\nX-Frame-Options: DENY\r\n\r\n"


class HeaderFetchTests(unittest.TestCase):
    def test_parse_headers(self):
        headers = hf.parse_headers(RAW)
        self.assertEqual(headers["content-type"], "text/html")
        self.assertEqual(headers["x-frame-options"], "DENY")

    def test_security_report(self):
        present, missing = hf.security_report(hf.parse_headers(RAW))
        self.assertEqual(present, ["X-Frame-Options"])
        self.assertIn("Content-Security-Policy", missing)


if __name__ == "__main__":
    unittest.main()
