# TCP Port Checker

Check whether TCP ports on a host are open and measure connection latency.

## Run

```sh
python3 port_checker.py 127.0.0.1 --ports 22,80,443 --timeout 0.5
```

## Test

```sh
python3 -m unittest discover -p 'test_*.py'
```

Part of the project-11 collection.
