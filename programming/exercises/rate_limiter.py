"""
Token bucket: holds up to `capacity` tokens, refills at `rate` tokens per
second, each request costs one token. `clock` is injected for testing.

Compare in a comment at the bottom: token bucket vs fixed window vs sliding
window log. What does each get wrong at window boundaries?
"""

import time


class TokenBucket:
    def __init__(self, rate: float, capacity: int, clock=time.monotonic):
        raise NotImplementedError

    def allow(self) -> bool:
        raise NotImplementedError


class FakeClock:
    def __init__(self):
        self.t = 0.0

    def __call__(self):
        return self.t


def test_burst_then_refill():
    clock = FakeClock()
    b = TokenBucket(rate=2, capacity=5, clock=clock)
    assert [b.allow() for _ in range(6)] == [True] * 5 + [False]
    clock.t = 1.0
    assert [b.allow() for _ in range(3)] == [True, True, False]


def test_never_exceeds_capacity():
    clock = FakeClock()
    b = TokenBucket(rate=10, capacity=3, clock=clock)
    clock.t = 100.0
    assert sum(b.allow() for _ in range(10)) == 3
