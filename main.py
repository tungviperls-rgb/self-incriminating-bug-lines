"""Self-Incriminating Bug Lines entry.

Prints one bug-report subject line in which the reporter is obviously at
fault, and writes it to the grader-provided output directory.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Printer sent my 84-page diary to HR because I nicknamed it 'HR' "
    "as a joke, then confidently chose HR."
)

# Competition gate: 200 bytes and 200 characters; keep a safety margin.
MAX_BYTES = 195
MAX_CHARS = 195


def check_gate(text: str) -> None:
    """Fail loudly if the entry ever drifts over the gate."""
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
