"""Write a synthetic access log to stdout for the log-parsing drills."""

import argparse
import random
from datetime import datetime, timedelta, timezone

PATHS = [
    ("/", 30), ("/api/users", 20), ("/api/orders", 15), ("/api/health", 10),
    ("/login", 8), ("/static/app.js", 8), ("/static/style.css", 5),
    ("/admin", 2), ("/wp-login.php", 1), ("/.env", 1),
]
METHODS = [("GET", 80), ("POST", 15), ("PUT", 3), ("DELETE", 2)]
STATUSES = [(200, 80), (304, 5), (301, 3), (404, 7), (403, 1), (500, 3), (502, 1)]


def weighted(pairs):
    values, weights = zip(*pairs)
    return random.choices(values, weights=weights)[0]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-n", type=int, default=20000, help="number of lines")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    random.seed(args.seed)

    # A few heavy hitters plus a long tail, so "top IPs" has a real answer.
    ips = [f"198.51.100.{i}" for i in range(1, 6)] + [
        f"203.0.113.{i}" for i in range(1, 200)
    ]
    ip_weights = [400] * 5 + [10] * 199
    scanner = "192.0.2.66"

    t = datetime(2026, 3, 12, 10, 0, 0, tzinfo=timezone.utc)
    burst_start = int(args.n * 0.4)
    burst = range(burst_start, burst_start + 600)
    for i in range(args.n):
        t += timedelta(milliseconds=random.expovariate(1 / 180))
        # One scanner IP bursts for about two minutes partway through.
        if i in burst and random.random() < 0.4:
            ip, path, status = scanner, random.choice(["/admin", "/.env", "/wp-login.php"]), 404
        else:
            ip = random.choices(ips, weights=ip_weights)[0]
            path, status = weighted(PATHS), weighted(STATUSES)
        method = weighted(METHODS)
        size = 0 if status == 304 else random.randint(200, 50000)
        latency = int(random.lognormvariate(3.5, 0.6)) + (400 if status >= 500 else 0)
        stamp = t.strftime("%d/%b/%Y:%H:%M:%S +0000")
        print(f'{ip} - - [{stamp}] "{method} {path} HTTP/1.1" {status} {size} {latency}')


if __name__ == "__main__":
    main()
