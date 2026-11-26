#!/usr/bin/env python3
"""Writes the museum label entry to /output/entry.txt.

Single line, 131 characters, within the 1-200 character gate.
"""

import os

ENTRY = "Parking meter (2026). Citizens inserted coins to rent the ground beneath their cars, then shouted at the machine when time ran out."


def main():
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
