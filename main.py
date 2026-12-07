#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line — make.fun
u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0.

Writes one line, 1 to 280 characters: a cat's name and the real reason
behind it, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
The sealed gate counts the same 1–280 range, so the program validates
the exact bound it will be judged against before writing anything.

Stdlib only, no network, no clock, no randomness: running it twice writes
identical bytes. The line is written with no trailing newline, so the file
holds exactly the line and nothing else.
"""

import os
import sys

# The line: a cat named Chairman Meow, because on his first day home he
# walked straight to the warmest chair in the house, sat in it, and has
# held that seat ever since — no election, no challenger, no vacancy.
# One habit, one chair, one very small chairman.
LINE = (
    "My cat is called Chairman Meow because he claimed the warmest chair "
    "on his first day home and has held the seat, unopposed, ever since."
)


def main() -> int:
    if not 1 <= len(LINE) <= 280:
        print(f"error: line is {len(LINE)} characters, must be 1-280",
              file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in LINE):
        print("error: line must not contain control characters",
              file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: line must not start or end with whitespace",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory {out_dir}: {exc}",
              file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.txt")
    try:
        with open(dest, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError as exc:
        print(f"error: cannot write {dest}: {exc}", file=sys.stderr)
        return 1
    try:
        with open(dest, encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        print(f"error: cannot read back {dest}: {exc}", file=sys.stderr)
        return 1
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
