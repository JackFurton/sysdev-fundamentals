"""
Graph algorithms over an adjacency dict: {node: [neighbor, ...]} or, for
weighted graphs, {node: [(neighbor, weight), ...]}. heapq and collections.deque
are fine here; the point is the algorithms.
"""


def bfs_order(graph, start) -> list:
    """Visit order; neighbors in the order listed."""
    raise NotImplementedError


def dfs_order(graph, start) -> list:
    """Recursive or iterative, but match recursive visit order."""
    raise NotImplementedError


def shortest_path_unweighted(graph, start, goal) -> list:
    """List of nodes from start to goal, or [] if unreachable."""
    raise NotImplementedError


def topo_sort(graph) -> list:
    """Kahn's algorithm. Raise ValueError if there's a cycle."""
    raise NotImplementedError


def dijkstra(graph, start) -> dict:
    """Shortest distance from start to every reachable node."""
    raise NotImplementedError


def count_islands(grid: list[list[str]]) -> int:
    """'1' is land, '0' is water, 4-directional."""
    raise NotImplementedError


G = {"a": ["b", "c"], "b": ["d"], "c": ["d", "e"], "d": ["f"], "e": ["f"], "f": []}


def test_traversals():
    assert bfs_order(G, "a") == ["a", "b", "c", "d", "e", "f"]
    assert dfs_order(G, "a") == ["a", "b", "d", "f", "c", "e"]


def test_shortest_path():
    assert shortest_path_unweighted(G, "a", "f") == ["a", "b", "d", "f"]
    assert shortest_path_unweighted(G, "f", "a") == []


def test_topo_sort():
    order = topo_sort(G)
    pos = {n: i for i, n in enumerate(order)}
    assert all(pos[u] < pos[v] for u in G for v in G[u])
    try:
        topo_sort({"x": ["y"], "y": ["x"]})
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError on cycle")


def test_dijkstra():
    w = {"a": [("b", 4), ("c", 1)], "c": [("b", 2), ("d", 7)], "b": [("d", 1)], "d": []}
    assert dijkstra(w, "a") == {"a": 0, "c": 1, "b": 3, "d": 4}


def test_islands():
    grid = [list("11000"), list("11000"), list("00100"), list("00011")]
    assert count_islands(grid) == 3
    assert count_islands([]) == 0
