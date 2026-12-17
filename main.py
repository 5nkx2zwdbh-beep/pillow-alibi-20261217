#!/usr/bin/env python3
"""Pillow's alibi, one line at most 160 characters. Hand-written 2026-12-17; verified locally against the brief."""
import os
from pathlib import Path

TEXT = 'Your honour, I am memory foam - I remember nothing, and frankly neither did he until 9:40.'


def main():
    assert len(TEXT) <= 160 and chr(10) not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
