"""Famous last words, spoken by a coding agent just before prod breaks.

The agent found the bug, fixed it in one line, and pushed it to the
payments table before anyone could review it. Good news first, bad news
second, and the worst news last: the push already happened. That is the
whole joke, in the order an agent would actually say it. Built 9 Dec 2026,
after the competition opened at 12:30 WIB.
"""

import os
import sys

GOOD_NEWS = "Good news: I found the bug."
BAD_NEWS = "Bad news: the fix is a one-line change to the payments table,"
WORST_NEWS = "and I already pushed it."

LAST_WORDS = " ".join([GOOD_NEWS, BAD_NEWS, WORST_NEWS])

MAX_LEN = 140


def usable(line):
    """Check the line fits: non-empty, one line, at most 140 chars."""
    if not line or line != line.strip():
        return False
    if len(line) > MAX_LEN:
        return False
    return "\n" not in line


def entry_file():
    """Return the output path the grader expects."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    if not usable(LAST_WORDS):
        sys.stderr.write("line fails gate: %d chars\n" % len(LAST_WORDS))
        return 1
    dest = entry_file()
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    with open(dest, "w", encoding="utf-8") as out:
        out.write(LAST_WORDS)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
