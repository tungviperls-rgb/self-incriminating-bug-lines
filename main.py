"""Write the one-line bug-report subject for this make.fun entry.

The brief asks for a single funny subject line for a software bug
report in which the reporter is obviously the one at fault: sharp,
readable in one breath, and unmistakably self-incriminating. The
gate accepts UTF-8 text of 1 to 200 characters in entry.txt.

This entry keeps to one concrete scene -- a smart lock, a Halloween
mask, and the reporter's own registration mistake -- with the turn
landing on the last few words.
"""

import os
from pathlib import Path

ENTRY = (
    "My smart lock only opens for my Halloween mask "
    "since I registered it as my face."
)
MAX_CHARS = 200
# Stay at least five bytes inside the gate as a safety margin.
MAX_BYTES = 195


def output_dir() -> Path:
    """Return where entry.txt belongs for this run."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def validated_entry() -> str:
    """Return the entry line after checking it against the gate."""
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} gate"
        )
    byte_count = len(text.encode("utf-8"))
    if byte_count > MAX_BYTES:
        raise ValueError(
            f"entry is {byte_count} bytes, over the {MAX_BYTES} margin"
        )
    return text


def main() -> None:
    text = validated_entry()
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(text)


if __name__ == "__main__":
    main()
