"""Run every test_* function in the given folders.

NotImplementedError counts as TODO, not a failure, so unstarted stubs don't
drown out real breakage. Exits non-zero only on failures.
"""

import importlib.util
import sys
import traceback
from pathlib import Path

GREEN, RED, YELLOW, DIM, RESET = "\033[32m", "\033[31m", "\033[33m", "\033[2m", "\033[0m"


def load(path: Path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_file(path: Path, root: Path):
    rel = path.relative_to(root)
    try:
        module = load(path)
    except Exception:
        print(f"{RED}ERROR{RESET} {rel} (import failed)")
        traceback.print_exc(limit=2)
        return "fail"

    tests = [getattr(module, n) for n in dir(module) if n.startswith("test_")]
    tests = [t for t in tests if callable(t)]
    if not tests:
        return None

    for test in tests:
        try:
            test()
        except NotImplementedError:
            print(f"{YELLOW}TODO {RESET} {rel}")
            return "todo"
        except Exception as exc:
            print(f"{RED}FAIL {RESET} {rel}::{test.__name__}")
            print(f"{DIM}      {type(exc).__name__}: {exc}{RESET}")
            return "fail"
    print(f"{GREEN}PASS {RESET} {rel} ({len(tests)} tests)")
    return "pass"


def main():
    root = Path(__file__).resolve().parent.parent
    dirs = [root / d for d in (sys.argv[1:] or ["dsa", "programming"])]
    files = sorted(
        p for d in dirs for p in d.rglob("*.py") if not p.name.startswith("_")
    )
    counts = {"pass": 0, "todo": 0, "fail": 0}
    for path in files:
        result = run_file(path, root)
        if result:
            counts[result] += 1
    print(
        f"\n{counts['pass']} done, {counts['todo']} todo, {counts['fail']} failing"
    )
    sys.exit(1 if counts["fail"] else 0)


if __name__ == "__main__":
    main()
