#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the chosen single-line cat review to /output/entry.txt
and prints it to stdout. Deterministic, stdlib only.
"""

import os
import sys

LINE = "One star: he locks the bathroom door like I've never seen him naked. I have. Every single morning."


def main() -> None:
    # Gate self-check: the entry must be a single line of 1-120 chars.
    body = LINE.strip()
    assert 1 <= len(body) <= 120, f"entry length {len(body)} out of range"
    assert "\n" not in body, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    sys.stdout.write(LINE + "\n")


if __name__ == "__main__":
    main()
