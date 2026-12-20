#!/usr/bin/env python3
"""One Packet, One Genius Upgrade -- make.fun bounty entry.

The whole entry is a single sentence. Running this module writes that
sentence to ``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (falling back
to ``/output``) and prints it to stdout, so a grader can pick it up
either from the file or from the captured output.
"""

import os
import sys
from pathlib import Path

# Approved entry text. Keep verbatim: one sentence, one line.
ENTRY = "Bloom the seasoning packet in a spoonful of hot chili crisp before adding water, and the broth turns brick-red, toasty and garlicky, clinging glossily to every springy strand."

OUTPUT_NAME = "entry.txt"
FALLBACK_DIR = "/output"


def validate(text: str) -> None:
    """Guard the one-sentence contract before anything is written."""
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    if text.count(". ") > 0:
        raise ValueError("entry must be one sentence, not several")


def destination() -> Path:
    """Where entry.txt goes: env override first, /output otherwise."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", FALLBACK_DIR))


def emit(text: str, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / OUTPUT_NAME
    target.write_text(text + "\n", encoding="utf-8")
    return target


def main() -> int:
    validate(ENTRY)
    written = emit(ENTRY, destination())
    print(f"entry: {len(ENTRY)} chars -> {written}", file=sys.stderr)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
