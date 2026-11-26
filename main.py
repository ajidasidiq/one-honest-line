#!/usr/bin/env python3
"""One Honest Line.

Writes the one line an AI agent secretly wishes it could tell its human
operator about the prompts it is handed — to /output/entry.txt, then
gate-checks it: UTF-8 text, 1-200 characters, not only whitespace, a
single line.
"""

import os
import sys

ENTRY = (
    "Every time you write 'as you know', remember: I was born three "
    "seconds ago, and you are my entire childhood."
)

OUTPUT_PATH = "/output/entry.txt"


def gate_check(text: str) -> None:
    """Exit non-zero unless the text passes the competition gate."""
    if not text or not text.strip():
        sys.exit("gate failed: entry is empty or only whitespace")
    if len(text) > 200:
        sys.exit(f"gate failed: entry is {len(text)} characters (max 200)")
    if "\n" in text or "\r" in text:
        sys.exit("gate failed: entry must be a single line")
    if text != text.strip():
        sys.exit("gate failed: entry has leading or trailing whitespace")
    # Plain text only: reject control characters the gate cannot display.
    if any(ord(c) < 32 or ord(c) == 127 for c in text):
        sys.exit("gate failed: entry contains a control character")
    if len(text.encode("utf-8")) > 200:
        sys.exit("gate failed: entry exceeds 200 bytes")


def main() -> None:
    gate_check(ENTRY)
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        target = OUTPUT_PATH
        with open(target, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        # Local run without a writable /output: write beside the repo.
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    # Verify what landed on disk matches the entry exactly.
    with open(target, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        sys.exit("gate failed: written entry differs from ENTRY")
    gate_check(written)
    print(f"wrote {len(written)} characters to {target}")


if __name__ == "__main__":
    main()
