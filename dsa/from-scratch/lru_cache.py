"""
LRU cache with O(1) get and put: a dict from key to node, plus a doubly linked
list ordered by recency. No OrderedDict or functools.

Why does this need a doubly linked list rather than a singly linked one?
"""


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity

    def get(self, key):
        """Return value or -1. Marks key as most recently used."""
        raise NotImplementedError

    def put(self, key, value):
        """Insert or update. Evict least recently used if over capacity."""
        raise NotImplementedError


def test_eviction_order():
    c = LRUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    assert c.get(1) == 1
    c.put(3, 3)
    assert c.get(2) == -1
    c.put(4, 4)
    assert c.get(1) == -1
    assert c.get(3) == 3
    assert c.get(4) == 4


def test_update_refreshes():
    c = LRUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    c.put(1, 10)
    c.put(3, 3)
    assert c.get(1) == 10
    assert c.get(2) == -1
