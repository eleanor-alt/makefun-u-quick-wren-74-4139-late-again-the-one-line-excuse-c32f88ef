#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one original funny excuse for arriving late to /output/entry.txt:
a smart lock that refuses to recognise its own owner. Standard library
only, deterministic: the same bytes on every run. An optional first
argument overrides the output path (for local checks); with no argument
the entry is written to /output/entry.txt.
"""

import os
import sys

LINE = "My smart lock refused to recognise me this morning, so I spent twenty minutes negotiating with my own front door."


def main() -> None:
    # Gate-guard: the sealed scorer requires UTF-8 text of 1-140
    # characters, not only white space, on a single line. Validate the
    # exact bytes that will be written, before writing them.
    encoded = LINE.encode("utf-8")
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-140")
    if "\n" in LINE or "\r" in LINE or not LINE.strip():
        raise ValueError("line must be one non-blank line")
    if LINE != LINE.strip():
        raise ValueError("line must not start or end with whitespace")
    if encoded.decode("utf-8") != LINE:
        raise ValueError("line is not round-trip UTF-8")
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "wb") as f:
        f.write(encoded)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
