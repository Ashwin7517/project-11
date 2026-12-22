"""Fetch HTTP response headers and report security header coverage."""
import argparse
import email.parser
import io
import urllib.error
import urllib.request

SECURITY_HEADERS = ["Content-Security-Policy", "Strict-Transport-Security",
                    "X-Content-Type-Options", "X-Frame-Options", "Referrer-Policy"]


def parse_headers(raw_text):
    message = email.parser.Parser().parsestr(raw_text)
    return {k.lower(): v for k, v in message.items()}


def security_report(headers):
    present = [h for h in SECURITY_HEADERS if h.lower() in headers]
    missing = [h for h in SECURITY_HEADERS if h.lower() not in headers]
    return present, missing


def fetch(url, timeout=5.0):
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "HeaderInspector/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = "HTTP/1.1 " + str(resp.status) + "\r\n" + str(resp.headers)
        return resp.status, parse_headers(raw)


def main():
    p = argparse.ArgumentParser(description="Inspect HTTP response headers")
    p.add_argument("url")
    p.add_argument("--timeout", type=float, default=5.0)
    a = p.parse_args()
    try:
        status, headers = fetch(a.url, a.timeout)
    except (urllib.error.URLError, ValueError) as exc:
        p.error(f"request failed: {exc}")
    print(f"Status: {status}")
    for key, value in headers.items():
        print(f"{key}: {value}")
    present, missing = security_report(headers)
    print(f"\nSecurity headers present: {', '.join(present) or '(none)'}")
    print(f"Security headers missing: {', '.join(missing) or '(none)'}")


if __name__ == "__main__":
    main()
