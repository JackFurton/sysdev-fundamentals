# Linux labs

## Log parsing

Generate a fake access log (gitignored, regenerate any time):

```bash
python3 linux/labs/gen_access_log.py > linux/labs/access.log
```

Format is common log format plus response time in ms at the end:

```
203.0.113.7 - - [12/Mar/2026:10:15:32 +0000] "GET /api/users HTTP/1.1" 200 512 37
```

Answer each with shell tools only (`grep`, `awk`, `sort`, `uniq`, `cut`,
`head`...). Then do the same in Python in
[programming/exercises/log_parser.py](../../programming/exercises/log_parser.py).
Write my one-liners into `answers.sh` in this folder.

- [ ] Total number of requests
- [ ] Top 10 client IPs by request count
- [ ] Count of each HTTP status code
- [ ] Percentage of requests that were 5xx
- [ ] Top 5 paths that returned 404
- [ ] Requests per minute, busiest minute first
- [ ] Average and max response time per path
- [ ] IPs that made more than 100 requests in any single minute
- [ ] p95 response time overall (sort, then pick the right line)

## Box exploration

On any Linux box or a container (`docker run -it --rm ubuntu`):

- [ ] Find the 5 biggest files under `/var` without crossing filesystems
- [ ] List every listening port and the process that owns it
- [ ] Write a systemd service that runs a script every boot, plus a timer that
      runs it every 5 minutes
- [ ] Fill a tmpfs with tiny files until it runs out of inodes, then watch
      `df -h` vs `df -i`
- [ ] Open a file, delete it, and find it again through `/proc/<pid>/fd`
- [ ] `strace -f -e trace=network curl -s example.com` and explain every syscall

## Error scraper (Bash)

Write `scrape_errors.sh <input log> <output log>` against
[fixtures/app.log](fixtures/app.log). Timer on: aim for 20 minutes for stage 2.
The Python version is
[programming/exercises/error_scraper.py](../../programming/exercises/error_scraper.py).

- [ ] **1.** Print every line whose level (the second field) is ERROR or FATAL,
      case-insensitive. A line that merely contains the word "error" in its
      message must not match. There should be exactly 3.
- [ ] **2.** Output format is `<timestamp> <LEVEL uppercased> <message>`, with
      runs of spaces collapsed, appended to the output file (not overwritten).
      Check: `diff <(./scrape_errors.sh fixtures/app.log /dev/stdout) fixtures/app.errors.expected`
- [ ] **3.** Usage message and exit code 2 on wrong arguments; exit 1 if the
      input doesn't exist. `set -euo pipefail` throughout.
- [ ] **4.** Running it twice must not duplicate errors. Keep the byte offset
      already processed in a state file and start from there (`tail -c +N`).
- [ ] **5.** If the input got smaller than the saved offset, it was rotated or
      truncated: start from 0.
- [ ] **6.** Follow mode: `-f` keeps running with `tail -F` and appends errors
      as they arrive. Why `-F` and not `-f`?
- [ ] **7.** Variant: stamp each output line with the time it was detected
      (`date -u +%FT%TZ`) in front of the event's own timestamp.

Then talk through: when does this belong in a script versus in the logging
pipeline (journald, fluent-bit, a log agent) instead?
