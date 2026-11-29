# Programming

Writing code without autocomplete or an assistant until it feels normal again.
Python is the main language; Bash for glue; Go later for concurrency and
systems tools.

## Exercises

In [exercises](exercises/). Each file has a spec in the docstring, stubs, and
tests. `make test-programming` to check. Write them in a plain editor with
completion turned off.

- [ ] log_parser.py: parse and aggregate access logs
- [ ] meminfo.py: parse `/proc/meminfo` text
- [ ] disk_usage.py: a tiny `du` with `os.scandir`
- [ ] retry_backoff.py: exponential backoff with jitter
- [ ] rate_limiter.py: token bucket
- [ ] parallel_checks.py: concurrent health checks with timeouts
- [ ] error_scraper.py: pull errors out of an app log, incrementally (do the Bash version too)

Ideas for more: a `tail -f` follower that survives log rotation, a CSV-to-JSON
converter that streams instead of loading everything, a CLI with `argparse`
and subcommands, a tiny key-value store with an append-only log file and
compaction.

## Fluency checklist

Can write each of these from memory, no docs:

### Python
- [ ] Reading files line by line, `with`, `pathlib`, `os.scandir`
- [ ] `str` methods, f-strings, `re` (`match` vs `search` vs `findall`, groups)
- [ ] `dict`, `set`, `collections` (`Counter`, `defaultdict`, `deque`), `heapq`, `bisect`
- [ ] Sorting with `key=`, multi-key sorts, `sorted` vs `.sort()`
- [ ] Comprehensions and generators; when a generator saves memory
- [ ] Classes, `@dataclass`, dunder methods (`__len__`, `__eq__`, `__lt__`)
- [ ] Exceptions: custom ones, `raise ... from`, `finally`
- [ ] `argparse`, `subprocess.run`, `json`, `csv`, `logging`
- [ ] `threading`, `concurrent.futures`, the GIL, `multiprocessing`, `asyncio` basics
- [ ] Writing a test for my own code

### Bash
- [ ] Script skeleton with `set -euo pipefail`, usage function, `getopts`
- [ ] Arrays, loops over files safely (spaces in names), `while read -r`
- [ ] `trap` for cleanup on exit

### C++ (for the cost labs)
- [ ] RAII, references vs pointers, `const`
- [ ] `std::vector`, `std::array`, `std::unordered_map`, `std::map`, iterators
- [ ] Value vs reference semantics, copies vs moves
- [ ] `unique_ptr`, `shared_ptr`, and when neither is needed
- [ ] Templates and lambdas at a basic level
- [ ] `std::thread`, `std::atomic`, `std::mutex`
- [ ] Compile flags: `-O2`, `-g`, `-fsanitize=address,undefined`

### Go (later)
- [ ] Modules, packages, error handling idiom
- [ ] Slices vs arrays, maps, structs, interfaces
- [ ] Goroutines, channels, `sync.WaitGroup`, `context` for cancellation
- [ ] Rewrite log_parser and parallel_checks in Go

## Resources

- *Fluent Python* (Ramalho) for depth
- *Effective Go* and *Learn Go with Tests*
- *A Tour of C++* (Stroustrup) for modern C++ quickly
- Exercism tracks for Python, Bash, and Go
