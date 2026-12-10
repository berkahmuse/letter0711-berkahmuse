#!/usr/bin/env python3
# Deterministic entry writer: same bytes on every run.
"""Write a short letter to a future self about one crypto lesson."""

import os
from pathlib import Path

ENTRY = """Dear future me,
Remember waking at 3 a.m. to a liquidation notice for a trade you had called 'small.' You had not lost only money; you had rented your sleep to a chart. That night taught me: position size is really peace-of-mind size. Buy slowly now, keep cash aside, and let boring nights stay boring. If greed knocks after midnight, make tea, not trades.
— Past you"""


def main() -> None:
    text = ENTRY + "\n"
    if not 1 <= len(text) <= 500:
        raise ValueError(f"entry length {len(text)} outside 1-500 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
