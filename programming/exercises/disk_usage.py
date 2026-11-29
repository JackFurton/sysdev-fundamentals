"""
A tiny `du`: walk a directory with os.scandir (not os.walk), don't follow
symlinks, and skip anything that raises PermissionError instead of crashing.
"""

import os


def largest_files(root: str, n: int) -> list[tuple[str, int]]:
    """n biggest regular files under root as (path relative to root, bytes),
    largest first."""
    raise NotImplementedError


def dir_total(root: str) -> int:
    """Total bytes of regular files under root."""
    raise NotImplementedError


def _make_tree(base):
    files = {"a.txt": 10, "sub/b.bin": 300, "sub/deeper/c.log": 50, "d.dat": 200}
    for rel, size in files.items():
        path = os.path.join(base, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as f:
            f.write(b"x" * size)
    os.symlink(os.path.join(base, "sub"), os.path.join(base, "loop"))


def test_disk_usage():
    import tempfile

    with tempfile.TemporaryDirectory() as base:
        _make_tree(base)
        assert largest_files(base, 2) == [
            (os.path.join("sub", "b.bin"), 300), ("d.dat", 200),
        ]
        assert dir_total(base) == 560
