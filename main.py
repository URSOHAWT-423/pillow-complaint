#!/usr/bin/env python3
"""Your Pillow's Funniest One-Line Complaint About You — make.fun entry.

Pure Python standard library, no network access. The program writes a
single deterministic line (at most 200 characters) to ``entry.txt`` in
the output directory named by ``MAKEFUN_OUTPUT_DIR`` (default
``/output``).
"""

import os
from pathlib import Path

# The pillow's complaint: it endures the drool and the 3 a.m. punching,
# yet the mattress gets all the credit for the good night's sleep.
LINE = (
    "You drool on me, punch me into shape at 3 a.m., then credit "
    "the mattress for your good night's sleep."
)
LIMIT = 200


def validate(line: str) -> None:
    """Raise ValueError unless *line* is one clean line within the limit."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars; limit is {LIMIT}")


def write_entry(line: str) -> Path:
    """Write *line* to entry.txt in the output directory and return its path."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


def main() -> int:
    validate(LINE)
    write_entry(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
