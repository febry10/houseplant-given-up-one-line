#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up.

Writes the entry line to /output/entry.txt (UTF-8, exactly one line).
"""

from pathlib import Path

ENTRY_LINE = "The new plant gets the sunny spot. I get the dust."

OUTPUT_PATH = Path("/output/entry.txt")


def check_line(line: str) -> None:
    """Gate: the line must be a single non-blank line of 1-160 chars."""
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(line)}")


def main() -> None:
    check_line(ENTRY_LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_LINE + "\n", encoding="utf-8")
    # Read-back verification: the file must contain exactly the entry
    # line plus one trailing newline, byte for byte.
    raw = OUTPUT_PATH.read_bytes()
    if raw != (ENTRY_LINE + "\n").encode("utf-8"):
        raise ValueError("read-back mismatch: /output/entry.txt is not byte-identical to the entry line")
    if raw.decode("utf-8").count("\n") != 1:
        raise ValueError("output must be exactly one line")


if __name__ == "__main__":
    main()
