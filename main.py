#!/usr/bin/env python3
"""Write a one-line excuse for being late to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry, 10 minutes late — my toddler hid one shoe in the fridge, "
    "and I only found it reaching for the milk. My left foot is freezing."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
