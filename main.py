#!/usr/bin/env python3
"""Where the GPS Finally Gives Up.

Writes one line — the thing a GPS says out loud at the moment it
finally stops trying to place you — to /output/entry.txt
(1-200 characters, single line, UTF-8).

The joke: after watching its owner drive past their own house three
times, the device quits on the spot and hands the job to the dog,
who actually listens.
"""

import os
import sys
from pathlib import Path

LINE = (
    "You have passed your own house three times now. "
    "I quit. The dog knows the way home "
    "\u2014 and unlike you, he listens."
)

MIN_CHARS = 1
MAX_CHARS = 200


def gps_line():
    """The GPS's final line, exactly as it will be written."""
    return LINE


def validate_line(line):
    """Enforce the bounty gate before anything is written.

    One line of UTF-8 text, 1-200 characters, not only whitespace.
    """
    if not line or line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be one non-blank line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))
    line.encode("utf-8")


def write_entry(outdir):
    """Write the line to <outdir>/entry.txt without removing <outdir>.

    Stages through a temp file inside the output directory so the
    mount point itself is never touched, then swaps it in and leaves
    the result world-readable (mode 0644) for the grader.
    """
    line = gps_line()
    validate_line(line)
    target = Path(outdir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_name(".entry.txt.tmp")
    tmp.write_text(line, encoding="utf-8", newline="")
    tmp.chmod(0o644)
    os.replace(tmp, target)
    target.chmod(0o644)


def resolve_outdir(argv):
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("OUTPUT_DIR", "/output")


def main(argv):
    write_entry(resolve_outdir(argv))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
