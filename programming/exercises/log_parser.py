"""
Parse access log lines in the format produced by linux/labs/gen_access_log.py:

    203.0.113.7 - - [12/Mar/2026:10:15:32 +0000] "GET /api/users HTTP/1.1" 200 512 37

Use only the stdlib. Malformed lines get skipped, not crash the parser.
Afterwards, run it against a generated log and compare with the shell answers.
"""


def parse_line(line: str) -> dict | None:
    """Return {"ip", "time", "method", "path", "status", "bytes", "ms"} or None.
    status, bytes and ms are ints; time is the raw string inside the brackets."""
    raise NotImplementedError


def top_ips(lines, n: int) -> list[tuple[str, int]]:
    """Most frequent IPs, highest count first; ties broken by IP string."""
    raise NotImplementedError


def status_counts(lines) -> dict[int, int]:
    raise NotImplementedError


def percentile_ms(lines, pct: float) -> int:
    """Nearest-rank percentile of response time: the value at rank ceil(pct/100 * N)."""
    raise NotImplementedError


SAMPLE = """\
10.0.0.1 - - [12/Mar/2026:10:00:00 +0000] "GET / HTTP/1.1" 200 100 10
10.0.0.2 - - [12/Mar/2026:10:00:01 +0000] "GET /a HTTP/1.1" 404 0 20
garbage line
10.0.0.1 - - [12/Mar/2026:10:00:02 +0000] "POST /b HTTP/1.1" 500 50 30
10.0.0.3 - - [12/Mar/2026:10:00:03 +0000] "GET / HTTP/1.1" 200 100 40
10.0.0.1 - - [12/Mar/2026:10:00:04 +0000] "GET / HTTP/1.1" 200 100 50
10.0.0.2 - - [12/Mar/2026:10:00:05 +0000] "GET / HTTP/1.1" 200 100 60
""".splitlines()


def test_parse_line():
    rec = parse_line(SAMPLE[3])
    assert rec == {
        "ip": "10.0.0.1", "time": "12/Mar/2026:10:00:02 +0000", "method": "POST",
        "path": "/b", "status": 500, "bytes": 50, "ms": 30,
    }
    assert parse_line("garbage line") is None
    assert parse_line("") is None


def test_aggregates():
    assert top_ips(SAMPLE, 2) == [("10.0.0.1", 3), ("10.0.0.2", 2)]
    assert status_counts(SAMPLE) == {200: 4, 404: 1, 500: 1}
    assert percentile_ms(SAMPLE, 50) == 30
    assert percentile_ms(SAMPLE, 95) == 60
