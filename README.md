# project-11: Networking

Socket checks, HTTP header inspection, and a tiny web server.

Three complete, standalone Python 3 applications. Standard library only — no dependencies to install.

| Application | What it does | Run |
| --- | --- | --- |
| [port_checker](port_checker/) | Check whether TCP ports on a host are open and measure connection latency. | `cd port_checker && python3 port_checker.py --help` |
| [http_header_fetch](http_header_fetch/) | Fetch response status and headers from a URL and highlight common security headers. | `cd http_header_fetch && python3 http_header_fetch.py --help` |
| [simple_http_server](simple_http_server/) | Serve a local directory over HTTP with directory listing and safe path handling. | `cd simple_http_server && python3 simple_http_server.py --help` |

## Test everything in this repo

```sh
for d in */; do (cd "$d" && python3 -m unittest discover -p 'test_*.py'); done
```
