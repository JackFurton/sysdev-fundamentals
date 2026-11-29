"""
Binary min-heap stored in an array. Parent of i is (i - 1) // 2, children are
2i + 1 and 2i + 2. No heapq.

Why is building a heap from n items O(n), not O(n log n)?
"""


class MinHeap:
    def __init__(self, items=None):
        self._a = []
        if items:
            self._a = list(items)
            self._heapify()

    def push(self, x):
        raise NotImplementedError

    def pop(self):
        raise NotImplementedError  # IndexError when empty

    def peek(self):
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError

    def _sift_up(self, i):
        raise NotImplementedError

    def _sift_down(self, i):
        raise NotImplementedError

    def _heapify(self):
        raise NotImplementedError


def test_push_pop_sorted():
    import random

    h = MinHeap()
    nums = [random.randint(-100, 100) for _ in range(200)]
    for x in nums:
        h.push(x)
    assert h.peek() == min(nums)
    assert [h.pop() for _ in range(len(nums))] == sorted(nums)
    assert len(h) == 0


def test_heapify():
    h = MinHeap([5, 3, 8, 1, 9, 2])
    assert [h.pop() for _ in range(6)] == [1, 2, 3, 5, 8, 9]


def test_empty_pop():
    try:
        MinHeap().pop()
    except IndexError:
        return
    raise AssertionError("expected IndexError")
