"""
Two Sum
Pattern: hashing

Problem:
    Given a list of ints and a target, return indices of the two numbers that
    add up to target. Exactly one answer exists; can't use the same element twice.
    https://leetcode.com/problems/two-sum/

Approach:
    brute force: check every pair, O(n^2).
    optimized: one pass, remember value -> index. For each x, if target - x
    was already seen, done. Checking before inserting handles x + x = target.

Complexity:
    time: O(n)
    space: O(n)
"""


def solve(nums: list[int], target: int) -> list[int]:
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
    return []


def test_examples():
    assert solve([2, 7, 11, 15], 9) == [0, 1]
    assert solve([3, 2, 4], 6) == [1, 2]


def test_edge_cases():
    assert solve([3, 3], 6) == [0, 1]
    assert solve([-1, -2, -3, -4], -7) == [2, 3]
