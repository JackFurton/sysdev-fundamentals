"""Scaffold a DSA problem file from the template and add it to the tracker."""

import argparse
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS = ROOT / "dsa" / "problems"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("name", help="snake_case, e.g. group_anagrams")
    parser.add_argument("pattern", help="e.g. hashing, sliding-window, graphs")
    args = parser.parse_args()

    if not re.fullmatch(r"[a-z][a-z0-9_]*", args.name):
        sys.exit("name must be snake_case")

    dest = PROBLEMS / f"{args.name}.py"
    if dest.exists():
        sys.exit(f"{dest.relative_to(ROOT)} already exists")

    template = (PROBLEMS / "_template.py").read_text()
    dest.write_text(
        template.replace("PROBLEM_NAME", args.name.replace("_", " ").title())
        .replace("PATTERN", args.pattern)
        .replace("DATE", date.today().isoformat())
    )

    tracker = PROBLEMS / "README.md"
    row = f"| [{args.name}]({args.name}.py) | {args.pattern} | {date.today()} | | | |\n"
    with tracker.open("a") as f:
        f.write(row)

    print(f"created {dest.relative_to(ROOT)} and added a tracker row")


if __name__ == "__main__":
    main()
