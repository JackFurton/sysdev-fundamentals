# Data structures and algorithms

Two folders:

- [problems](problems/): practice problems, one file each, with tests.
  Scaffold with `make new NAME=... PATTERN=...`.
- [from-scratch](from-scratch/): core data structures implemented by hand.
  Stubs raise `NotImplementedError`, so `make test-dsa` shows them as TODO
  until done.

## How to practice

1. Read the problem, restate it, write 2 or 3 examples including edge cases.
2. Say the brute force and its complexity out loud before improving it.
3. Code it in a plain editor, timer running (target ~25 min for a medium).
4. Run the tests. Then state final time and space complexity.
5. Log it in the [problems tracker](problems/README.md). If I needed hints or
   ran over time, schedule a revisit.

Python as the default: fast to write, and `collections`, `heapq`, and `bisect`
cover most needs.

## Pattern checklist

Tick when I can recognise the pattern from a problem statement and code the
template without looking.

- [ ] Arrays and hashing (frequency counts, seen-sets, prefix sums)
- [ ] Two pointers
- [ ] Sliding window (fixed and variable)
- [ ] Stack (matching, monotonic stack)
- [ ] Binary search (on index, and on the answer)
- [ ] Linked lists (dummy head, fast/slow pointers, reversal)
- [ ] Trees (DFS recursive and iterative, BFS by level, BST properties)
- [ ] Tries
- [ ] Heaps (top-k, merge k sorted, two heaps for median)
- [ ] Backtracking (subsets, permutations, combinations, pruning)
- [ ] Graphs (BFS, DFS, connected components, cycle detection)
- [ ] Topological sort
- [ ] Union-find
- [ ] Shortest paths (BFS unweighted, Dijkstra)
- [ ] Intervals (sort then merge or sweep)
- [ ] Greedy
- [ ] 1D dynamic programming
- [ ] 2D dynamic programming (grids, two strings)
- [ ] Bit manipulation

## Complexity cheat sheet

| Structure | Access | Search | Insert | Delete | Notes |
|-----------|--------|--------|--------|--------|-------|
| Array / Python list | O(1) | O(n) | O(1) amortized at end, O(n) middle | O(n) | |
| Hash map / dict | | O(1) avg | O(1) avg | O(1) avg | O(n) worst case on collisions |
| Linked list | O(n) | O(n) | O(1) at known node | O(1) at known node | |
| Binary heap | O(1) min | O(n) | O(log n) | O(log n) pop | `heapq` is a min-heap |
| Balanced BST | | O(log n) | O(log n) | O(log n) | Python has none built in; `sortedcontainers` or `bisect` |
| Trie | | O(key length) | O(key length) | O(key length) | |

Sorting is O(n log n) comparison-based. BFS/DFS are O(V + E). Dijkstra with a
heap is O((V + E) log V).

## Resources

- NeetCode 150 list for problem selection, ordered by pattern
- *Grokking Algorithms* for intuition, CLRS for depth
- VisuAlgo for watching algorithms run
