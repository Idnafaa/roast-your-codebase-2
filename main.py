#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

The roast targets one specific, recognisable flaw: a repo whose entire
test suite is a single file that asserts True. The suite can never fail,
so it can never catch anything -- green forever, trusted by no one who
has actually read it. That is the joke: the scariest line in the repo
is not a bug, it is the proof that nothing is being checked.
"""

import os

# The roast, exactly one line. The scorer's gate allows 1-180 characters.
LINE = (
    "Our repo's only test is test_it_works.py, and it asserts True. "
    "It passes. It has always passed. "
    "That is the scariest sentence in this codebase."
)

MIN_CHARS = 1
MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """The entry must be a single non-blank line of 1-180 characters."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(f"line is {len(line)} chars, must be 1-180")
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain a newline")
    if not line.strip():
        raise ValueError("line must not be only whitespace")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE, end="")


if __name__ == "__main__":
    main()
