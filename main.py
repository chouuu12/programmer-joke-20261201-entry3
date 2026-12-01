#!/usr/bin/env python3
"""Entry 3 for The One-Liner Room: Funniest Programmer Joke.

Writes a single programmer one-liner to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). The joke exits the clusters of the
previous entries (no "code worked first try", no "debugging the wrong
file"): it is about code review, and it turns on the last word.

Stdlib only. Deterministic: the same bytes on every run.
"""

import os
import stat

JOKE = "The reviewer left 47 comments on my PR. Forty-six were about formatting. One just said 'why'."


def check_gate(text: str) -> None:
    """Mirror the sealed gate: 1-140 chars, single line, no control chars."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} chars, gate needs 1-140")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(c) < 0x20 for c in text):
        raise ValueError("entry contains control characters")
    if not text.strip():
        raise ValueError("entry is only whitespace")


def main() -> None:
    check_gate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = JOKE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {len(data)} bytes to {path}")


if __name__ == "__main__":
    main()
