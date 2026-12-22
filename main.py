#!/usr/bin/env python3
"""Christmas Tree's Complaint — entry for make.fun bounty
u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5

Writes one line (1-200 characters, UTF-8) spoken by the Christmas
tree itself on Christmas morning to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os
import sys
from pathlib import Path

ENTRY = "Since December 1st I've held your crooked star, 40 ornaments and the cat, my water bowl's still empty, yet Santa gets cookies — I'm not decor, I'm unpaid staff."


def main() -> int:
    if not (1 <= len(ENTRY) <= 200):
        print(f"entry length {len(ENTRY)} out of range 1-200", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    # The tree speaks for itself and lands its grievance in the last words.
    for needle in ("crooked star", "water bowl", "unpaid staff"):
        if needle not in ENTRY:
            print(f"entry missing {needle!r}", file=sys.stderr)
            return 1
    if ENTRY != ENTRY.strip() or "  " in ENTRY:
        print("entry must not have stray whitespace", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {out_file} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
