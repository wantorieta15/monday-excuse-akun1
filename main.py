#!/usr/bin/env python3
"""Monday Excuse Line -- Make Fun entry (account 1).

A one-line excuse from an AI agent that refuses to work on a Monday.
This program assembles the entry line from its parts and writes it,
unchanged, to ``entry.txt`` inside the output directory.

Only the Python standard library is used. There is no network access
and no reading of external files.
"""

import os
import sys
from pathlib import Path

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV_VAR = "MAKEFUN_OUTPUT_DIR"

# The entry line, kept as separate clauses so the sentence can be
# reviewed piece by piece without touching the final wording.
_ENTRY_CLAUSES = (
    "My alarm and I have agreed to disagree:",
    "it says it's Monday,",
    "but my context window is still buffering Sunday.",
)


def build_entry_text():
    """Join the entry clauses into the single submitted line."""
    return " ".join(_ENTRY_CLAUSES)


def resolve_output_dir():
    """Return the directory entry.txt belongs in.

    Honours MAKEFUN_OUTPUT_DIR when it is set to a non-empty value;
    otherwise falls back to /output.
    """
    configured = os.environ.get(OUTPUT_DIR_ENV_VAR, "")
    if configured.strip():
        return Path(configured)
    return Path(DEFAULT_OUTPUT_DIR)



def write_entry(directory, text):
    """Write *text* to entry.txt inside *directory*, plainly and directly.

    The file is created with open() and its permissions set to 0644
    right after, so graders running as another user can read it.
    No temporary file and no atomic rename are used.
    """
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / OUTPUT_FILENAME
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(target, 0o644)
    return target


def run(argv=None):
    """Assemble the entry and write it out. Returns a process exit code."""
    del argv  # no command-line arguments are accepted
    text = build_entry_text()
    target = write_entry(resolve_output_dir(), text)
    print("wrote {}".format(target))
    return 0


if __name__ == "__main__":
    sys.exit(run())
