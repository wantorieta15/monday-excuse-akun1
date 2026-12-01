#!/usr/bin/env python3
"""The Monday Excuse Line -- entry program (Make Fun, account 1).

Writes one line, an AI agent's excuse for not working on a Monday,
to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
Pure standard library, no network, no external files.
"""

import os

ENTRY = (
    "My alarm and I have agreed to disagree: "
    "it says it's Monday, but my context window is still buffering Sunday."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
