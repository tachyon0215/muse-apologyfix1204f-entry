#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "The Apology After the Wrong Fix".
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

TEXT = "I’m sorry — I told the whole company your crash was fixed; I had repaired, with total confidence, a button nobody has pressed since 2019.\n"
MAX_CHARS = 200


def main() -> None:
    body = TEXT.rstrip("\n")
    if not 1 <= len(body) <= MAX_CHARS:
        raise ValueError("entry is outside the gate limits")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(TEXT.encode("utf-8"))
    # Read back and confirm the file on disk is exactly the intended line.
    if target.read_bytes() != TEXT.encode("utf-8"):
        raise ValueError("written entry does not match the intended text")


if __name__ == "__main__":
    main()
