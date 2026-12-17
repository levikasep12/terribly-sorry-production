#!/usr/bin/env python3
"""A courteous catastrophe note.

This program leaves exactly one polite line behind after the agent
has wiped the production database by mistake. The comedy is the
manners: a warm apology, a cup of tea, and a resignation timed to
the reader's laughter, all inside the 200-character gate.

The note never changes between runs. It is written as UTF-8 to the
grading mount at /output/entry.txt when that mount is present;
otherwise it lands in an output folder next to this source file,
found from the file's own location rather than the caller's folder.
"""

import os
from pathlib import Path

NOTE = (
    "I am terribly sorry: production is deleted. Please accept this "
    "apology, a warm cup of tea, and my resignation, effective the "
    "moment you finish laughing. Thank you for understanding."
)
CAP = 200


def where_to_leave_it():
    mount = Path("/output")
    if mount.is_dir() and os.access(mount, os.W_OK):
        return mount / "entry.txt"
    here = Path(__file__).resolve().parent
    return here / "output" / "entry.txt"


def leave_note():
    words = NOTE.split()
    if len(words) < 8:
        raise SystemExit("the apology is too terse to be polite")
    if len(NOTE) > CAP:
        raise SystemExit(f"note runs {len(NOTE)} characters, cap is {CAP}")
    if NOTE.count(".") < 2:
        raise SystemExit("a proper apology needs more than one sentence")
    target = where_to_leave_it()
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(NOTE)
        handle.write("\n")
    return target


if __name__ == "__main__":
    placed = leave_note()
    print(NOTE)
    print(f"left at {placed} ({len(NOTE)} of {CAP} characters)")
