"""
Retry a flaky call with exponential backoff and jitter. `sleep` and `rand`
are injected so tests don't actually wait.

Delay before retry k (k = 0, 1, 2...) is min(cap, base * 2**k), then with
full jitter the real sleep is rand(0, that delay).

Why does jitter matter when a thousand clients all retry at once?
"""

import random
import time


class RetryError(Exception):
    pass


def retry(fn, attempts=5, base=0.1, cap=5.0, retry_on=(Exception,),
          sleep=time.sleep, rand=random.uniform):
    """Call fn() until it succeeds. Raise RetryError (chained from the last
    exception) after `attempts` failures. Only exceptions in retry_on are
    retried; anything else propagates immediately."""
    raise NotImplementedError


def test_succeeds_after_failures():
    calls, sleeps = [], []

    def flaky():
        calls.append(1)
        if len(calls) < 3:
            raise ConnectionError("nope")
        return "ok"

    result = retry(flaky, base=1, sleep=sleeps.append, rand=lambda lo, hi: hi)
    assert result == "ok"
    assert sleeps == [1, 2]


def test_gives_up_and_caps():
    sleeps = []

    def always_fails():
        raise TimeoutError

    try:
        retry(always_fails, attempts=6, base=1, cap=5, sleep=sleeps.append,
              rand=lambda lo, hi: hi)
    except RetryError as e:
        assert isinstance(e.__cause__, TimeoutError)
    else:
        raise AssertionError("expected RetryError")
    assert sleeps == [1, 2, 4, 5, 5]


def test_non_retryable_propagates():
    def bad():
        raise ValueError("bug, not flakiness")

    try:
        retry(bad, retry_on=(ConnectionError,), sleep=lambda s: None)
    except ValueError:
        return
    raise AssertionError("expected ValueError")
