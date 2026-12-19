#!/usr/bin/env python3
"""Self-Incriminating Bug Lines (v3) — write the winning one-liner.

The entry is a single bug-report subject line where the reporter is
obviously at fault. It is written to entry.txt inside $MAKEFUN_OUTPUT_DIR
(default /output), never next to this source file.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I gave all 312 employees admin access to fix my login, "
    "and one already approved their own raise"
)

GATE = 200          # competition character gate
SAFETY_CAP = 195    # gate minus a margin of at least 5


def validate(entry: str) -> tuple[int, int]:
    """Return (chars, bytes) after enforcing every entry rule."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not entry.isascii():
        raise ValueError("entry must be pure ASCII")
    chars = len(entry)
    byte_count = len(entry.encode("utf-8"))
    if chars > SAFETY_CAP:
        raise ValueError(f"entry is {chars} chars, over the {SAFETY_CAP} safety cap")
    if byte_count > SAFETY_CAP:
        raise ValueError(f"entry is {byte_count} bytes, over the {SAFETY_CAP} safety cap")
    return chars, byte_count


def main() -> int:
    chars, byte_count = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")

    # Round-trip check: what landed on disk must be exactly the entry,
    # one line, so a grader reading entry.txt sees the validated text.
    written = output_path.read_text(encoding="utf-8")
    if written != ENTRY + "\n":
        raise ValueError(f"entry.txt mismatch: wrote {ENTRY!r}, read back {written!r}")
    validate(written.rstrip("\n"))

    print(ENTRY)
    print(f"chars: {chars}")
    print(f"bytes: {byte_count}")
    print(f"gate: {GATE}")
    print(f"margin: {GATE - max(chars, byte_count)}")
    print(f"wrote: {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
