"""
Run a health check against many hosts concurrently with a worker limit and a
per-check timeout. Use concurrent.futures.ThreadPoolExecutor.

Then answer at the bottom: why threads and not processes here? When would
asyncio be the better choice?
"""

import time


def run_checks(hosts, check, max_workers=8, timeout=1.0) -> dict[str, str]:
    """Return {host: "ok" | "fail" | "timeout"}. check(host) returns truthy
    for healthy, falsy or raises for unhealthy. Don't wait longer than
    roughly `timeout` total, even if a check hangs (look at what
    `with ThreadPoolExecutor()` does on exit)."""
    raise NotImplementedError


def _fake_check(host):
    if host.startswith("slow"):
        time.sleep(2)
    if host.startswith("boom"):
        raise ConnectionRefusedError
    return not host.startswith("bad")


def test_results():
    hosts = ["web1", "web2", "bad1", "boom1", "slow1"]
    start = time.monotonic()
    result = run_checks(hosts, _fake_check, max_workers=5, timeout=0.5)
    assert result == {
        "web1": "ok", "web2": "ok", "bad1": "fail", "boom1": "fail", "slow1": "timeout",
    }
    assert time.monotonic() - start < 1.5


def test_runs_concurrently():
    def sleepy(host):
        time.sleep(0.2)
        return True

    start = time.monotonic()
    run_checks([f"h{i}" for i in range(10)], sleepy, max_workers=10)
    assert time.monotonic() - start < 1.0
