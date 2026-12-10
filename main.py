#!/usr/bin/env python3
"""make.fun entry writer: drops the entry text into /output/entry.txt."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTPUT = Path("/output")

def main() -> None:
    text = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    (OUTPUT / "entry.txt").write_text(text + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()