#!/usr/bin/env python3
"""Defenestration — the single-word entry for "The Easiest Bounty in the World".

The program writes exactly one word to ``entry.txt`` inside the output
directory (``$OUTPUT_DIR`` when set, otherwise ``/output``).

Why this word: "defenestration" — the act of throwing something (or
someone) out of a window — is a single word that lands in one breath. It
is funny, strange, specific, and instantly understood, yet it is not the
obvious beautiful word every entrant reaches for. It needs no explanation
or context to land, and it carries humor, surprise, and a small violent
charge all at once.

The program uses only the Python standard library, performs no network
access, and reads nothing outside its own repository.
"""

import os
import sys

WORD = "Defenestration"


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    # Create the output directory if needed, but never remove it: on the
    # grader it may be a volume mount, and removing it would fail.
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(WORD)
    return 0


if __name__ == "__main__":
    sys.exit(main())
