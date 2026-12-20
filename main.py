#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review.

Writes one review line to entry.txt in the output directory.
The joke: the clock works by recruiting the toddler, who holds
it overhead like a trophy a minute after it rings.
"""
import os
from pathlib import Path

TEXT = (
    "Four stars: set for 6:30, by 6:31 my toddler stood on the bed "
    "holding it overhead like a trophy. It outsourced the waking."
)
MAX_CHARS = 140


def main() -> None:
    text = TEXT.strip()
    assert 0 < len(text) <= MAX_CHARS, len(text)
    assert "\n" not in text
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
