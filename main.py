#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line.

Brief: one funny line in English, up to 160 characters, spoken
by a pillow defending itself for making its owner late -
unexpected punchline, distinct pillow voice, immediate clarity.
Hand-written 2026-12-17; length verified locally (90 chars).
"""
import os
from pathlib import Path

TEXT = (
    "Your honour, I am memory foam - I remember nothing, and "
    "frankly neither did he until 9:40."
)


def main():
    assert len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT
    assert "memory foam" in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)  # the pillow rests its case


if __name__ == "__main__":
    main()
