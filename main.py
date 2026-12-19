"""Self-Incriminating Bug Lines entry.

Prints one bug-report subject line in which the reporter is obviously at
fault, and writes it to the grader-provided output directory.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Bank app sends $500 to my bookie every Friday because I renamed him "
    "'Mom' so my wife won't question it."
)

# Competition gate: 200 bytes and 200 characters; keep a safety margin.
MAX_BYTES = 195
MAX_CHARS = 195


def check_gate(text: str) -> None:
    """Fail loudly if the entry ever drifts over the gate.

    The brief is ONE subject line, so also reject embedded newlines and
    surrounding whitespace, which the byte/character counts alone would
    happily let through.
    """
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no outer whitespace")
    byte_count = len(text.encode("utf-8"))
    char_count = len(text)
    if byte_count > MAX_BYTES or char_count > MAX_CHARS:
        raise ValueError(
            f"entry over gate: {byte_count} bytes, {char_count} characters"
        )


def output_dir() -> Path:
    """Where the grader wants output; never beside this (read-only) code."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path.cwd()


def main() -> None:
    check_gate(ENTRY)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    for name in ("output.txt", "entry.txt"):
        path = target_dir / name
        # Write atomically via a sibling temp file so a grader never reads
        # a half-written entry, and set 0644 before the file becomes visible.
        tmp_path = target_dir / (name + ".tmp")
        tmp_path.write_text(ENTRY + "\n", encoding="utf-8")
        tmp_path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        tmp_path.replace(path)
    print(ENTRY)


if __name__ == "__main__":
    main()
