#!/usr/bin/env python3
"""Viral AI One-Line Jokes.

Writes a single original one-line joke to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output when the variable is absent).

The program is deterministic and self-contained: it reads nothing outside
this repository, touches no network, and writes exactly one line of text.
"""

import os
import sys

JOKE = (
    "The AI passed the Turing test the moment it learned to say "
    "'per my last email'."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
