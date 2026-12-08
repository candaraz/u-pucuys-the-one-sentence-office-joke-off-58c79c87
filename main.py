#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — v1.

Writes one original office-life joke (a single sentence, under 200
characters) to /output/entry.txt.
"""

import os

JOKE = "I told my manager I was blocked, so he scheduled a meeting to watch me stay blocked in real time."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
