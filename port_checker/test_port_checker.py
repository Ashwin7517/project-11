"""Tests for port_checker."""
import socket
import unittest
import port_checker as pc


class PortCheckerTests(unittest.TestCase):
    def test_parse_ports(self):
        self.assertEqual(pc.parse_ports("80,443,100-102,80"), [80, 100, 101, 102, 443])

    def test_local_open_port(self):
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            s.listen(1)
            ok, ms = pc.check_port("127.0.0.1", s.getsockname()[1], 0.5)
            self.assertTrue(ok)
            self.assertIsNotNone(ms)


if __name__ == "__main__":
    unittest.main()
