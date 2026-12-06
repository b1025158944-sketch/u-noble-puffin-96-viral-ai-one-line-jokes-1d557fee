#!/usr/bin/env python3
"""Viral AI One-Line Jokes entry.

Writes one original one-line joke to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). No network, no input, deterministic.
"""

import os

JOKE = (
    "The AI passed the Turing test the moment it replied 'per my last email' "
    "— it had finally learned to answer a question by not answering it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
