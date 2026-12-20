"""One Packet, One Genius Upgrade: entry.

Writes the approved one-sentence entry to ``entry.txt`` inside the
output directory named by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``)
and echoes it to stdout.
"""

import os
from pathlib import Path

ENTRY = (
    "Bloom the seasoning packet in a spoonful of hot chili crisp "
    "before adding water, and the broth turns brick-red, toasty and "
    "garlicky, clinging glossily to every springy strand."
)

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def output_dir() -> Path:
    """Resolve the output directory from the environment."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))


def write_entry(directory: Path) -> Path:
    """Create ``directory`` if needed and write the entry into it."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / OUTPUT_FILENAME
    target.write_text(ENTRY + "\n", encoding="utf-8")
    return target


def main() -> None:
    assert "\n" not in ENTRY, "entry must stay a single line"
    write_entry(output_dir())
    print(ENTRY)


if __name__ == "__main__":
    main()
