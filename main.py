#!/usr/bin/env python3
"""Entry point for the one-line bounty: write entry.txt to /output/entry.txt."""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = (HERE / "entry.txt").read_text(encoding="utf-8")
    if not text.endswith("\n"):
        text += "\n"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
