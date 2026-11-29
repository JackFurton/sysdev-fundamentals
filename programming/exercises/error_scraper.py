"""
Scrape an application log for errors and append them to an errors log.
Same task as the Bash lab in linux/labs/README.md; see
linux/labs/fixtures/app.log for the format:

    2026-03-12T10:15:40Z ERROR failed to fetch manifest: connection refused

Levels ERROR and FATAL count, case-insensitive. Lines that don't start with a
timestamp (stack traces) belong to the entry above them.
"""


def parse_errors(lines) -> list[dict]:
    """[{"ts", "level", "message", "context"}] for each error entry. level is
    uppercased, message has runs of whitespace collapsed, context is the list
    of continuation lines (stripped of trailing newline) that followed it."""
    raise NotImplementedError


def format_error(err: dict) -> str:
    """'<ts> <LEVEL> <message>', plus one indented line per context line."""
    raise NotImplementedError


def scrape(log_path: str, out_path: str, state_path: str) -> int:
    """Append newly seen errors to out_path and return how many were written.
    Remember the byte offset processed in state_path so reruns don't
    duplicate. If the log shrank below the saved offset, it was rotated:
    start over from 0."""
    raise NotImplementedError


LOG = """\
2026-03-12T10:15:31Z INFO  user=errorbot logged in
2026-03-12T10:15:40Z ERROR failed to fetch manifest:   connection refused
2026-03-12T10:15:43Z error upstream returned 503
2026-03-12T10:16:02Z FATAL disk write failed
Traceback (most recent call last):
OSError: [Errno 28] No space left on device
2026-03-12T10:16:05Z INFO  shutting down
"""


def test_parse_errors():
    errs = parse_errors(LOG.splitlines(keepends=True))
    assert [(e["ts"], e["level"]) for e in errs] == [
        ("2026-03-12T10:15:40Z", "ERROR"),
        ("2026-03-12T10:15:43Z", "ERROR"),
        ("2026-03-12T10:16:02Z", "FATAL"),
    ]
    assert errs[0]["message"] == "failed to fetch manifest: connection refused"
    assert errs[0]["context"] == []
    assert errs[2]["context"] == [
        "Traceback (most recent call last):",
        "OSError: [Errno 28] No space left on device",
    ]


def test_format_error():
    err = {"ts": "T", "level": "FATAL", "message": "boom", "context": ["a", "b"]}
    assert format_error(err) == "T FATAL boom\n    a\n    b"
    assert format_error({**err, "context": []}) == "T FATAL boom"


def test_scrape_is_incremental_and_handles_rotation():
    import os
    import tempfile

    with tempfile.TemporaryDirectory() as d:
        log, out, state = (os.path.join(d, n) for n in ("app.log", "errors.log", "state"))
        with open(log, "w") as f:
            f.write(LOG)
        assert scrape(log, out, state) == 3
        assert scrape(log, out, state) == 0

        with open(log, "a") as f:
            f.write("2026-03-12T10:17:00Z ERROR again\n")
        assert scrape(log, out, state) == 1

        with open(log, "w") as f:
            f.write("2026-03-12T11:00:00Z ERROR after rotation\n")
        assert scrape(log, out, state) == 1

        with open(out) as f:
            lines = f.read().splitlines()
        assert lines[0] == "2026-03-12T10:15:40Z ERROR failed to fetch manifest: connection refused"
        assert lines[-1] == "2026-03-12T11:00:00Z ERROR after rotation"
        assert sum(1 for line in lines if not line.startswith(" ")) == 5
