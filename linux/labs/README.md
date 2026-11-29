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
