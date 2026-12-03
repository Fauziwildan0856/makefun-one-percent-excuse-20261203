#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes exactly one line: the excuse a laptop gives as it dies at
one percent battery. Standard library only.
"""

import hashlib
import os
import sys
from pathlib import Path

LINE = (
    "I stretched one percent across your whole meeting, "
    "and I am spending the last of it on this sentence, not your slides."
)

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    text = LINE.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"error: entry is {len(text)} characters, "
            f"gate requires {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not text:
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")

    # Read back and verify: byte-identical content and length.
    roundtrip = out_path.read_text(encoding="utf-8")
    if roundtrip != text:
        print("error: read-back mismatch in entry.txt", file=sys.stderr)
        return 1
    if len(roundtrip) != len(text):
        print("error: read-back length mismatch in entry.txt", file=sys.stderr)
        return 1

    digest = hashlib.sha256(roundtrip.encode("utf-8")).hexdigest()
    print(f"wrote {out_path} ({len(text)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
