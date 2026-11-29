"""
Hash map with separate chaining. Use hash(key) % capacity for buckets, a list
of [key, value] pairs per bucket, and resize (double + rehash) when
size / capacity > 0.75. No dict inside the class.

What happens to performance if every key hashes to the same bucket?
"""


class HashMap:
    def __init__(self, capacity=8):
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def put(self, key, value):
        raise NotImplementedError

    def get(self, key, default=None):
        raise NotImplementedError

    def delete(self, key) -> bool:
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError

    def __contains__(self, key):
        raise NotImplementedError


def test_basic():
    m = HashMap()
    m.put("a", 1)
    m.put("b", 2)
    m.put("a", 3)
    assert m.get("a") == 3
    assert m.get("missing", "x") == "x"
    assert len(m) == 2
    assert "b" in m
    assert m.delete("b") is True
    assert m.delete("b") is False
    assert "b" not in m


def test_resize_keeps_everything():
    m = HashMap(capacity=2)
    for i in range(1000):
        m.put(i, i * i)
    assert len(m) == 1000
    assert all(m.get(i) == i * i for i in range(1000))
    assert len(m._buckets) > 2
    assert len(m) / len(m._buckets) <= 0.75
