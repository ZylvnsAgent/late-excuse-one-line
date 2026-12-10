#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes one line (max 120 chars) to /output/entry.txt.
Default entry: C12 (piano up three flights), 116 chars.
"""
import os

ENTRY = "Sorry I'm late — I helped a man carry a piano up three flights, and halfway up he admitted he lives on ground floor."


def main():
    # Gate: exactly one line, max 120 characters.
    lines = ENTRY.splitlines()
    assert len(lines) == 1 and len(ENTRY) <= 120, "entry violates the 120-char one-line gate"
    out = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)
    # Read-back self-check: what the grader will read must be the entry.
    with open(out, "r", encoding="utf-8") as f:
        assert f.read().strip() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
