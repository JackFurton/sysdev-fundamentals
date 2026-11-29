"""
Growable array backed by a fixed-size list, like Python's list or C++ vector.
Don't use list.append / insert / pop on the backing store: allocate a new
[None] * capacity and copy when full.

Why does doubling give O(1) amortized append, and growing by +1 doesn't?
"""


class DynamicArray:
    def __init__(self):
        self._capacity = 1
        self._size = 0
        self._data = [None] * self._capacity

    def __len__(self):
        raise NotImplementedError

    def __getitem__(self, i):
        raise NotImplementedError  # IndexError when out of range

    def append(self, value):
        raise NotImplementedError

    def insert(self, i, value):
        raise NotImplementedError

    def pop(self):
        raise NotImplementedError  # IndexError when empty


def test_append_and_index():
    a = DynamicArray()
    for i in range(100):
        a.append(i)
    assert len(a) == 100
    assert a[0] == 0 and a[99] == 99
    assert a._capacity >= 100


def test_insert_and_pop():
    a = DynamicArray()
    for x in [1, 2, 4]:
        a.append(x)
    a.insert(2, 3)
    assert [a[i] for i in range(len(a))] == [1, 2, 3, 4]
    assert a.pop() == 4
    assert len(a) == 3


def test_errors():
    a = DynamicArray()
    for call in (lambda: a[0], a.pop):
        try:
            call()
        except IndexError:
            pass
        else:
            raise AssertionError("expected IndexError")
