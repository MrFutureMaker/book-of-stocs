#!/usr/bin/env python3
"""Verify the Book of Stocs seal against the plain-markdown canon/.

Counts whitespace-separated tokens across the eleven numbered books in canon/.
Compares a SHA-256 of the decimal count to a sealed digest. The expected
length is intentionally not published in plaintext.

Exit codes: 0 verified, 1 mismatch/error.
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

# sha256 of the decimal word-count string; not the count itself
SEAL_DIGEST = "60baa84da175bdb1416732826b5c77ed73d3417fa1daa7374d066c252bd2dce7"

ROOT = Path(__file__).resolve().parent
CANON = ROOT / "canon"


def book_files() -> list[Path]:
    return sorted(
        p
        for p in CANON.glob("*.md")
        if p.name != "README.md" and re.match(r"^\d{2}-", p.name)
    )


def count_words(paths: list[Path]) -> int:
    total = 0
    for path in paths:
        text = path.read_text(encoding="utf-8")
        total += len(re.findall(r"\S+", text))
    return total


def main() -> int:
    files = book_files()
    if len(files) != 11:
        print(f"error: expected 11 canon books, found {len(files)}", file=sys.stderr)
        return 1
    words = count_words(files)
    digest = hashlib.sha256(str(words).encode("utf-8")).hexdigest()
    ok = digest == SEAL_DIGEST
    print(f"books={len(files)}")
    print(f"words_observed={words}")
    print(f"seal={'VERIFIED' if ok else 'MISMATCH'}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
