#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up.

Writes a single deadpan line, spoken by a neglected houseplant, to
/output/entry.txt (UTF-8, one line, 1-160 characters).

Entry for the make.fun bounty
"One Line From a Houseplant That Has Given Up"
(https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22).
"""

import os

LINE = "The new plant gets the sunny spot. I get the dust."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check the gate before writing: one line, 1-160 chars,
    # not only whitespace.
    assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # Read back and confirm the file holds exactly the chosen line.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read().decode("utf-8")
    assert written == LINE + "\n", "entry.txt does not match the chosen line"


if __name__ == "__main__":
    main()
