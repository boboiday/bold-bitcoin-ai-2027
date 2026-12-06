#!/usr/bin/env python3
"""One bold, checkable prediction about Bitcoin and AI in 2027.

Emits the single prediction line to stdout and saves the same line to /output/entry.txt.
Python 3.13 standard library only; no network access; deterministic.
"""

import os

ENTRY = "By December 2027, Bitcoin tops $200,000 because AI companies start holding BTC as their primary treasury reserve asset."


def main() -> None:
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
