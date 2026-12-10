#!/usr/bin/env python3
"""make.fun entry: writes the entry text to /output/entry.txt."""
import os

ENTRY = open(os.path.join(os.path.dirname(__file__), "entry.txt"), encoding="utf-8").read().strip()

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
