"""
Parse /proc/meminfo-style text and report what a person actually wants to know.
Read `man 5 proc` for what MemAvailable means and why MemFree is misleading.
"""


def parse_meminfo(text: str) -> dict[str, int]:
    """Map each field to its value in kB (lines without a unit are taken as-is)."""
    raise NotImplementedError


def summary(info: dict[str, int]) -> dict[str, float]:
    """{"used_pct": ..., "swap_used_pct": ...}, rounded to 1 decimal.
    used = MemTotal - MemAvailable. Swap with SwapTotal 0 counts as 0%."""
    raise NotImplementedError


SAMPLE = """\
MemTotal:       16000000 kB
MemFree:          500000 kB
MemAvailable:    8000000 kB
Buffers:          200000 kB
Cached:          7000000 kB
SwapTotal:       2000000 kB
SwapFree:        1500000 kB
HugePages_Total:       0
"""


def test_parse():
    info = parse_meminfo(SAMPLE)
    assert info["MemTotal"] == 16000000
    assert info["HugePages_Total"] == 0
    assert len(info) == 8


def test_summary():
    assert summary(parse_meminfo(SAMPLE)) == {"used_pct": 50.0, "swap_used_pct": 25.0}
    no_swap = parse_meminfo("MemTotal: 100 kB\nMemAvailable: 90 kB\nSwapTotal: 0 kB\nSwapFree: 0 kB\n")
    assert summary(no_swap) == {"used_pct": 10.0, "swap_used_pct": 0.0}
