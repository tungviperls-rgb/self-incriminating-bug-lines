#!/usr/bin/env python3
"""Self-Incriminating Bug Lines — make.fun entry v6.

Prints one funny line: the subject line of a software bug report where
the reporter is obviously at fault. Also writes entry.txt and output.txt
into MAKEFUN_OUTPUT_DIR when that environment variable is set.
"""

import os
import sys

ENTRY = (
    "I deleted the production database to test the backup, "
    "which lived in the production database. Both gone."
)

GATE = 200  # characters and bytes, per the competition rules
MARGIN = 5  # keep at least this much headroom under the gate


def check_gate(text):
    """Return (chars, bytes) and fail loudly if the line breaks the gate."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    chars = len(text)
    byte_count = len(text.encode("utf-8"))
    if chars > GATE - MARGIN or byte_count > GATE - MARGIN:
        raise ValueError(
            f"entry too long: {chars} chars / {byte_count} bytes "
            f"(gate {GATE}, margin {MARGIN})"
        )
    return chars, byte_count


def main():
    check_gate(ENTRY)
    print(ENTRY)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        for name in ("entry.txt", "output.txt"):
            path = os.path.join(output_dir, name)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
