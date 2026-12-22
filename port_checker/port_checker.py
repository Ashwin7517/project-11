"""Probe TCP ports with socket connections."""
import argparse
import socket
import time


def parse_ports(text):
    ports = []
    for part in text.split(","):
        part = part.strip()
        if "-" in part:
            lo, hi = map(int, part.split("-", 1))
            ports.extend(range(lo, hi + 1))
        elif part:
            ports.append(int(part))
    return sorted(set(ports))


def check_port(host, port, timeout=1.0):
    start = time.monotonic()
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True, round((time.monotonic() - start) * 1000, 1)
    except OSError:
        return False, None


def main():
    p = argparse.ArgumentParser(description="Check TCP ports")
    p.add_argument("host")
    p.add_argument("--ports", default="22,80,443")
    p.add_argument("--timeout", type=float, default=1.0)
    a = p.parse_args()
    for port in parse_ports(a.ports):
        ok, ms = check_port(a.host, port, a.timeout)
        print(f"{a.host}:{port:<5} {'OPEN' if ok else 'closed'}" + (f" ({ms} ms)" if ok else ""))


if __name__ == "__main__":
    main()
