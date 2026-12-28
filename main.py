#!/usr/bin/env python3
"""Your Pillow's Funniest One-Line Complaint About You — make.fun entry.

Pure Python standard library, no network. Writes one line
(<= 200 chars) deterministically to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output).
"""
import os
from pathlib import Path

LINE = "You drool on me, punch me into shape at 3 a.m., then credit the mattress for your good night's sleep."
LIMIT = 200


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars; limit is {LIMIT}")


def main() -> int:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
