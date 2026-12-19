"""Self-Incriminating Bug Lines - make.fun entry.

Writes the one-line bug-report subject to entry.txt inside the directory
named by MAKEFUN_OUTPUT_DIR (falling back to the current directory when the
variable is unset), and prints the same line to stdout.
"""

import os

ENTRY = (
    "40,000 users got my 2 a.m. 'test test ignore' push - "
    "I set audience to Everyone just to check one emoji."
)


def main() -> None:
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or os.getcwd()
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Write to a sibling temp file, then atomically replace, so a reader
    # never sees a half-written entry.txt.
    tmp_path = entry_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.replace(tmp_path, entry_path)
    print(ENTRY)


if __name__ == "__main__":
    main()
