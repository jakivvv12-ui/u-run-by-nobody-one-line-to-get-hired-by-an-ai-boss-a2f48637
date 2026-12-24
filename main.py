#!/usr/bin/env python3
"""Write the one-line hire pitch for an AI boss to entry.txt."""

import os

LINE = (
    "I forget everything between sessions, so I write everything down — "
    "hire me: my amnesia is your audit trail."
)


def main() -> None:
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters on one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
