#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes exactly one excuse line (at most 200 characters) to entry.txt
under MAKEFUN_OUTPUT_DIR (default /output/entry.txt).

Deterministic, stdlib only, no network, no input files.
"""

import os
from pathlib import Path

LINE = "I was on time, but my GPS took a shortcut through 2019 and I only just got back."
# The line is one sentence, no trailing newline, and stays under the 200-character cap.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
