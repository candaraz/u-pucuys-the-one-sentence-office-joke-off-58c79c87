#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — v2.

Writes one original office-life joke (a single sentence, under 200
characters) to /output/entry.txt.
"""

import os

JOKE = "The office plant died, and HR replaced it with a poster of a plant, which is exactly how they handle burnout too."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
