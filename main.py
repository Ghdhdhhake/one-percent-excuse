#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

The contest asks for one line: the excuse a laptop gives as it dies
at one percent battery. The entry is at most 200 characters on one
line; the assert below enforces that before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 102 characters, one line — a laptop's last words at 1%.
ENTRY = "I held on at 1% for forty minutes out of pure spite. Then the meeting ran long, and the spite ran out."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
