#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

Writes one line of last words from a phone at 1% battery to /output/entry.txt.
Pure standard library, no network, no input files, deterministic.
"""

import os

LINE = "Tell the cloud I died doing what I loved: forty-seven Chrome tabs open, and not one of them closed."


def main() -> None:
    # The gate reads exactly this file: one line, UTF-8, 1-200 chars.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
