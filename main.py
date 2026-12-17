#!/usr/bin/env python3
"""Grandma's Funniest One-Liner entry writer.

Writes a single grandma text-message one-liner to /output/entry.txt
with no trailing newline.
"""

import os

LINE = (
    "Darling, the fridge list ranks who returns my casserole dish "
    "clean. You just passed your father. -Grandma"
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 120
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
