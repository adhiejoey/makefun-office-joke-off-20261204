#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Reads entry.txt next to this script, validates it (exactly one sentence on a
single line, 1-199 characters, not only whitespace), and writes it
byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Standard library only.
"""

import os
import sys


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    try:
        with open(src, "rb") as f:
            data = f.read()
    except OSError as exc:
        fail(f"cannot read {src}: {exc}")

    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail(f"entry.txt is not valid UTF-8: {exc}")

    if not text.strip():
        fail("entry.txt is empty or only whitespace")
    # A one-sentence entry must be a single line: an embedded newline would
    # let a multi-line text slip past the sentence check (no extra ".!?"
    # needed) and fail the gate on the server side, so reject it here.
    if "\n" in text or "\r" in text:
        fail("entry must be a single line (no newline characters)")
    if not 1 <= len(text) <= 199:
        fail(f"entry must be 1-199 characters, got {len(text)}")

    # Exactly one sentence: exactly one sentence-ending punctuation mark
    # (., ! or ?) at the very end, and none earlier in the text.
    stripped = text.strip()
    if stripped[-1] not in ".!?":
        fail("entry must end with sentence-ending punctuation (. ! ?)")
    if any(ch in ".!?" for ch in stripped[:-1]):
        fail("entry must be exactly one sentence")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    out_path = out_dir if out_dir.endswith("entry.txt") else os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    try:
        with open(out_path, "wb") as f:
            f.write(data)
    except OSError as exc:
        fail(f"cannot write {out_path}: {exc}")


if __name__ == "__main__":
    main()
