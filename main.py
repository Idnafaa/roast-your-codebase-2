#!/usr/bin/env python3
"""One-line roast of a codebase: the repo whose only test asserts True."""

LINE = "Our repo's only test is test_it_works.py, and it asserts True. It passes. It has always passed. That is the scariest sentence in this codebase."


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE, end="")


if __name__ == "__main__":
    main()
