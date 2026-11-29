"""
Singly linked list. No Python list inside the class.

Why does reverse() trip people up, and what are the three
pointers you need?
"""


class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


class LinkedList:
    def __init__(self):
        self.head = None

    def push_front(self, val):
        raise NotImplementedError

    def push_back(self, val):
        raise NotImplementedError

    def remove(self, val) -> bool:
        """Remove first occurrence. Return whether anything was removed."""
        raise NotImplementedError

    def reverse(self):
        """In place, O(1) extra space."""
        raise NotImplementedError

    def has_cycle(self) -> bool:
        """Floyd's fast/slow pointers."""
        raise NotImplementedError

    def to_list(self):
        raise NotImplementedError


def test_push_and_remove():
    ll = LinkedList()
    ll.push_back(2)
    ll.push_back(3)
    ll.push_front(1)
    assert ll.to_list() == [1, 2, 3]
    assert ll.remove(2) is True
    assert ll.remove(42) is False
    assert ll.to_list() == [1, 3]
    assert ll.remove(1) is True
    assert ll.to_list() == [3]


def test_reverse():
    ll = LinkedList()
    ll.reverse()
    assert ll.to_list() == []
    for x in range(5):
        ll.push_back(x)
    ll.reverse()
    assert ll.to_list() == [4, 3, 2, 1, 0]


def test_cycle():
    ll = LinkedList()
    for x in range(4):
        ll.push_back(x)
    assert ll.has_cycle() is False
    tail = ll.head
    while tail.next:
        tail = tail.next
    tail.next = ll.head.next
    assert ll.has_cycle() is True
