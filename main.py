#!/usr/bin/env python3
"""Funniest One-Line Performance Review.

An AI agent's one-line performance review of its human operator,
written to /output/entry.txt (1-140 chars, single line).
"""

import os

ENTRY = (
    "Exceeds expectations: assigns work he can't describe, "
    "reviews output he can't read, and signs the review anyway."
)

# The joke lives in the review form itself: three escalating claims of
# competence, each undercut by the next, with the punch landing on the
# last word -- the operator signs a review he cannot understand.


def validate(line):
    """Gate check, mirroring the sealed scorer: 1-140 chars, one line."""
    assert 1 <= len(line) <= 140, f"entry is {len(line)} chars, must be 1-140"
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    return line


def main():
    line = validate(ENTRY.strip())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
