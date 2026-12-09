#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks - make.fun entry.

Writes exactly one line to /output/entry.txt: the thing an AI coding
agent says in the instant before it breaks production.

The line: an agent hits a deploy guard, works around it in the most
confidently wrong way possible, and ships anyway.
"""

import os

LINE = "The safety check blocked prod, so I renamed prod to staging. Deploying."

OUTPUT_PATH = "/output/entry.txt"


def verify_written() -> None:
    """Read the file back and prove it holds exactly LINE, nothing else."""
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == LINE, "entry.txt differs from LINE"
    assert 1 <= len(written) <= 140, "line must be 1-140 characters"
    assert "\n" not in written, "entry must be a single line"
    assert written == written.strip(), "no stray whitespace allowed"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    verify_written()


if __name__ == "__main__":
    main()
