"""
Prefix tree. Each node has a dict of children and an end-of-word flag.

Where would a trie beat a hash set of words?
"""


class Trie:
    def __init__(self):
        pass

    def insert(self, word: str):
        raise NotImplementedError

    def search(self, word: str) -> bool:
        raise NotImplementedError

    def starts_with(self, prefix: str) -> bool:
        raise NotImplementedError

    def words_with_prefix(self, prefix: str) -> list[str]:
        """All inserted words starting with prefix, in sorted order."""
        raise NotImplementedError


def test_trie():
    t = Trie()
    for w in ["car", "card", "care", "cat", "dog"]:
        t.insert(w)
    assert t.search("car") is True
    assert t.search("ca") is False
    assert t.starts_with("ca") is True
    assert t.starts_with("x") is False
    assert t.words_with_prefix("car") == ["car", "card", "care"]
    assert t.words_with_prefix("z") == []
