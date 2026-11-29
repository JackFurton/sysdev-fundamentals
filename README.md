# sysdev-fundamentals

A long-running notebook for computer science and systems fundamentals: the stuff
underneath the cloud console. Notes, drills, and from-scratch implementations,
written by hand and revisited over time.

The rule for this repo: **no AI-written solutions.** AI can quiz me, explain a
concept, or review something after I've written it. The code and notes here are
mine, because the point is to be able to do it with nothing but a blank file.

## Layout

| Area | What lives there |
|------|------------------|
| [computer-fundamentals](computer-fundamentals/) | Binary, CPU, caches, memory hierarchy, what things cost, C++ labs |
| [linux](linux/) | Command fluency, troubleshooting drills, log-parsing labs |
| [os-internals](os-internals/) | Processes, scheduling, virtual memory, filesystems, syscalls, a mini shell in C |
| [networking](networking/) | TCP/IP, DNS, HTTP, TLS, subnetting drills, socket labs |
| [dsa](dsa/) | Patterns, practice problems, data structures built from scratch |
| [programming](programming/) | Practical scripting exercises (parsing, retries, concurrency) without autocomplete |
| [system-design](system-design/) | A framework, building blocks, and written designs |
| [behavioral](behavioral/) | Story framework and competency list (actual stories stay in `private/`) |

[ROADMAP.md](ROADMAP.md) has the order to work through it, [PLAN.md](PLAN.md)
puts it on a calendar, and [LOG.md](LOG.md) is the study log.

## Using it

```bash
make test          # run every exercise; unimplemented ones show as TODO, not failures
make test-dsa      # just one area
make new NAME=group_anagrams PATTERN=hashing   # scaffold a new DSA problem
make log           # generate linux/labs/access.log for the parsing drills
make minishell     # build the C shell lab
make perf LAB=01_traversal   # build and run a C++ cost lab
```

Python 3.10+ and a C/C++ compiler. No third-party packages; the test runner is
`scripts/run_tests.py` so nothing needs installing.

Each topic README has a checklist. Tick a box when I can explain the thing out
loud without notes, not when I've read about it.

## private/

Gitignored. Anything tied to real people, employers, customers, or plans goes
there: behavioral stories, personal goals, notes that shouldn't be public.
